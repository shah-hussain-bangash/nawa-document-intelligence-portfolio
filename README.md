# NAWA Document Intelligence

NAWA helps UAE procurement analysts turn Arabic and English supplier quotations into comparable, source-linked drafts. Reviewers can inspect the original page, verify corrections, and record a separate decision before relying on financial fields.

**My engineering contribution** spans document intake and OCR, conservative field extraction, source-version tracking, reviewer workflows, and reproducible quality tests. The project shows how I approach bilingual document processing when accuracy and auditability matter.

[Open the synthetic demo](https://nawa-document-intelligence-demo.onrender.com/) · [Bilingual evaluation](evidence/bilingual-quotation-evaluation.md) · [Architecture and design](https://github.com/shah-hussain-bangash/ai-system-design/blob/main/projects/nawa-document-intelligence/README.md)

## See the workflow

1. Open the demo sign-in page. In Documents, use the bundled [English sample](https://nawa-document-intelligence-demo.onrender.com/samples/scanned-quotation-en.pdf) or [Arabic sample](https://nawa-document-intelligence-demo.onrender.com/samples/scanned-quotation-ar.pdf). Review the draft amount, currency and tax against the original page.
2. Leave unsupported values unresolved and correct fields only when the source supports the change. Compare the quotations and inspect the pinned source versions.
3. Use a separate reviewer role in an authorized local rehearsal to record a simulated decision. Inspect the resulting evidence report for versions, hashes, and review history.

The shared demo uses synthetic data and temporary storage. The [21 December local portal candidate](evidence/combined-portal-rehearsal.md#local-release-candidate-21-december-2026) is under review and has its own verification record. If you cannot open a session in the hosted preview, use the [recorded walkthrough and reproduction](evidence/combined-portal-rehearsal.md) and the [synthetic report screenshot](images/nawa-synthetic-procurement-report.png). Use synthetic sample files in the public preview.

![NAWA dashboard showing document intake, procurement cases, and the review queue](images/nawa-portal-overview.webp)

Historical local v0.6.6 dashboard capture, 26 November 2026.

## Measured results

The 21 December candidate recorded **402 passing Linux tests** with one Windows-only skip. On disposable PostgreSQL, the English and Arabic browser journeys verified scanned intake, source review, reviewer assignment and revocation, independent approval, and tagged report export. A same-host restore preserved four pinned source originals and retained access restrictions. [Candidate scope and reproducible checks](evidence/combined-portal-rehearsal.md#local-release-candidate-21-december-2026)

On an earlier frozen ten-file synthetic holdout, the local portal candidate improved from **33 to 43 exact field values**. Incorrect outputs fell from **one to zero**. All **43 returned candidate values** matched their annotated source page and excerpt. The candidate abstained on all 11 expected unresolved fields, and both revisions rejected the malformed PDF.

The holdout covers Arabic-only and mixed-language text and English digital PDFs. It measures a deterministic extraction correction for bidirectional formatting marks. [Exact revisions, breakdowns and timing](evidence/bilingual-quotation-evaluation.md)

The first scanned holdout exposed a wrong net amount on a faded Arabic scan. The follow-up requires manual net amount entry on OCR-derived quotations and verified the review flow in a disposable browser test. The safeguard withheld two previously correct English amounts on a fresh set of six scans. [Scanned net amount safeguard](evidence/scanned-net-amount-safeguard.md) · [Original scanned evaluation](evidence/bilingual-scanned-quotation-evaluation.md)

## Architecture

The browser calls a FastAPI service for intake, comparison, independent review, and reporting. The local Compose reference uses PostgreSQL and a worker for ingestion. Extraction preserves source page, original file hash, and version. Reviewed values and approvals are tied to the source and case revisions. The hosted synthetic preview has a smaller footprint with temporary SQLite storage. The Python demo and Windows desktop application have separate architectures.

The extraction path tested here makes no model calls. Other experiments, including the [local GPU evidence rehearsal](ENGINEERING_EVIDENCE.md), have their own configuration and results. [Architecture and trade-offs](https://github.com/shah-hussain-bangash/ai-system-design/blob/main/projects/nawa-document-intelligence/README.md) · [Local operation and recovery evidence](https://github.com/shah-hussain-bangash/ai-cloud-mlops/blob/main/projects/nawa-document-intelligence/README.md)

[Independent reproduction and performance measurement plan](evidence/quotation-review-pilot.md#independent-reproduction-and-performance-check)

## Limits and next acceptance step

OCR coverage depends on scan quality and layout. Uncertain fields need a human decision, and source-linked drafts still require review. The recorded evaluations use synthetic labels authored for the project. Independent scoring, an approved real quotation corpus, and pilot observations are pending. [Manual versus assisted pilot plan](evidence/quotation-review-pilot.md)

## Project evidence

- [Synthetic cheque intake and review](evidence/cheque-review.md)
- [Public Arabic receipt OCR baseline](evidence/arareceipt-region-benchmark.md)
- [Quotation quality, regression tests, and workload results](evidence/quotation-quality-milestone.md)
- [Combined portal integration rehearsal](evidence/combined-portal-rehearsal.md)
- [Public preview acceptance and reproduction steps](https://github.com/shah-hussain-bangash/ai-testing-prompts/blob/main/projects/nawa-document-intelligence/public-preview-acceptance.md)
- [Dashboard narrow-screen and keyboard checks](evidence/mobile-keyboard-dashboard.md)
- [Document processing failure and retry](evidence/document-processing-retry.md)
- [Bilingual quotation OCR benchmark](evidence/quotation-ocr-benchmark.md)
- [Arabic quotation validity-date verification](evidence/arabic-quotation-validity.md)
- [Saved quotation correction and source version](evidence/quotation-correction-history.md)
- [38-item dashboard capability review](https://github.com/shah-hussain-bangash/ai-testing-prompts/blob/main/projects/nawa-document-intelligence/dashboard-capability-review.md)
- [Testing inventory and recorded results](https://github.com/shah-hussain-bangash/ai-testing-prompts/blob/main/projects/nawa-document-intelligence/README.md)
- [Security and governance review](https://github.com/shah-hussain-bangash/ai-security-governance/blob/main/projects/nawa-document-intelligence/README.md)
- [Deployment and operations](https://github.com/shah-hussain-bangash/ai-cloud-mlops/blob/main/projects/nawa-document-intelligence/README.md)
- [Architecture and design decisions](https://github.com/shah-hussain-bangash/ai-system-design/blob/main/projects/nawa-document-intelligence/README.md)

The [application source](https://github.com/shah-hussain-bangash/nawa-document-intelligence) requires repository access.
