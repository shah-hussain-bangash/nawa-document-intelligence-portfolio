"""Compare whole-page Arabic receipt OCR with annotation-guided OCR crops."""

import argparse
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import re
from statistics import median
import subprocess
from time import perf_counter

from PIL import Image

from evaluate_arareceipt_regions import LABELS, decimal_amount, ocr_region


DATASET_REVISION = "d995859bd253ad37053faee8bce24b5fa1c265e2"
LANGUAGES = "eng+ara"
PER_COHORT = 12


def select_holdout(rows, excluded, per_cohort=PER_COHORT):
    cohorts = {"arabic_only": [], "mixed": []}
    for row in sorted(rows, key=lambda item: item["id"]):
        if row["id"] in excluded:
            continue
        annotations = row["annotations"]
        text = " ".join(region["text"] for region in annotations)
        has_arabic = re.search(r"[\u0621-\u064a]", text)
        has_total = any(
            region["label"] == 23 and decimal_amount(region["text"]) is not None
            for region in annotations
        )
        if has_arabic and has_total:
            cohort = "mixed" if re.search(r"[A-Za-z]", text) else "arabic_only"
            if len(cohorts[cohort]) < per_cohort:
                cohorts[cohort].append(row)
    if any(len(rows) != per_cohort for rows in cohorts.values()):
        raise ValueError("Not enough eligible holdout receipts in both cohorts")
    return cohorts


def read_words(path, tessdata, psm=6):
    result = subprocess.run(
        ["tesseract", str(path), "stdout", "--tessdata-dir", str(tessdata),
         "-l", LANGUAGES, "--psm", str(psm), "-c", "tessedit_create_tsv=1"],
        capture_output=True, check=True, text=True, timeout=30,
    )
    words = []
    rows = csv.DictReader(io.StringIO(result.stdout), delimiter="\t", quoting=csv.QUOTE_NONE)
    if not rows.fieldnames or not {"level", "left", "top", "width", "height", "text"} <= set(rows.fieldnames):
        raise ValueError("Tesseract did not emit word coordinates in TSV format")
    for row in rows:
        if row["level"] != "5" or not row["text"].strip():
            continue
        x = int(row["left"]) + int(row["width"]) / 2
        y = int(row["top"]) + int(row["height"]) / 2
        words.append((x, y, row["text"].strip()))
    return words


def amount_at(words, quad):
    """Use ground truth only when scoring the spatially localized OCR output."""
    x_values, y_values = quad[::2], quad[1::2]
    tokens = [
        text for x, y, text in words
        if min(x_values) <= x < max(x_values) and min(y_values) <= y < max(y_values)
    ]
    return decimal_amount(" ".join(tokens))


def outcome(predicted, expected):
    if predicted is None:
        return "unparsed"
    return "exact" if predicted == expected else "incorrect"


def evaluate_cohort(rows, root, tessdata):
    fields = {
        field: {"page": Counter(), "crop": Counter()} for field in LABELS.values()
    }
    page_ms, crop_ms = [], []
    skipped = Counter()
    for row in rows:
        path = root / "images" / f"{row['id']:04}.jpg"
        with Image.open(path) as image:
            if image.size != (row["width"], row["height"]):
                raise ValueError(f"Image dimensions differ for receipt {row['id']}")
            start = perf_counter()
            words = read_words(path, tessdata)
            page_ms.append((perf_counter() - start) * 1000)
            crop_elapsed = 0
            for region in row["annotations"]:
                field = LABELS.get(region["label"])
                if field is None:
                    continue
                expected = decimal_amount(region["text"])
                if expected is None:
                    skipped[field] += 1
                    continue
                fields[field]["page"][outcome(amount_at(words, region["box"]), expected)] += 1
                start = perf_counter()
                cropped = ocr_region(image, region["box"], LANGUAGES, tessdata)
                crop_elapsed += (perf_counter() - start) * 1000
                fields[field]["crop"][outcome(cropped, expected)] += 1
            crop_ms.append(crop_elapsed)
    return {
        "receipt_ids": [row["id"] for row in rows],
        "fields": fields,
        "non_numeric_reference_regions_skipped": skipped,
        "median_whole_page_ms": round(median(page_ms), 2),
        "median_cropped_regions_ms_per_receipt": round(median(crop_ms), 2),
    }


def load_cohorts(root):
    rows = [json.loads(line) for line in (root / "metadata.jsonl").read_text().splitlines()]
    baseline_path = Path(__file__).resolve().parents[1] / "evidence" / "arareceipt-region-benchmark.json"
    baseline = json.loads(baseline_path.read_text())
    excluded = {receipt for cohort in baseline["cohorts"].values() for receipt in cohort["receipt_ids"]}
    return select_holdout(rows, excluded)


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
        "tesseract_psm": 6,
        "weights_sha256": {
            lang: hashlib.sha256((args.tessdata / f"{lang}.traineddata").read_bytes()).hexdigest()
            for lang in LANGUAGES.split("+")
        },
        "measured_cost": None,
        "cohorts": {
            cohort: evaluate_cohort(rows, args.dataset, args.tessdata)
            for cohort, rows in cohorts.items()
        },
    }, indent=2))


if __name__ == "__main__":
    main()
