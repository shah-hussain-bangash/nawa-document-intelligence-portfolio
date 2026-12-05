# NAWA real supplier quotation evaluation

**Status** Planned. Results require approved real quotations and verified reference answers.

## Corpus and reference answers

- Use 30–50 distinct, anonymised real supplier quotations approved for this evaluation. Count each underlying quotation once. Include Arabic-only, English-only and mixed-language documents. Aim for at least ten Arabic-only examples and report the actual count by language and layout.
- Assign a language cohort by the labels used for the evaluated fields. Keep layout and scan-quality tags. Report how many files were scanned, digital or combined. Remove duplicate revisions and keep evaluation documents out of prompts and regression fixtures before freezing the candidate.
- Use an approved private environment. Redact identifiers and confidential terms while preserving the layout and legibility of authorised scoring fields. If an amount or other field must be redacted, mark it unscorable. Record exclusions with reasons and keep source files, labels and excerpts private. The public preview is reserved for synthetic samples.
- Freeze the eligible inventory and NAWA revision before running. Have a reviewer familiar with the document language record each field, source page and field state before viewing NAWA outputs. Independently verify Arabic-only labels and adjudicate disagreements before scoring.

## Run and score

Use the same six-field schema and source-verification rules as the [bilingual quotation OCR benchmark](quotation-ocr-benchmark.md). Pin the application revision, OCR configuration, model and environment. Record one end-to-end attempt per eligible quotation, including timeout and error outcomes. If the system retries within an attempt, include the retries in elapsed time and billing.

| Measure | Definition |
| --- | --- |
| Exact field accuracy | Correct normalised first-pass values divided by all scorable expected values. Include wrong values, abstentions and values missing after processing failures in the denominator. |
| Unsupported values | Count values emitted when the source lacks that field, and report the number of source-absent opportunities. Track values without supporting page evidence separately. |
| Review rate | Quotations that trigger an extraction-related review flag divided by all attempted quotations. Report incomplete processing and mandatory reviewer checks separately. |
| Latency | Median and p95 elapsed seconds from intake acceptance to first persisted extraction result among completed quotations, with completion and timeout counts. |
| Cost | Mean attributable provider cost per quotation with known costs, including billed retries. Report coverage, currency and meters. Report local compute as unmeasured if no allocation was recorded. |

Normalise Arabic-Indic digits, separators, dates and whitespace using fixed rules. Compare decimal values and currencies exactly under those rules. Record failures by field, language and layout. Use categories such as misread digits, wrong label or value, missing field, unsupported value, invalid evidence page and processing error. Keep review decisions and any override separate from the first-pass score.

## Results to publish after approval

| Cohort | Quotations attempted | Exact fields / scorable fields | Flagged / attempted | Median / p95 seconds | Mean measured cost and coverage |
| --- | ---: | ---: | ---: | ---: | --- |
| English-only | Pending | Pending | Pending | Pending | Pending |
| Arabic-only | Pending | Pending | Pending | Pending | Pending |
| Mixed-language | Pending | Pending | Pending | Pending | Pending |
| Overall | Pending | Pending | Pending | Pending | Pending |

Publish the approved aggregate with sample exclusions, missing cost or timing values, failure counts, the date and configuration tested, and limits related to supplier selection and redaction. Report the Arabic-only cohort separately. Put the measured summary in the README once the evidence report is ready.
