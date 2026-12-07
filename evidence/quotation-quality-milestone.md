# Quotation extraction quality and local workload

Measured 4 December 2026 (Asia/Dubai) on the NAWA Portal v0.6.6 using synthetic data. This report covers the web portal. The Python demo, desktop application, and public live demo have separate revisions.

## Evaluation

Four fixtures were used for development. The frozen held-out set used nine fresh fixtures and three previously seen scan controls. Eleven documents were parseable and one malformed input was rejected by the parser on each revision. English, Arabic, and mixed-language cases included explicitly labeled text columns, an unlabeled table, ambiguous amounts and currencies, and difficult scans. The scoring protocol recorded 49 expected field values and 17 expected blanks.

| Revision | Exact | Incorrect | Abstentions | Complete documents | Verified emitted citations |
| --- | ---: | ---: | ---: | ---: | ---: |
| Accepted portal `83de9c4` | 31 | 1 | 34 | 3 / 11 | 32 / 32 |
| Prior OCR preview `3d8de74` | 35 | 1 | 30 | 4 / 11 | 36 / 36 |
| Candidate `768a00a` | 48 | 0 | 18 | 6 / 11 | 48 / 48 |

The candidate blanked unresolved financial values and supported explicit two-column label/value rows. On the nine fresh fixtures, exact matches rose from 18 to 31. The sole missed supported value was a faded Arabic tax percentage. The citations check verified original page text and document hashes. Review is still required before extracted values can be applied. The focused regression run reported 37 passing tests.

## Local workload and recovery

A separate Compose deployment processed 12 one-page scans with four concurrent clients in 12.844 seconds (0.934 documents/second). Upload HTTP p50/p95 was 16/2062 ms. Upload-to-ready p50/p95 was 6593/12828 ms. The oldest sampled job was six seconds and the sampled queue peaked at nine. The one-CPU worker reached 99.52% sampled CPU and 88.48 MiB sampled memory. In a separate check, the web service stayed ready while the worker stopped and the queued scan reached ready 3.062 seconds after the worker restarted. These measurements cover one run on one host under fixed limits.

## Follow-up verification — 4 December 2026

Running the Playwright driver with the installed Node runtime resolved the earlier local driver failure. The browser rehearsal verified English and Arabic uploads, OCR, source review, comparison, independent simulation approval, and both original source hashes in the printable report after a source replacement. The local run used separate demo analyst and reviewer identities.

A separately frozen tax evaluation used six new Arabic documents, each rendered as a clear 150 DPI scan, a faded 100 DPI scan, and a faded 50 DPI scan. The candidate missed all 12 expected tax rates across those renditions, including four clear-scan cases. It left all six unsupported cases blank and returned zero incorrect rates. Every draft still required human review. These tax-specific results measure a new fixture set and keep the original milestone totals intact. The test did not isolate OCR from label matching.

[Follow-up protocol and per-case results (private application repository)](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/706b2fe91fe6f8309189f9d7ea3d76c5984aa9eb/portal/evals/arabic-tax-v1/README.md)

## Arabic VAT label regression — 4 December 2026

The v5 candidate recognizes the explicit Arabic VAT label `ضريبة القيمة المضافة`. In the regression case, v4 ignored this label and prefilled a separate, conflicting percentage. V5 keeps the field blank when the rates conflict. All six new cases passed on v5, and the focused extraction and history run reported 43 passing tests.

The original frozen evaluation remained at 48 exact and zero incorrect values. In the separate Arabic tax benchmark, all 12 expected tax rates still abstained and no wrong rates were returned. On fresh synthetic development scans, the OCR transcript omitted valid Arabic tax lines, even when the label was already supported. A separate OCR investigation is needed to improve scan coverage.

[Regression evidence and reproduction steps (private application repository)](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/5f90addc596fec12116d4f121e73ea5b7ce85e02/portal/evals/arabic-tax-v1/VAT-ALIAS-REGRESSION.md)

## Arabic OCR profile comparison — 4 December 2026

Six OCR settings processed 16 fresh synthetic scans from eight documents. None recovered a correct Arabic or mixed-language tax rate. The default profile recovered all four English control rates but prefilled 6% in both renditions of one quote with conflicting English and Arabic rates. OCR garbled the competing Arabic line. Arabic-only OCR emitted no wrong tax rates and missed all four English control rates. The default OCR settings were kept. These development results are separate from the original frozen evaluation. [Protocol, results, and reproduction steps (private application repository)](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/82955d7df45cd34436d67a75d0031857c6818145/portal/evals/ocr-profiles-v1/README.md)

## Unreadable Arabic tax guard — 4 December 2026

The v6 draft now leaves tax blank when a readable rate has a competing OCR line with a recognized Arabic tax label and an unreadable value. Replaying 16 previous development transcripts suppressed both false 6% prefills and preserved the four correct English controls. The focused test run reported 50 passed. Both frozen evaluations retained their prior results.

Three experimental single-line OCR profiles recovered zero of six expected Arabic rates even with the tax row supplied. Full-page OCR recovered one. No second pass was added. [Regression and probe evidence (private application repository)](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/9aa23e23f3faa1376056d85d7bd54aaacaf0ca9c/portal/evals/tax-line-probe-v1/README.md)

## Alternate Arabic OCR model comparison — 4 December 2026

NAWA compared its bundled Arabic `tessdata_fast` weights with official `tessdata_best` weights on 14 renditions of seven fresh synthetic quotations. Both models extracted zero of eight Arabic or mixed-language rates, preserved the two English controls, and prefilled an incorrect 4% when OCR omitted the competing Arabic tax line in both versions of one document. The alternate model also produced two wrong net amounts. Median OCR time was 199 ms for the bundled model and 323 ms for the alternate. The bundled weights were retained. [Detailed protocol and results (private application repository)](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/ec00a3ead778b5750ea69288ccea1561a72dc7f3/portal/evals/arabic-model-v1/README.md)

## Original-page review — 4 December 2026

The quotation review dialog now displays the pinned original PDF page alongside draft fields and extracted passages. A synthetic browser check showed the source's competing 16% rate alongside an OCR draft that contained only 4%. The check verified both source pages, exact original download bytes, guest denial, cancellation without a review, and an Arabic mobile layout with a download fallback. The build succeeded and 51 focused tests passed. This is a browser workflow verification. The comparative study with independent reviewers remains unexecuted. [Review evidence and screenshots (private application repository)](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/62f4fe519ad20dd25f62a34cfe627114f5ab8416/portal/evals/source-review-v1/README.md)

## Reviewer pilot prepared — 4 December 2026

The pilot compares a side-by-side view with opening the identical original in another tab. Four counterbalanced assignments use matched synthetic quotations with conflicting, correct, and missing tax rates. The browser dry run covered all four assignments and 24 scripted tasks, including timeout handling and rejection of invalid submissions. No independent reviewers have completed the pilot, so it has no participant accuracy, speed, or usefulness results. [Facilitator kit and dry-run receipt (private application repository)](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/264f2a4b25ee46e373aff89c7752ef3d46b0ca61/portal/evals/reviewer-study-v1/README.md)

## Manual tax entry for scanned quotations — 4 December 2026

In the candidate portal, tax starts blank for drafts backed by an OCR-processed page. The reviewer enters the rate from the pinned original, and the review API rejects blank scan tax submissions. The earlier incorrect OCR suggestion stays in evidence history. Browser rehearsals verified cancellation on the conflicting 4%/16% scan and successful manual entry using English and Arabic numerals on valid scans. The build and 53 focused tests passed. This is a workflow safeguard. The OCR model is unchanged and the independent reviewer pilot remains unexecuted. [Verification report (private application repository)](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/ad1d2f54e7bf8e39475b1820673e0341345d126d/portal/evals/manual-tax-review-v1/README.md)

## Full portal verification — 4 December 2026

Verified application revision [`ad1d2f5`](https://github.com/shah-hussain-bangash/nawa-document-intelligence/commit/ad1d2f54e7bf8e39475b1820673e0341345d126d). The network-disabled Linux suite reported 269 passed and one platform skip. The skipped native Windows process-cleanup check passed separately on Windows. The first local attempt omitted Node.js from its test image. Adding the pinned Node 22 runtime resolved that environment failure without changing the application. [Portal reference checks](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/47315123562) also completed successfully for the same revision, including the disposable migration check, frontend build, and container smoke test. The synthetic demo and Phase 10 Docker checks succeeded independently.

Draft [PR #21](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/21) targets the OCR branch from [PR #17](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/17), which remains open. The existing local portal stayed online. The independent reviewer pilot still awaits participants.

## OCR dependency review — 4 December 2026

PR #21 builds on the exact PR #17 head. A paired development comparison measured 279 ms median OCR processing at the smaller raster versus 405 ms at the former size. The smaller raster missed one additional Arabic tax rate. Both profiles made the same two incorrect tax prefills from one conflicting document, so the downstream manual-tax safeguard remains part of the proposed integration. [Review, measurements, and CI links](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/main/evidence/ocr-dependency-review.md)

## PDF intake and OCR budget boundaries — 4 December 2026

An isolated synthetic API check verified that 60 text pages reached ready and 61 failed during processing. Six scanned pages could produce a draft, while seven scanned pages reached the OCR attempt limit and blocked drafting. Six scanned pages plus a text appendix reached ready. A spatial table left financial fields blank, while explicitly labeled two-column text extracted the expected values. [Boundary results and release implications](document-intake-limits.md)

## Remaining validation

Arbitrary visual tables, degraded scans, longer documents, and workloads above the fixed rehearsal need broader evaluation. The comparative reviewer study is designed and unexecuted. The versioned NEXUS reviewed-evidence proposal awaits cross-project agreement.

[Reproduction commands, protocol and full scoring report (private application repository)](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/348c0959cacac2dd932b436f06a0eff249b78987/portal/QUOTATION-QUALITY-MILESTONE.md) · [Historical testing inventory](https://github.com/shah-hussain-bangash/ai-testing-prompts/tree/HEAD/projects/nawa-document-intelligence)

## Bilingual release checks — 5 December 2026

The scanned rehearsal now checks all six fields and their OCR excerpts on the English and Arabic samples before recording a simulated human review. An incorrect, missing, or ungrounded field fails the rehearsal. The separate held-out gate compares the same source bytes with the frozen v4 reference and catches a lost financial value even if overall accuracy is unchanged. Manual verification of scanned VAT and the independent human-correction tests still apply.

On an isolated Portal v0.6.6 candidate at `776907e8ec13d359ef8773cfc0814804dcdd2878`, 18 focused tests passed. The two live local bundled scans each matched all six fields and completed the independent approval and source-version checks. The 12-fixture held-out comparison returned 48 of 49 supported values correctly, zero incorrect values, 18 abstentions (17 expected blanks and one missed value), and 48/48 linked citations. The malformed fixture was rejected. These are synthetic engineering checks. No participant performance, multimodal fallback, or paid cloud cost was measured. [Draft application PR](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/30) · [Reproduction](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/776907e8ec13d359ef8773cfc0814804dcdd2878/portal/evals/QUOTATION-RELEASE-GATE.md)

The first hosted portal workflow completed the bilingual scan rehearsal then exhausted its readiness retries with HTTP 502 after restarting the API and worker. A workflow-only follow-up at `7f080370e2426a11fa28a3c2c84a076249260996` records direct API readiness, web-to-API connectivity and synthetic service logs on failure. Its YAML and shell syntax passed local validation. [Hosted run](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/47485171602) · [Diagnostics workflow](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/7f080370e2426a11fa28a3c2c84a076249260996/.github/workflows/portal-reference.yml)

All three hosted workflows passed on the follow-up revision, including the portal restart and saved-evidence checks. The failure-only diagnostics skipped on the successful run. The cause of the earlier HTTP 502 remains unidentified. [Successful portal reference run](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/47485619149)

## Local vision fallback evaluation — 5 December 2026

The development comparison used the same 14 archived synthetic PDFs and OCR raster settings. A local Qwen2.5-VL 3B model on the RTX 3080 transcribed tax lines. A deterministic parser accepted an explicit percentage only when the returned lines agreed. The candidate produced three exact rates, one incorrect rate, seven misses and three appropriate blanks. Archived OCR produced two exact rates, two incorrect rates, eight misses and two appropriate blanks.

Both English control renditions matched. The candidate recovered one Arabic rate but returned 4% on a faded bilingual scan that also contained a conflicting 16% line. It timed out on the first call after 60 seconds. Median model-call latency over the remaining 13 requests was 1.86 seconds. The candidate failed the predefined gate and remains outside the portal. These are development results from synthetic scans. [Draft evaluation PR](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/31) · [Method and measured results](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/ea669871be689da22d942c243da51726a032c2fa/portal/evals/vision-tax-v1/README.md)

## Second-reader conflict evaluation — 5 December 2026

Used the same 14 known synthetic scans with checked PDF hashes. Combining line-level OCR with archived whole-page results detected one of the two known conflicts and flagged none of the 12 controls. The clear conflict came from the prior vision read. The second OCR pass still missed the Arabic line in the faded conflict. Median second-pass time was 0.69 seconds.

Eight warmed local vision requests on unreadable line crops did not recover the faded line. They added an erroneous 17% to the clear conflict and produced a false conflict on an Arabic control. Both approaches failed the development gate. A second packaged run reproduced all 14 source and crop hashes, rates and OCR comparison outcomes. The portal continues to require manual verification of scanned VAT. [Draft evaluation PR](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/32) · [Reproduction and results](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/8bae17f2288a033bb44e5e061f691b771a3fe8f0/portal/evals/second-tax-reader-v1/README.md)

## Unresolved VAT in scanned quotation review — 5 December 2026

The draft now lets an analyst mark scanned VAT as missing or conflicting. That action clears the entered rate and confirmation and blocks Apply. The analyst can return to a blank field for another source check or remove the quotation from the current form. Removing a row does not record an extraction review, and changes in an existing case form take effect on save.

The frontend build passed. English and Arabic synthetic Chromium runs verified the unresolved state, keyboard recheck, removal from the new-case form and absence of saved reviews. The standard scanned browser rehearsal also completed comparison, independent simulated approval and printed evidence with both source hashes. This is a workflow test. Independent reviewer outcomes remain pending. [Draft PR #33](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/33) · [Reproduction](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/b10db2359bfeaa0d98dd6500b62f04da882c1726/portal/evals/manual-tax-review-v1/README.md#explicit-unresolved-vat-path)

## Saved quotation correction and source revision — 7 December 2026

**Verified end to end on the local v0.6.6 candidate.** English Chromium reopened a source-backed correction in a fresh session, saved a case revision with the same review ID, and verified that the original reason and full reviewed values remained under source version 1 after version 2 was uploaded. The frontend build passed. The 1 December table retains its historical scope. The public deployment and Arabic browser behavior were outside this check. [Draft PR #36](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/36) · [Reproduction](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/6377c58a51d7534bc8f4e51fb5cd7f0d3e7ee350/portal/evals/review-reopen-v1/README.md)
