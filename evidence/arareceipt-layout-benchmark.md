# Full-page Arabic receipt OCR layout comparison

**Measured on 7 December 2026** across 14 additional public receipt scans and 42 numeric reference regions. Sparse-text mode recovered more exact values and also returned more incorrect values than the single-block baseline.

| Whole-page mode | Arabic-only exact / incorrect / unparsed | Mixed exact / incorrect / unparsed | All exact / incorrect / unparsed | Scan timeouts |
| --- | ---: | ---: | ---: | ---: |
| 6, single block | 4 / 0 / 13 | 5 / 2 / 18 | 9 / 2 / 31 | 0 |
| 3, automatic | 1 / 1 / 15 | 2 / 1 / 22 | 3 / 2 / 37 | 0 |
| 11, sparse text | 11 / 1 / 5 | 9 / 3 / 13 | 20 / 4 / 18 | 1 |

For totals alone, sparse text matched 10/20 references and produced three incorrect values. Single-block matched 3/20 with two incorrect values. Only one tax amount was eligible across both cohorts. These results support investigating sparse text as a secondary review aid. They do not support replacing the default or automatically accepting recovered amounts.

## Method

The fixed comparison runs the same scan through Tesseract mode 6 (single text block), mode 3 (automatic page segmentation), and mode 11 (sparse text). Every run uses the same bilingual language weights and original full-page image. Ground-truth amount boxes are used after OCR to score recognized values. A timed-out page contributes unparsed results for all of its numeric reference regions. The runner limits each invocation to 30 seconds and runs up to four single-threaded OCR processes concurrently. Recorded durations are specific to this run and may include contention. The benchmark covers localized text recognition on retail receipts. Supplier quotation extraction and automatic identification of financial fields require separate evaluation.

The source is the same [pinned AraReceipt revision](https://huggingface.co/datasets/IslamMesabah/AraReceipt/tree/d995859bd253ad37053faee8bce24b5fa1c265e2) as the earlier benchmark. Select the first seven eligible scans per annotation-script cohort in ascending receipt ID order, excluding all 40 images used in the [region baseline](arareceipt-region-benchmark.md) and [first full-page comparison](arareceipt-page-benchmark.md). Each scan has Arabic annotations and a numeric total annotation. Mixed receipts also have Latin letters in the annotations. Multiple amount regions may belong to the same receipt, so region counts do not represent independently sampled receipts.

## Reproduce

Download `metadata.jsonl` and the 14 images listed in the [aggregate record](arareceipt-layout-benchmark.json). Use the dataset layout and the same Tesseract, Pillow, and language weights as the [first full-page comparison](arareceipt-page-benchmark.md).

```bash
OMP_THREAD_LIMIT=1 python3 scripts/compare_arareceipt_page_layouts.py /path/to/arareceipt /path/to/tessdata
```

The public record publishes totals, timing, and receipt IDs. It contains no source images, annotated text, or raw OCR output.
