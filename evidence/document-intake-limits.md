# NAWA document intake and drafting limits

Measured 4 December 2026 in Dubai on [NAWA Portal v0.6.6 candidate `ad1d2f5`](https://github.com/shah-hussain-bangash/nawa-document-intelligence/commit/ad1d2f54e7bf8e39475b1820673e0341345d126d). This isolated API rehearsal used the already built candidate image, test sign-in and a temporary synthetic SQLite database. The container used one CPU, 1 GiB of memory and no network. Worker ingestion ran inline for the test. The previously frozen evaluation datasets were outside this check.

## Observations

| Synthetic fixture | Final processing state | Draft request | Observed result |
| --- | --- | --- | --- |
| 60 text pages | Ready | 200 | A 9% tax rate and validity date on page 60 were extracted. |
| 61 text pages | Failed | 409 | The API accepted the upload for processing with 202, then the document failed validation. |
| Six scanned pages | Ready | 200 | OCR processed all six pages. The draft required manual tax entry. |
| Seven scanned pages | Needs OCR | 409 | OCR processed six pages. Page seven remained blank and prevented a draft. |
| Six scanned pages plus one text appendix | Ready | 200 | All seven pages were saved. The text appendix did not use an OCR attempt. |
| Unlabeled spatial table | Ready | 200 | No quotation fields were prefilled, including amount, currency and tax. |
| Explicit two-column text rows | Ready | 200 | The draft recorded 815.00 AED and 7% tax from explicit labels. |
| Faded Arabic page plus a text appendix | Ready | 200 | The supplier remained blank and tax required manual entry. The draft retained the amount, currency, delivery and validity. |

The six- and seven-scan fixtures repeated a bundled synthetic scanned page to exercise the attempt budget. They did not represent six independently designed pages. The faded Arabic fixture used a 70 DPI grayscale rendition of the bundled synthetic quotation. Its processing state and coverage were observational. All prespecified checks matched the results. Synthetic fixture manifest SHA-256 was `256b41b5c33c8c52fcb2cf8077375963a1e5fca3183b370f132e41915ce27cdd`.

## Release implications

A ready document can have unfilled critical fields. Label support and source review still determine whether the draft can be used. Support for the tested text-PDF boundary does not extend to all 60-page documents. This is a functional boundary check, with no concurrency or performance claim. The 61-page upload returned a generic failed processing state. Exposing the known page-limit reason would give the user a more actionable result. [Pinned parser limits](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/ad1d2f54e7bf8e39475b1820673e0341345d126d/portal/backend/src/uae_ai/rag/parser.py) · [Pinned draft readiness rule](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/ad1d2f54e7bf8e39475b1820673e0341345d126d/portal/backend/src/uae_ai/api/workspace.py)

The rehearsal did not change the application candidate or the pending GitHub merge.

## Document guidance follow-up — 4 December 2026

[Draft PR #22](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/22) adds English and Arabic messages for PDFs over 60 pages and for documents that reach the OCR page budget. The isolated tests confirmed that the diagnostic is tied to the document version and stays behind the existing source-access checks. The frontend built successfully, Chromium verified the new messages, and the Linux integration suite reported 271 passed with one platform skip. [Implementation and verification (private application repository)](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/476fc42650169ce350257d4b264be6188aeac11e/portal/evals/document-guidance-v1/README.md)

## Upload selection safeguard — 4 December 2026

[Draft PR #23](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/23) clears the selected file when an unsupported, empty, or oversized file replaces it. Both the original upload and the version replacement screens display the format, size, and PDF page limits before sending a file. Local Chromium verified that invalid attempts made no upload request, including drag and drop. Valid initial and version uploads still worked. Arabic guidance and the translated empty-file error were verified. The production frontend build succeeded. [Browser rehearsal (private application repository)](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/3c7b138a86be5c25289d0c62c65cf4bf118d084c/portal/evals/upload-guard-v1/README.md)

## Replacing a scan after reaching the OCR limit — 4 December 2026

An isolated API test on [candidate `3c7b138`](https://github.com/shah-hussain-bangash/nawa-document-intelligence/commit/3c7b138a86be5c25289d0c62c65cf4bf118d084c) uploaded a seven-page synthetic scan with the standard six-page OCR budget. The original reached `needs_ocr` and quoting was blocked with HTTP 409. A six-page replacement became ready as version 2 under the same document ID. Both original-file downloads matched their uploaded bytes, and version metadata preserved each content hash. An attempt to draft against version 1 remained blocked.

A new draft pinned to version 2 kept tax blank. A blank scan-tax review returned HTTP 422. Entering the verified rate in Arabic numerals recorded `5.00%` and linked the review to the replacement hash. A different tenant received HTTP 404 for both original-file downloads. This rehearsal used inline ingestion, temporary SQLite storage, synthetic demo identities, and a network-disabled container. It did not modify the application or any running preview.

## Pending approval recovery after source replacement — 4 December 2026

A fresh, isolated API rehearsal on [candidate `3c7b138`](https://github.com/shah-hussain-bangash/nawa-document-intelligence/commit/3c7b138a86be5c25289d0c62c65cf4bf118d084c) started with a scanned quotation pinned to version 1 and a case awaiting approval. Replacing it with a seven-page scan exceeded the OCR budget. The case moved to `needs_information`. The old approval and attempts to reuse the earlier quoted version returned HTTP 409.

A five-page correction became version 3. The analyst entered the tax rate against the original, pinned the case to the new version, and reran comparison. A separate demo reviewer approved the new simulation. The final report pinned version 3 and its SHA-256. All three original downloads matched their uploaded bytes. The rehearsal ran against temporary SQLite data with synthetic identities and no network. The running portals and source branches were unchanged.

## Source version clarity in the case workspace — 4 December 2026

[Draft PR #24](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/24) labels the pinned evidence separately from the current version. A changed source now triggers English and Arabic recovery guidance, links to the current file, and keeps comparison disabled until the case is updated. Browser verification checked both source links, reviewer permissions, and the analyst flow to a new comparison and approval request after repinning. The frontend build succeeded. [Verification and reproduction (private application repository)](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/92175cc7c30bc65ed97aec5b728c3fd8f19dfcfb/portal/evals/case-source-recovery-v1/README.md)

## Reviewer recovery after a stale approval — 4 December 2026

[Draft PR #25](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/25) updates the reviewer screen when the decision endpoint rejects an obsolete approval with HTTP 409. It clears the prior reason and confirmation, removes the obsolete decision controls, and refreshes the case. If refresh fails, the reviewer gets a refresh instruction while the old controls remain unavailable. The frontend build and two-session browser checks passed, including the real 409, a simulated refresh failure, and a successful fresh approval with a new reason. [Reproduction notes (private application repository)](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/a9750fabc9f44b17f3a44223200610665012dc20/portal/evals/stale-approval-v1/README.md)

## Concurrent case editing — 4 December 2026

The analyst form now saves against the case revision it opened on. If another editor changes the case, the old form keeps its unsaved values and disables Save until the analyst chooses to discard and reload. The frontend build and a two-session Chromium rehearsal passed on the isolated NAWA Portal v0.6.6 candidate using synthetic data. The rehearsal covered a server rejection, a background poll that received a newer revision, and a failed refresh after rejection. A fresh save preserved the other editor’s changes. [Draft PR #26](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/26) · [Reproduction notes (private application repository)](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/758e3e89d0154a02a0454e2dcab2fd9b7eedddb6/portal/evals/case-edit-concurrency-v1/README.md)

## Confirmed save when the case cannot reload — 4 December 2026

After a successful case save, the portal shows that the changes are saved and offers to reload the current revision. Actions tied to the older revision are hidden while the view is behind. On an isolated NAWA Portal v0.6.6 candidate with synthetic data, the frontend build and four Chromium scenarios passed. For the new scenario, the server confirmed the save, a second session checked the stored revision and amount, and the browser simulated two failed workspace reloads. After recovery the saved amount appeared, and exactly one save request had been sent. [Draft PR #27](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/27) · [Reproduction notes (private application repository)](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/e29194b3de7a2831c5c7e125f0832d84af81d68c/portal/evals/case-edit-concurrency-v1/README.md#confirmed-save-with-an-unavailable-workspace)

## Arabic keyboard recovery — 4 December 2026

The earlier save-recovery revision displayed the Arabic notice but did not move keyboard focus to it. On the updated isolated Portal v0.6.6 candidate, the frontend build and all five Chromium scenarios passed using synthetic data. The Arabic scenario verified right-to-left document direction, Tab to reach the reload button, Enter to retry, focus retained after a failed retry, and focus moved to the case heading after successful recovery. It also verified the stored amount and one save request. [Draft PR #27](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/27) · [Reproduction and baseline (private application repository)](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/081d4e554f314a335dc31c41531dc2042ff70080/portal/evals/case-edit-concurrency-v1/README.md#arabic-keyboard-recovery)
