# NAWA real supplier quotation evaluation

**Status** Planned. Results require approved real quotations and verified reference answers.

## Corpus and reference answers

- Use 30–50 distinct, anonymised real supplier quotations approved for this evaluation. Count each underlying quotation once. Include Arabic-only, English-only and mixed-language documents. Aim for at least ten Arabic-only examples and report the actual count by language and layout.
- Assign a language cohort by the labels used for the evaluated fields. Keep layout and scan-quality tags. Report how many files were scanned, digital or combined. Remove duplicate revisions and keep evaluation documents out of prompts and regression fixtures before freezing the candidate.
- Use an approved private environment. Redact identifiers and confidential terms while preserving the layout and legibility of authorised scoring fields. If an amount or other field must be redacted, mark it unscorable. Record exclusions with reasons and keep source files, labels and excerpts private. The public preview is reserved for synthetic samples.
- Freeze the eligible inventory and application revisions before running. Have a reviewer familiar with the document language record all six field states and supporting pages before viewing NAWA outputs. Have a separate qualified checker verify the reference answers, including all Arabic-only entries. Adjudicate disagreements and freeze the checked key before evaluation.

## Independent reference handoff

Give the reference reviewer and separate checker their own blank worksheets and the coded approved originals. Keep NAWA output and the other person's decisions out of each handoff. The local comparison validates coverage and page numbers and identifies differing states, values, pages or source labels. The private disagreement list retains the coded field and type of difference. The separate returns retain the answers. The facilitator resolves differences against the originals and freezes the checked key before either arm runs.

On 14 December 2026, seven scripted checks exercised the handoff with 30 synthetic PDFs and 180 compared fields. Even complete agreement leaves facilitator review pending. No independent real-document answers were received. [Handoff verification](verification/independent-quotation-references.json)

## Run and score

Use the same six-field schema and source-verification rules as the [bilingual quotation OCR benchmark](quotation-ocr-benchmark.md). Pin the application revision, OCR configuration, model and environment. Record one end-to-end attempt per eligible quotation, including timeout and error outcomes. If the system retries within an attempt, include the retries in elapsed time and billing.

| Measure | Definition |
| --- | --- |
| Exact field accuracy | Correct normalised first-pass values divided by all scorable expected values. Include wrong values, abstentions and values missing after processing failures in the denominator. |
| Unsupported values | Count values emitted when the source lacks that field, and report the number of source-absent opportunities. Track values without supporting page evidence separately. |
| Review rate | Quotations that trigger an extraction-related review flag divided by all attempted quotations. Report incomplete processing and mandatory reviewer checks separately. |
| Intake latency | From intake acceptance to the first poll that observes the persisted terminal state. Report count, median and p95 among completed quotations alongside failures and timeouts. |
| Draft response latency | From sending the quotation-draft request to receiving its response. Report a separate count, median and p95 among completed quotations. |
| Cost | Mean attributable provider cost per quotation with known costs, including billed retries. Report coverage, currency and meters. Report local compute as unmeasured if no allocation was recorded. |

Normalise Arabic-Indic digits, separators, dates and whitespace using fixed rules. Compare decimal values and currencies exactly under those rules. Record failures by field, language and layout. Use categories such as misread digits, wrong label or value, missing field, unsupported value, invalid evidence page and processing error. Keep review decisions and any override separate from the first-pass score.

## Compare revisions on the same quotations

Use one frozen manifest, one checked answer key and byte-identical PDF originals for both application revisions. The intake check records the CSV and PDF hashes. The scorer verifies the files again before reporting and rejects a changed or missing PDF. Keep the manifest, answers and raw run sheets in the private evaluation workspace. A hash match establishes file identity. The facilitator verifies permission, redaction and reference accuracy separately.

Record separate attempt and field sheets for the baseline and candidate. Freeze the full Git SHAs, OCR language data and limits, model or prompt version where applicable, resource settings and measurement window before the run. Keep diagnostic and tuning documents outside the held-out corpus. Use the same time and cost definitions for both revisions.

Report how many quotations were attempted by both revisions, by either revision alone, or by neither. For the shared attempts, count exact fields, incorrect fields, abstentions, failures and source-evidence correctness by language, layout and document type. Keep failures in the scorable field denominator. For each timing interval, report a matched change only where both attempts completed and both runs measured that interval. Older attempt sheets can supply intake observations without draft observations. Compare provider cost only where both attempts had measured costs in the same currency. Label comparisons of partial runs and report the shared sample size.

**Method verification on 11 December 2026.** The local evaluator was exercised with 30 byte-distinct variants of a synthetic PDF and scripted attempt records. It rejected changed and missing originals, distinguished partial from complete pairing, checked matched timing and cost calculations, and excluded individual document codes and answers from the aggregate. This verifies the scoring procedure. Real-document results remain pending.

**Reference-page preflight on 14 December 2026.** Intake and scoring now check each cited page against the page count of the corresponding frozen PDF. The local regression used 30 synthetic PDFs and the portal-pinned `pypdf==6.10.0`. It accepted first and last pages and rejected a nonexistent page at intake and scoring, including when the scoring receipt matched the reference file's checksum. An unreadable original with no cited answers can still be logged as a processing failure. The independent checker still verifies that the cited page supports the answer. [Preflight evidence](verification/quotation-reference-page-preflight.json)

## Reference revisions and dependency check

The proposed baseline is `811cd549e5dbd834395845bb787ea563ee99877b` with extractor v10. The proposed candidate is `eb6e82fb601cc324418f46ac2c7b205ccc72d280` with extractor v12, the Arabic Analytics draft that completed the local bilingual scanned workflow. The earlier synthetic comparison established the v10 versus v12 safeguard trade-off. This pair will measure it on approved real quotations once the corpus is available.

On 14 December 2026, both extractors loaded in one offline worker dependency image, with the baseline backend mounted read-only. They matched on English and Arabic OCR settings, Tesseract 5.5.0, Poppler 25.03.0, PyPDF 6.10.0 and both trained-data hashes. Neither probe attempted a quotation. The first offline build could not fetch Debian OCR packages. A subsequent normal local Docker build from the tracked v10 source started a disposable full portal on schema `7f0600000001` and passed the baseline's tracked English and Arabic scanned-quotation workflow. It rejected a draft from an incomplete scan with HTTP 409 and rejected malformed intake with HTTP 422. The v10 and v12 worker images matched on the measured OCR dependencies. Keep resource limits, timeouts and timing rules fixed before the real runs. [Initial dependency probe](verification/quotation-evaluation-runtime.json) · [Standalone baseline evidence](verification/standalone-v10-baseline-811cd54.json)

## Paired synthetic portal rehearsal

On 14 December 2026, the pinned v10 and v12 portals processed the same eight frozen English, Arabic and mixed-language scans through the local HTTP workflow. All eight reached OCR-ready on both revisions, required review and retained the original PDF hash in the download and draft source. The frozen answer key covers delivery duration and validity date.

| Outcome | v10 baseline | v12 candidate |
| --- | ---: | ---: |
| Exact delivery prefills with matching OCR page excerpts | 4 | 0 |
| Answerable delivery values withheld | 2 | 6 |
| Unsupported delivery fields left blank | 2 | 2 |
| Answerable validity dates withheld | 7 | 7 |
| Ambiguous validity dates left blank | 1 | 1 |

Neither revision emitted an incorrect delivery or validity value on this set. In v12, all four guarded fields started blank for manual review. From upload acceptance to first observed terminal state, the local medians were 2.70 seconds for v10 and 2.61 seconds for v12. These are two serial eight-file runs with 200 ms polling. They establish the measurement path and the coverage trade-off. Reviewer-effort, real-document accuracy and performance conclusions require separate evidence. [Paired synthetic results](verification/paired-synthetic-portal-20261214.json)

**Timing-method verification on 14 December 2026.** Scripted runs on 30 synthetic PDFs checked separate intake and draft counts, nearest-rank p95, matched timing differences, and disclosure minimums. An older attempt sheet retained its intake values and produced no draft timings. Reviewer time belongs to the separate human pilot. [Timing-method evidence](verification/quotation-timing-measurements.json)

## Results to publish after approval

| Cohort | Quotations attempted | Exact fields / scorable fields | Flagged / attempted | Median / p95 seconds | Mean measured cost and coverage |
| --- | ---: | ---: | ---: | ---: | --- |
| English-only | Pending | Pending | Pending | Pending | Pending |
| Arabic-only | Pending | Pending | Pending | Pending | Pending |
| Mixed-language | Pending | Pending | Pending | Pending | Pending |
| Overall | Pending | Pending | Pending | Pending | Pending |

Publish the approved aggregate with sample exclusions, missing cost or timing values, failure counts, the date and configuration tested, and limits related to supplier selection and redaction. Report the Arabic-only cohort separately. Put the measured summary in the README once the evidence report is ready.

## Review aggregate results before disclosure

Keep the full aggregate in the private evaluation workspace. The optional disclosure-review draft excludes free-text layout tags and uses the facilitator's agreed minimum for language and document-type groups. If a group falls below the minimum, the draft withholds its entire breakdown to prevent deduction from adjacent subtotals. Timing and cost figures use their own measurement coverage. The draft still requires review and approval before release.

On 14 December 2026, eight scripted regression checks exercised this draft on 30 synthetic PDFs with `pypdf==6.10.0`. They covered private label exclusion, small groups, paired measurements and preservation of the full private report. No real results were produced. [Verification record](verification/quotation-disclosure-draft.json)
