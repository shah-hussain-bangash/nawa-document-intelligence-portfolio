# Full-page Arabic receipt OCR holdout

**Measured on 6 December 2026.** The same bilingual Tesseract configuration processed **24 public receipt scans** from a pinned [AraReceipt revision](https://huggingface.co/datasets/IslamMesabah/AraReceipt/tree/d995859bd253ad37053faee8bce24b5fa1c265e2). Across **116 numeric annotations**, whole-page OCR recognized **42 exact values**, compared with **86 exact values** when OCR was given one annotated crop at a time.

| Annotation-script cohort | Receipts | Numeric regions | Whole page exact / incorrect / unparsed | Crops exact / incorrect / unparsed | Median page / crop time per receipt |
| --- | ---: | ---: | ---: | ---: | ---: |
| Arabic only | 12 | 56 | 19 / 4 / 33 | 42 / 8 / 6 | 1,324.54 / 409.85 ms |
| Arabic and Latin | 12 | 60 | 23 / 6 / 31 | 44 / 7 / 9 | 1,227.14 / 515.40 ms |
| All | 24 | 116 | 42 / 10 / 64 | 86 / 15 / 15 | — |

For annotated totals, whole-page OCR matched **16/39** values and cropped OCR matched **27/39**. Both methods matched **2/5** annotated tax amounts. The benchmark has limited tax coverage and measures amounts, not tax rates. Some receipts have multiple annotated regions for the same field.

## How the comparison works

The holdout excludes all 16 receipts from the [earlier region benchmark](arareceipt-region-benchmark.md). It selects the first 12 eligible receipt IDs in each annotation-script cohort, sorted by ID. A receipt needs Arabic annotation text and at least one numeric total annotation. An annotation containing Latin letters places the document in the mixed cohort. Ten amount annotations were excluded because their reference text was not a standalone number.

For the whole-page condition, Tesseract received the original scan with no crop coordinates. The scorer used annotated boxes afterward to group OCR words by their centers and compare the resulting amount to the reference. In the cropped condition, the same boxes defined inputs to Tesseract. Both runs used Tesseract 5.5.0, `eng+ara`, page segmentation mode 6 and a thread limit of one. The two conditions do not measure automatic field identification because the scorer knows each reference region. Timings cover local OCR subprocesses and parsing. No paid API was called and infrastructure cost was unmeasured.

This public result isolates OCR behavior on retail receipts. It does not measure supplier quotations, NAWA's portal field extractor, or customer deployment. Cropping is a diagnostic comparison using known regions. The gap supports testing layout-aware region detection and retaining human review for uncertain financial values.

## Reproduce

Download `metadata.jsonl` and the images identified in the [aggregate record](arareceipt-page-benchmark.json) from the pinned dataset revision. Keep the dataset's `images/NNNN.jpg` layout. Install Python with Pillow 13.0.0 and Tesseract 5.5.0. Use the English and Arabic weights identified by SHA-256 in the record. The Arabic weights in this run are from [tessdata_fast 4.1.0](https://github.com/tesseract-ocr/tessdata_fast/tree/4.1.0).

```bash
OMP_THREAD_LIMIT=1 python3 scripts/evaluate_arareceipt_pages.py /path/to/arareceipt /path/to/tessdata
```

The public record contains counts, timing, and source IDs. It excludes receipt images, annotated text, and raw OCR output.
