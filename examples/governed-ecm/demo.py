"""Run the public synthetic intake, review and publication walkthrough."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory

from workflow import AccessDenied, ReviewRequired, Workspace


def run(database):
    store = Workspace(database)
    samples = Path(__file__).parent / "samples"
    arabic_source = (samples / "arabic-quotation.txt").read_bytes()
    reference, version = store.ingest("analyst", arabic_source)
    print("Pending search:", store.search("buyer", reference))
    draft = store.review("reviewer", reference, version)
    print("Conflicting source totals:", draft["total_candidates"])
    try:
        store.approve("analyst", reference, version, draft["source_sha"], reason="Attempt self-approval")
    except AccessDenied:
        print("Submitter approval denied.")
    try:
        store.approve("reviewer", reference, version, draft["source_sha"], reason="No line selected")
    except ReviewRequired:
        print("Conflicting values require a reviewer to select a source line.")
    store.approve("reviewer", reference, version, draft["source_sha"],
                  line=3, reason="Checked original synthetic quotation and selected line 3.")
    print("Authorized result:", json.dumps(store.search("buyer", reference), ensure_ascii=False))
    print("Outside-workspace result:", store.search("other-buyer", reference))
    print("Audit trail:", json.dumps(store.audit("reviewer", reference), ensure_ascii=False))

    english_source = (samples / "english-quotation.txt").read_bytes()
    reference, version = store.ingest("analyst", english_source)
    draft = store.review("reviewer", reference, version)
    store.approve("reviewer", reference, version, draft["source_sha"], reason="Checked the single total.")
    print("English result:", json.dumps(store.search("buyer", reference), ensure_ascii=False))


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        run(Path(directory) / "example.sqlite")
