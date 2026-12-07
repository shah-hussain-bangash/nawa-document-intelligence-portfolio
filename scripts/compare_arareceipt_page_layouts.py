"""Compare Tesseract page segmentation modes on a separate receipt holdout."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
from statistics import median
import subprocess
from time import perf_counter

from PIL import Image

from evaluate_arareceipt_pages import (
    DATASET_REVISION, LANGUAGES, amount_at, outcome, read_words, select_holdout,
)
from evaluate_arareceipt_regions import LABELS, decimal_amount


MODES = (6, 3, 11)
PER_COHORT = 7
EARLIER_RECORDS = ("arareceipt-region-benchmark.json", "arareceipt-page-benchmark.json")


def load_cohorts(root):
    evidence = Path(__file__).resolve().parents[1] / "evidence"
    excluded = set()
    for filename in EARLIER_RECORDS:
        record = json.loads((evidence / filename).read_text())
        excluded.update(receipt for cohort in record["cohorts"].values() for receipt in cohort["receipt_ids"])
    rows = [json.loads(line) for line in (root / "metadata.jsonl").read_text().splitlines()]
    return select_holdout(rows, excluded, PER_COHORT)


def evaluate(rows, root, tessdata):
    fields = {mode: {field: Counter() for field in LABELS.values()} for mode in MODES}
    durations = {mode: [] for mode in MODES}
    timeouts = Counter()
    skipped = Counter()
    work = []
    for row in rows:
        path = root / "images" / f"{row['id']:04}.jpg"
        with Image.open(path) as image:
            if image.size != (row["width"], row["height"]):
                raise ValueError(f"Image dimensions differ for receipt {row['id']}")
        references = []
        for annotation in row["annotations"]:
            field = LABELS.get(annotation["label"])
            if field is None:
                continue
            expected = decimal_amount(annotation["text"])
            if expected is None:
                skipped[field] += 1
            else:
                references.append((field, annotation["box"], expected))
        for mode in MODES:
            work.append((mode, path, references))
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = pool.map(lambda job: recognize(job, tessdata), work)
        for mode, references, words, elapsed in results:
            durations[mode].append(elapsed)
            timeouts[mode] += int(words is None)
            for field, box, expected in references:
                predicted = None if words is None else amount_at(words, box)
                fields[mode][field][outcome(predicted, expected)] += 1
    return {
        "receipt_ids": [row["id"] for row in rows],
        "non_numeric_reference_regions_skipped": skipped,
        "modes": {
            mode: {
                "fields": fields[mode],
                "timed_out_receipts": timeouts[mode],
                "median_ocr_ms_per_receipt": round(median(durations[mode]), 2),
            }
            for mode in MODES
        },
    }


def recognize(job, tessdata):
    mode, path, references = job
    start = perf_counter()
    try:
        words = read_words(path, tessdata, mode)
    except subprocess.TimeoutExpired:
        words = None
    return mode, references, words, (perf_counter() - start) * 1000


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path)
    parser.add_argument("tessdata", type=Path)
    args = parser.parse_args()
    cohorts = load_cohorts(args.dataset)
    version = subprocess.check_output(["tesseract", "--version"], text=True).splitlines()[0]
    print(json.dumps({
        "dataset_revision": DATASET_REVISION,
        "tesseract": version,
        "languages": LANGUAGES,
        "concurrent_ocr_workers": 4,
        "weights_sha256": {
            lang: hashlib.sha256((args.tessdata / f"{lang}.traineddata").read_bytes()).hexdigest()
            for lang in LANGUAGES.split("+")
        },
        "cohorts": {
            name: evaluate(rows, args.dataset, args.tessdata)
            for name, rows in cohorts.items()
        },
    }, indent=2))


if __name__ == "__main__":
    main()
