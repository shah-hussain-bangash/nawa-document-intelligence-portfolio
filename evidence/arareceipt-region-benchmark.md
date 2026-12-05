# Public Arabic receipt OCR baseline

This experiment tested the OCR language configuration on real receipt images from [AraReceipt](https://huggingface.co/datasets/IslamMesabah/AraReceipt/tree/d995859bd253ad37053faee8bce24b5fa1c265e2), which the publisher describes as human-reviewed Arabic retail receipts derived from ReceiptSense and released under MIT. The input corpus is retail receipts. This experiment uses the supplied amount boxes to measure text recognition in those regions. Full-page field detection, VAT-rate extraction and performance on supplier quotations require separate evaluation.

## Results

| Cohort | Receipts | Numeric regions | English OCR exact | English + Arabic OCR exact | English / bilingual median scan-region time per receipt |
| --- | ---: | ---: | ---: | ---: | ---: |
| Arabic-only by annotation script | 8 | 23 | 20/23 | 21/23 | 337.68 / 358.06 ms |
| Arabic and Latin by annotation script | 8 | 20 | 12/20 | 13/20 | 278.07 / 271.16 ms |
| Combined | 16 | 43 | 32/43 | 34/43 | — |

The bilingual configuration recognized one additional Arabic-only total and one additional mixed-script subtotal. Two mixed-script total boxes still produced incorrect numeric values under both configurations. Seven bilingual outputs could not be parsed as standalone amounts. One mixed-script tax annotation was excluded because its reference was not a standalone amount. The bilingual accuracy is 34/43 (79.1%) across annotated regions. There can be multiple regions for a field on one receipt.

The timing covers crop creation and serial Tesseract calls on one CPU environment on 5 December 2026. It excludes download and image loading. The run called no paid model API. Infrastructure and electricity cost per document were unmeasured.

## Reproduce

Download `metadata.jsonl` and the JPEG files for the receipt IDs in [the aggregate result](arareceipt-region-benchmark.json) from the pinned source above into a local directory with its `images/` structure. The script takes the first eight eligible receipt IDs in each cohort, in ascending order. Eligibility requires an Arabic letter in the annotations and a labeled total. Cohort assignment is based on the presence or absence of ASCII Latin letters in the annotations. Amounts are normalized across digit shapes and supported decimal separators before exact comparison.

Run with Python, Pillow and Tesseract 5.5.0. Supply a local tessdata directory containing the two language weights used in the run, identified by SHA-256 below.

```text
eng.traineddata  7d4322bd2a7749724879683fc3912cb542f19906c83bcc1a52132556427170b2
ara.traineddata  e7d6494e2ef249ee97ad151eb01e0e6ae3aaf429256442ad6af534862a2a8c0f
```

```bash
OMP_THREAD_LIMIT=1 python3 scripts/evaluate_arareceipt_regions.py /path/to/arareceipt /path/to/tessdata
```

The [script](../scripts/evaluate_arareceipt_regions.py) emits counts, receipt IDs and timings. Raw images, OCR strings and annotations stay with the source dataset and local runner.
