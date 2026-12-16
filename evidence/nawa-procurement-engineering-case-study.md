# NAWA Document Intelligence — engineering case study

Procurement analysts need to compare supplier quotations across English and Arabic and show a reviewer where each approved value came from. Faded scans, mixed-language layouts and ambiguous numerals make this difficult, especially for amounts and tax. NAWA gives analysts and reviewers a shared workflow from upload and OCR through original-page verification, correction, financial comparison, approval and export.

## What I built

I worked on document intake and OCR, conservative field extraction, original-page evidence, and the review workflow. The analyst can correct a draft against the source page. A separate reviewer records the approval. The exported report binds the decision to the reviewed case revision and the source versions and SHA-256 hashes. I also built regression and recovery checks so changes to extraction and approval can be evaluated against reproducible fixtures.

The portal runs React behind Nginx, a FastAPI service, PostgreSQL and a separate OCR worker using Tesseract and Poppler. PostgreSQL-backed job leases let the worker recover independently of the web request without adding a separate broker to the local stack. A replacement worker waits for the existing lease to expire. The tested setup shares an original-file volume, and multi-host scaling remains unverified.

On OCR-derived quotations, the net amount, VAT, validity date and delivery duration require manual entry after original-page review. This guard reduces exposure to unsupported prefills, at the cost of extra manual entry when OCR has the right answer. The benchmarked extraction path uses deterministic rules.

## What the evidence shows

| Check | Observation |
| --- | --- |
| Frozen digital set at `ed9a08e2` | Six English, Arabic and mixed-language quotations yielded 28 exact prefills with correct page citations, eight expected blanks and zero incorrect prefills. |
| Frozen scanned set at `ed9a08e2` | All eight scans completed OCR. The candidate withheld the four guarded fields. The earlier extractor correctly prefilled four delivery durations, and neither revision returned an incorrect duration on this set. |
| Disposable recovery at `2de4be7` | Restore through verification took 57.501 seconds and preserved two approved reports and four pinned originals. A same-schema fallback blocked scanned drafting while the older version was active. |
| Local portal candidate at `b929858` | The Windows suite recorded 316 passes. The Linux suite recorded 315 passes and one Windows-only skip. Local browser recordings show the English and Arabic journeys through separate approval and the pinned report. Hosted CI stopped before running any steps. |

Exact revisions, commands, fixture details, the local identity rehearsal and recovery scope are in the [consolidated verification record](consolidated-candidate-20261212.md).

[Watch the English workflow](demo/nawa-walkthrough-en.mp4) · [Watch the Arabic workflow](demo/nawa-walkthrough-ar.mp4)

The report screenshots show the source-linked financial comparison, original-file versions and hashes, and the simulated approval history. Both were captured from the 14 December 2026 local walkthrough at `b929858`. [English report](demo/nawa-candidate-report-en.png) · [Arabic report](demo/nawa-candidate-report-ar.png)

The case study covers the locally tested full portal. The hosted synthetic preview, Python demo and Windows desktop application have separate scopes. All reported results use synthetic quotations. Acceptance on 30–50 authorized de-identified quotations with independently checked answers remains pending. The timed study also remains pending and requires four consenting bilingual reviewers and a separate answer-key checker. Reviewer effort and time savings will be reported only after observation. [Pilot protocol](quotation-review-pilot.md)
