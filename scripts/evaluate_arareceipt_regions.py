"""Measure numeric OCR on labelled AraReceipt regions without exporting receipt text."""

import argparse
from collections import Counter
from decimal import Decimal
import io
import json
from pathlib import Path
import re
from statistics import median
import subprocess
from time import perf_counter
import unicodedata

from PIL import Image


LABELS = {17: "subtotal", 19: "tax_amount", 23: "total"}
LANG_CONFIGS = ("eng", "eng+ara")


def decimal_amount(text):
    text = "".join(
        str(unicodedata.decimal(char)) if char.isdecimal() else char
        for char in text if unicodedata.category(char) != "Cf"
    ).strip()
    text = text.replace("٫", ".").replace("٬", ",")
    if not re.fullmatch(r"[+-]?(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\.[0-9]+)?", text):
        return None
    return Decimal(text.replace(",", ""))


def select(rows):
    cohorts = {"arabic_only": [], "mixed": []}
    for row in sorted(rows, key=lambda item: item["id"]):
        text = " ".join(region["text"] for region in row["annotations"])
        if not re.search(r"[\u0621-\u064a]", text) or not any(
            region["label"] == 23 for region in row["annotations"]
        ):
            continue
        key = "mixed" if re.search(r"[A-Za-z]", text) else "arabic_only"
        if len(cohorts[key]) < 8:
            cohorts[key].append(row)
    return cohorts


def ocr_region(image, box, languages, tessdata):
    x, y = box[::2], box[1::2]
    bounds = (max(0, min(x)), max(0, min(y)), min(image.width, max(x)), min(image.height, max(y)))
    if bounds[0] >= bounds[2] or bounds[1] >= bounds[3]:
        raise ValueError("Invalid annotation bounds")
    with io.BytesIO() as png:
        image.crop(bounds).save(png, format="PNG")
        out = subprocess.run(
            ["tesseract", "stdin", "stdout", "--tessdata-dir", str(tessdata),
             "-l", languages, "--psm", "6"],
            input=png.getvalue(), capture_output=True, check=True, timeout=15,
        )
    return decimal_amount(out.stdout.decode("utf-8"))


def evaluate(cohorts, root, tessdata):
    results = {}
    for key, rows in cohorts.items():
        counters = {mode: {field: Counter() for field in LABELS.values()} for mode in LANG_CONFIGS}
        timings = {mode: [] for mode in LANG_CONFIGS}
        skipped = Counter()
        for row in rows:
            path = root / "images" / f"{row['id']:04}.jpg"
            with Image.open(path) as image:
                if image.size != (row["width"], row["height"]):
                    raise ValueError(f"Image dimensions differ from annotations for ID {row['id']}")
                receipt_ms = Counter()
                for region in row["annotations"]:
                    field = LABELS.get(region["label"])
                    if field is None:
                        continue
                    expected = decimal_amount(region["text"])
                    if expected is None:
                        skipped[field] += 1
                        continue
                    for mode in LANG_CONFIGS:
                        start = perf_counter()
                        predicted = ocr_region(image, region["box"], mode, tessdata)
                        receipt_ms[mode] += (perf_counter() - start) * 1000
                        status = "unparsed" if predicted is None else "exact" if predicted == expected else "incorrect"
                        counters[mode][field][status] += 1
                for mode in LANG_CONFIGS:
                    if receipt_ms[mode]:
                        timings[mode].append(receipt_ms[mode])
        results[key] = {
            "receipt_ids": [row["id"] for row in rows],
            "non_numeric_reference_regions_skipped": skipped,
            "ocr": {
                mode: {
                    "fields": counters[mode],
                    "timed_receipts": len(timings[mode]),
                    "median_ms_per_receipt_regions": round(median(timings[mode]), 2) if timings[mode] else None,
                }
                for mode in LANG_CONFIGS
            },
        }
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path)
    parser.add_argument("tessdata", type=Path)
    args = parser.parse_args()
    rows = [json.loads(line) for line in (args.dataset / "metadata.jsonl").read_text().splitlines()]
    version = subprocess.check_output(["tesseract", "--version"], text=True).splitlines()[0]
    print(json.dumps({
        "tesseract": version,
        "cost": None,
        "cohorts": evaluate(select(rows), args.dataset, args.tessdata),
    }, indent=2))


if __name__ == "__main__":
    main()
