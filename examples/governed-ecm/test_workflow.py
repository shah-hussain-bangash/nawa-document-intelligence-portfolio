import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from workflow import AccessDenied, ReviewRequired, Workspace, total_candidates


SAMPLES = Path(__file__).parent / "samples"


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "case.sqlite"
        self.store = Workspace(self.path)
        self.english = (SAMPLES / "english-quotation.txt").read_bytes()
        self.arabic = (SAMPLES / "arabic-quotation.txt").read_bytes()

    def approve(self, reference, version):
        draft = self.store.review("reviewer", reference, version)
        self.store.approve("reviewer", reference, version, draft["source_sha"], reason="Checked")

    def test_pending_and_outside_workspace_search_are_empty(self):
        ref, rev = self.store.ingest("analyst", self.english)
        self.assertEqual(self.store.search("buyer", ref), [])
        self.approve(ref, rev)
        citation = self.store.search("buyer", ref)[0]
        self.assertEqual(citation["excerpt"], "Total: AED 500.00")
        self.assertEqual(citation["line"], 3)
        self.assertEqual(len(citation["source_sha"]), 64)
        self.assertEqual(self.store.search("buyer", "paper supplies"), [citation])
        self.assertEqual(self.store.search("other-buyer", ref), [])
        with self.assertRaises(AccessDenied):
            self.store.search("unknown", ref)

    def test_conflicting_arabic_totals_require_independent_source_selection(self):
        ref, rev = self.store.ingest("analyst", self.arabic)
        draft = self.store.review("reviewer", ref, rev)
        self.assertEqual(draft["total_candidates"], {3: "1050.00", 4: "1100.00"})
        for line in (None, 1):
            with self.subTest(line=line), self.assertRaises(ReviewRequired):
                self.store.approve("reviewer", ref, rev, draft["source_sha"], line=line, reason="Checked")
        with self.assertRaises(AccessDenied):
            self.store.approve("analyst", ref, rev, draft["source_sha"], line=3, reason="Checked")
        self.store.approve("reviewer", ref, rev, draft["source_sha"], line=3, reason="Checked")
        self.assertEqual(self.store.search("buyer", ref)[0]["excerpt"], "الإجمالي: AED ١٠٥٠٫٠٠")
        self.assertEqual(self.store.search("buyer", "١١٠٠"), [])

    def test_stale_versions_cannot_be_approved_and_previous_publication_survives_review(self):
        ref, v1 = self.store.ingest("analyst", self.english)
        self.approve(ref, v1)
        _, v2 = self.store.ingest("analyst", self.english.replace(b"500", b"600"))
        _, v3 = self.store.ingest("analyst", self.english.replace(b"500", b"700"))
        with self.assertRaises(ReviewRequired):
            self.approve(ref, v2)
        self.assertEqual(self.store.search("buyer", ref)[0]["version"], v1)
        self.approve(ref, v3)
        self.assertEqual(self.store.search("buyer", ref)[0]["version"], v3)
        self.assertEqual([event["action"] for event in self.store.audit("reviewer", ref)],
                         ["submitted", "published", "submitted", "submitted", "superseded", "published"])

    def test_wrong_hash_fails_and_identical_upload_is_idempotent_after_reopen(self):
        ref, rev = self.store.ingest("analyst", self.english)
        with self.assertRaises(ReviewRequired):
            self.store.approve("reviewer", ref, rev, "0" * 64, reason="Checked")
        reopened = Workspace(self.path)
        self.assertEqual(reopened.ingest("analyst", self.english), (ref, rev))
        self.assertEqual(len(reopened.audit("reviewer", ref)), 1)

    def test_audit_rows_cannot_be_updated_or_deleted_by_sql_dml(self):
        self.store.ingest("analyst", self.english)
        for statement in ("UPDATE audit SET detail='rewritten'", "DELETE FROM audit"):
            with self.subTest(statement=statement), self.assertRaises(sqlite3.IntegrityError):
                with self.store.connect(write=True) as db:
                    db.execute(statement)

    def test_invalid_document_and_amount_are_rejected_or_withheld(self):
        with self.assertRaises(ValueError):
            self.store.ingest("analyst", b"Quotation: unsafe/id\nSupplier: Example")
        self.assertEqual(total_candidates("Total: AED 100.999\nTotal: USD 50.00"), {})
        ref, rev = self.store.ingest("analyst", self.english.replace(b"AED", b"USD"))
        with self.assertRaises(ReviewRequired):
            self.approve(ref, rev)
        self.assertEqual(self.store.search("buyer", ref), [])


if __name__ == "__main__":
    unittest.main()
