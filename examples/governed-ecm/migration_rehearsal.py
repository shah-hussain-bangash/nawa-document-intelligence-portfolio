"""Dry-run and stage synthetic legacy quotation records in a new ECM database."""

import argparse
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from workflow import SAFE_ID, Workspace, single_field


SAMPLES = Path(__file__).parent / "samples"
MAX_DOCUMENTS = 100
MAX_BYTES = 32_768


@dataclass(frozen=True)
class LegacyDocument:
    legacy_id: str
    workspace: str
    source_bytes: bytes
    sha256: str


@dataclass(frozen=True)
class PlannedDocument:
    reference: str
    legacy: LegacyDocument


def preflight(documents):
    """Validate a bounded synthetic batch before opening a target store."""
    if not 1 <= len(documents) <= MAX_DOCUMENTS:
        raise ValueError("Migration batch must contain 1 to 100 records.")
    by_legacy_id = {}
    target_references = set()
    replayed = 0
    for document in documents:
        if not SAFE_ID.fullmatch(document.legacy_id):
            raise ValueError("Legacy IDs must be uppercase letters, digits or hyphens.")
        if document.workspace != "procurement":
            raise ValueError("Legacy workspace has no approved mapping in this rehearsal.")
        if not 1 <= len(document.source_bytes) <= MAX_BYTES:
            raise ValueError("Each source must contain 1 to 32,768 UTF-8 bytes.")
        if hashlib.sha256(document.source_bytes).hexdigest() != document.sha256:
            raise ValueError("A source checksum differs from its manifest record.")
        prior = by_legacy_id.get(document.legacy_id)
        if prior is not None:
            if prior.legacy != document:
                raise ValueError("A legacy ID maps to conflicting source records.")
            replayed += 1
            continue
        content = document.source_bytes.decode("utf-8")
        single_field(content, "supplier")
        reference = single_field(content, "reference")
        if not SAFE_ID.fullmatch(reference):
            raise ValueError("Quotation references must be uppercase letters, digits or hyphens.")
        if reference in target_references:
            raise ValueError("Multiple legacy IDs map to the same target reference.")
        target_references.add(reference)
        by_legacy_id[document.legacy_id] = PlannedDocument(reference, document)
    return list(by_legacy_id.values()), replayed


def stage_migration(documents, destination=None):
    """Expose only a reconciled fresh staging database. A dry run writes no files."""
    plan, replayed = preflight(documents)
    report = {
        "mode": "dry_run" if destination is None else "stage",
        "input_records": len(documents),
        "distinct_planned": len(plan),
        "duplicates_skipped": replayed,
        "migrated_pending": 0,
        "published": 0,
        "mapping": [
            {"legacy_id": item.legacy.legacy_id, "reference": item.reference, "sha256": item.legacy.sha256}
            for item in plan
        ],
    }
    if destination is None:
        return report
    destination = Path(destination)
    if destination.exists() or destination.is_symlink():
        raise FileExistsError("Choose a new staging database path.")
    with TemporaryDirectory(prefix="nawa-migration-", dir=destination.parent) as scratch:
        staged_path = Path(scratch) / "staged.sqlite"
        workspace = Workspace(staged_path)
        for item in plan:
            ref, version = workspace.ingest("analyst", item.legacy.source_bytes)
            copied = workspace.review("reviewer", ref, version)
            if ref != item.reference or version != 1:
                raise RuntimeError("Staged reference or revision differs from the plan.")
            if copied["source_sha"] != item.legacy.sha256 or copied["status"] != "pending":
                raise RuntimeError("Staged source or review status failed reconciliation.")
            if workspace.search("buyer", ref):
                raise RuntimeError("Pending migrated content is visible to buyers.")
        # The temporary file lives on the same filesystem. The hard link refuses to replace a target.
        os.link(staged_path, destination)
    report["migrated_pending"] = len(plan)
    return report


def fixture(legacy_id, name):
    content = (SAMPLES / name).read_bytes()
    return LegacyDocument(legacy_id, "procurement", content, hashlib.sha256(content).hexdigest())


def synthetic_batch():
    english = fixture("LEGACY-001", "english-quotation.txt")
    arabic = fixture("LEGACY-002", "arabic-quotation.txt")
    return [english, arabic, english]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", type=Path, help="Fresh staging SQLite path. Omit for a dry run.")
    args = parser.parse_args()
    print(json.dumps(stage_migration(synthetic_batch(), args.stage), indent=2))
