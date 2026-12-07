from dataclasses import replace
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from migration_rehearsal import stage_migration, synthetic_batch
from workflow import Workspace


class MigrationTests(unittest.TestCase):
    def setUp(self):
        root = TemporaryDirectory()
        self.addCleanup(root.cleanup)
        self.root = Path(root.name)
        self.target = self.root / "migration.sqlite"
        self.batch = synthetic_batch()

    def test_dry_run_counts_duplicate_without_creating_database(self):
        result = stage_migration(self.batch)
        self.assertEqual((result["input_records"], result["distinct_planned"], result["duplicates_skipped"]),
                         (3, 2, 1))
        self.assertEqual(result["migrated_pending"], 0)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_staged_docs_preserve_hash_and_require_publication(self):
        result = stage_migration(self.batch, self.target)
        self.assertEqual((result["migrated_pending"], result["published"]), (2, 0))
        restored = Workspace(self.target)
        for item in result["mapping"]:
            with self.subTest(ref=item["reference"]):
                draft = restored.review("reviewer", item["reference"], 1)
                self.assertEqual(draft["source_sha"], item["sha256"])
                self.assertEqual(draft["status"], "pending")
                self.assertEqual(restored.search("buyer", item["reference"]), [])
        with self.assertRaises(FileExistsError):
            stage_migration(self.batch, self.target)
        self.assertEqual(restored.review("reviewer", "Q-AR-001", 1)["status"], "pending")

    def test_unmapped_workspace_bad_checksum_and_conflicting_ids_fail_preflight(self):
        first, second = self.batch[:2]
        variants = [
            replace(second, workspace="unknown"),
            replace(second, sha256="0" * 64),
            replace(second, legacy_id=first.legacy_id),
            replace(first, legacy_id="LEGACY-NEW"),
        ]
        for candidate in variants:
            with self.subTest(candidate=candidate.legacy_id), self.assertRaises(ValueError):
                stage_migration([first, candidate], self.target)
            self.assertFalse(self.target.exists())

    def test_missing_required_metadata_fails_before_staging(self):
        first = self.batch[0]
        content = b"Quotation: Q-EN-001\nTotal: AED 10.00\n"
        invalid = replace(first, source_bytes=content, sha256=hashlib.sha256(content).hexdigest())
        with self.assertRaises(ValueError):
            stage_migration([invalid], self.target)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_failure_after_first_write_leaves_no_partial_target(self):
        original_ingest = Workspace.ingest

        def interrupted(workspace, actor, content):
            if content == self.batch[1].source_bytes:
                raise RuntimeError("Synthetic interruption")
            return original_ingest(workspace, actor, content)

        with patch.object(Workspace, "ingest", interrupted), self.assertRaises(RuntimeError):
            stage_migration(self.batch, self.target)
        self.assertEqual(list(self.root.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
