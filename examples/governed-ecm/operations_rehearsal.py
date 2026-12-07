"""Measure a synthetic ECM batch and rehearse recovery to a backup checkpoint."""

from contextlib import closing
import hashlib
import json
from math import ceil
from pathlib import Path
import sqlite3
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter

from workflow import Workspace


CASE_COUNT = 30
SAMPLES = Path(__file__).parent / "samples"


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def elapsed_ms(start):
    return (perf_counter() - start) * 1_000


def summarize(timings):
    ordered = sorted(timings)
    return {
        "count": len(ordered),
        "median_ms": round(median(ordered), 3),
        "p95_ms": round(ordered[ceil(0.95 * len(ordered)) - 1], 3),
    }


def approve(store, ref, version, *, line=None):
    draft = store.review("reviewer", ref, version)
    store.approve("reviewer", ref, version, draft["source_sha"], line=line, reason="Synthetic source checked")


def copy_database(source, destination):
    if destination.exists():
        raise FileExistsError(destination)
    uri = source.resolve().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as original:
        with closing(sqlite3.connect(destination)) as target:
            original.backup(target)
            integrity = target.execute("PRAGMA integrity_check").fetchone()[0]
            check(integrity == "ok", "Database integrity check failed.")


def snapshot(store, refs):
    published = {}
    audits = {}
    for ref in refs:
        buyer_results = store.search("buyer", ref)
        check(len(buyer_results) == 1, "Expected one visible publication.")
        check(not store.search("other-buyer", ref), "The outside workspace received a result.")
        published[ref] = buyer_results[0]
        audits[ref] = store.audit("reviewer", ref)
    return published, audits


def rehearse(directory):
    live_path = directory / "live.sqlite"
    backup_path = directory / "backup.sqlite"
    restored_path = directory / "restored.sqlite"
    store = Workspace(live_path)
    english = (SAMPLES / "english-quotation.txt").read_bytes()
    arabic = (SAMPLES / "arabic-quotation.txt").read_bytes()
    intake_ms, approval_ms, search_ms = [], [], []
    refs = []
    bilingual_ambiguities = 0
    for number in range(1, CASE_COUNT + 1):
        new_ref = f"Q-OPS-{number:03}".encode()
        use_arabic = number % 2 == 0
        source = arabic.replace(b"Q-AR-001", new_ref) if use_arabic else english.replace(b"Q-EN-001", new_ref)
        start = perf_counter()
        ref, rev = store.ingest("analyst", source)
        intake_ms.append(elapsed_ms(start))
        check(not store.search("buyer", ref), "A pending version was visible to the buyer.")
        draft = store.review("reviewer", ref, rev)
        if len(set(draft["total_candidates"].values())) > 1:
            bilingual_ambiguities += 1
        start = perf_counter()
        store.approve("reviewer", ref, rev, draft["source_sha"],
                      line=3 if use_arabic else None, reason="Checked the synthetic source")
        approval_ms.append(elapsed_ms(start))
        start = perf_counter()
        results = store.search("buyer", ref)
        search_ms.append(elapsed_ms(start))
        check(len(results) == 1, "An approved quotation was not uniquely retrievable.")
        check(results[0]["source_sha"] == hashlib.sha256(source).hexdigest(), "Citation hash differs from intake.")
        refs.append(ref)

    updated_ref = refs[0]
    revised = english.replace(b"Q-EN-001", updated_ref.encode()).replace(b"500.00", b"600.00")
    _, pending_revision = store.ingest("analyst", revised)
    expected = snapshot(store, refs)
    pending_before = store.review("reviewer", updated_ref, pending_revision)
    check(pending_before["status"] == "pending", "The replacement should be pending at the checkpoint.")

    start = perf_counter()
    copy_database(live_path, backup_path)
    backup_ms = elapsed_ms(start)
    approve(store, updated_ref, pending_revision)
    live = store.search("buyer", updated_ref)[0]
    check(live["version"] == pending_revision, "Expected a publication after the backup.")

    start = perf_counter()
    copy_database(backup_path, restored_path)
    restored = Workspace(restored_path)
    actual = snapshot(restored, refs)
    check(actual == expected, "Restored citations or audits differ from their checkpoint.")
    check(restored.review("reviewer", updated_ref, pending_revision) == pending_before,
          "The restored replacement differs from its pending checkpoint state.")
    recovery_ms = elapsed_ms(start)
    return {
        "data_scope": "synthetic UTF-8 quotations",
        "concurrent_clients": 1,
        "batch": {
            "documents": len(refs),
            "ambiguous_drafts": bilingual_ambiguities,
            "published_and_cited": len(actual[0]),
            "outside_workspace_exposures": 0,
        },
        "observed_timings": {
            "intake": summarize(intake_ms),
            "approval": summarize(approval_ms),
            "authorized_search": summarize(search_ms),
        },
        "backup_and_restore": {
            "backup_ms": round(backup_ms, 3),
            "backup_bytes": backup_path.stat().st_size,
            "restore_to_verified_ms": round(recovery_ms, 3),
            "restored_publications": len(actual[0]),
            "restored_audit_events": sum(len(events) for events in actual[1].values()),
            "restored_pending_revision": pending_revision,
            "post_backup_publication_excluded": True,
        },
    }


if __name__ == "__main__":
    with TemporaryDirectory() as temp:
        print(json.dumps(rehearse(Path(temp)), indent=2))
