# Bilingual quotation evaluation

**7 December 2026 · Portal v0.6.6 · Synthetic local evidence**

NAWA extracts six core fields for quotation review. The candidate handles bidirectional marks at the edges of labelled fields while keeping the original page text in its evidence. It continues to withhold unclear values and to require review before use.

| Scope | Count or revision |
| --- | --- |
| Baseline | `03c35e6e614b308f4646b1e95ea2873c27e04fa2`, `labelled-quotation-v6` |
| Candidate frozen before scoring | `dcc7e9df8817d7943aa0eaf319e433a4acbd2af0`, `labelled-quotation-v7` |
| Frozen fixture and scoring protocol | `a277b8d9eae242aa0dadd28b18f176b54cad9c0a` |
| Development | Three separate synthetic documents |
| Held-out scoring | Three Arabic-only, three English-only, three mixed-language, and one malformed input |

## Baseline and candidate

| Cohort | Files | Exact fields | Incorrect outputs | Abstentions | Correct citations |
| --- | ---: | ---: | ---: | ---: | ---: |
| Arabic only | 3 | 9 → 15 | 1 → 0 | 8 → 3 | 9 → 15 |
| English only | 3 | 13 → 13 | 0 → 0 | 5 → 5 | 13 → 13 |
| Mixed | 3 | 11 → 15 | 0 → 0 | 7 → 3 | 11 → 15 |
| Malformed digital PDF | 1 | Rejected in both | — | — | — |
| **Total** | **10** | **33 → 43** | **1 → 0** | **20 → 11** | **33 → 43** |

| Layout | Files | Exact fields | Incorrect outputs | Abstentions | Correct citations |
| --- | ---: | ---: | ---: | ---: | ---: |
| Labelled UTF-8 text | 4 | 8 → 18 | 1 → 0 | 15 → 6 | 8 → 18 |
| Two-column UTF-8 text | 2 | 12 → 12 | 0 → 0 | 0 → 0 | 12 → 12 |
| Labelled digital PDF | 2 | 7 → 7 | 0 → 0 | 5 → 5 | 7 → 7 |
| Two-column digital PDF | 1 | 6 → 6 | 0 → 0 | 0 → 0 | 6 → 6 |

The 54 field slots contained 43 supported values and 11 intentionally unresolved values. The candidate returned all supported values and abstained on the 11 unresolved slots. It retained every correct baseline field. A correct citation required the annotated original line and page, the matching normalized value, and the pinned original hash, document identifier, and version. Complete drafts rose from four to six of nine valid inputs. Every valid draft still required human review.

| Field, nine slots each | Exact | Incorrect | Abstained |
| --- | ---: | ---: | ---: |
| Supplier | 8 → 9 | 1 → 0 | 0 → 0 |
| Net amount | 4 → 6 | 0 → 0 | 5 → 3 |
| Currency | 5 → 7 | 0 → 0 | 4 → 2 |
| Tax | 4 → 6 | 0 → 0 | 5 → 3 |
| Delivery | 6 → 7 | 0 → 0 | 3 → 2 |
| Validity | 6 → 8 | 0 → 0 | 3 → 1 |

## Reproduce and interpret

Run the [pinned evaluation instructions](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/codex/nawa-flagship-bilingual-evidence/portal/evals/QUOTATION-BIDI-RESULTS.md) in an authorized application checkout. Use the frozen manifest, separate baseline source, and locked dependencies. The fixture manifest SHA-256 was `2d120a7be87558477a57be55a185bad5b3b2c4a27d14b79fee8768db9e56c875`. All 44 focused application tests passed, including the boundary-mark and internal-number cases, with one dependency deprecation warning.

The locked Windows run used Python 3.12.15 and pypdf 6.10.0. Median fixture generation, parsing and extraction time across nine valid inputs was 1.4 ms for the baseline and 1.1 ms for the candidate. These are local single-pass observations. The deterministic path made zero metered inference requests, and energy and hardware costs were unmeasured. Image-only scans are covered by a separate evaluation. [Fresh scanned quotation results](bilingual-scanned-quotation-evaluation.md) · [Historical OCR benchmark](quotation-ocr-benchmark.md)

No approved real quotations, independent answer checking, or reviewer timing was available for this evaluation. The [manual versus assisted pilot](quotation-review-pilot.md) remains planned.

## Linux reproduction — 17 December 2026

Reproduced the pinned baseline and candidate using the source files required by the evaluation, Python 3.12.16, and pypdf 6.10.0. The fixture manifest matched the published SHA-256. Exact fields and correct citations reproduced at **33 baseline → 43 candidate**. The candidate had zero incorrect values, 11 expected abstentions, and one rejected malformed file. Its per-fixture release gate passed. [Dated machine-readable results](bilingual-quotation-reproduction-2026-12-17.json)

| Local fixture timing | Baseline | Candidate |
| --- | ---: | ---: |
| Accepted-fixture observations | 90 | 90 |
| Median | 0.5 ms | 0.4 ms |
| p95, nearest rank | 20.5 ms | 20.4 ms |

These are ten repeated passes over the same nine accepted synthetic fixtures per revision, run in alternating order. The timing includes fixture generation, parsing and extraction. It excludes process startup and application services. The synthetic benchmark involved no model calls or metered inference. The timing is a narrow reproduction, with independent human review and operational latency still pending.

## Historical workflow screenshot

![Synthetic procurement evidence report showing two reviewed quotations and their source versions](../images/nawa-synthetic-procurement-report.png)

Historical local v0.6.6 demonstration on 1 December 2026. Both quotations and the reviewer role are synthetic. This illustrates the report workflow apart from the current extraction comparison.
