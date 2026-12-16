# NAWA Document Intelligence

NAWA helps UAE procurement analysts turn Arabic and English supplier quotations into comparable, source-linked drafts. Reviewers can inspect the original page, verify corrections, and record a separate decision before relying on financial fields.

**My engineering contribution** spans document intake and OCR, conservative field extraction, source-version tracking, reviewer workflows, and reproducible quality tests. The project shows how I approach bilingual document processing when accuracy and auditability matter.

[Open the synthetic demo](https://nawa-document-intelligence-demo.onrender.com/) · [Bilingual evaluation](evidence/bilingual-quotation-evaluation.md) · [Architecture and design](https://github.com/shah-hussain-bangash/ai-system-design/blob/main/projects/nawa-document-intelligence/README.md)

[Procurement engineering case study](evidence/nawa-procurement-engineering-case-study.md) · [Consolidated candidate and verification](evidence/consolidated-candidate-20261212.md) · [Pre-deployment review](evidence/release-readiness-20261214.md) · [Earlier v12 case study](evidence/scanned-quotation-review-v12.md) · [Earlier release evidence](evidence/release-candidate-20261210.md)

## See the workflow

[Watch the English walkthrough](evidence/demo/nawa-walkthrough-en.mp4) | [Watch the Arabic walkthrough](evidence/demo/nawa-walkthrough-ar.mp4)

These silent clips show the synthetic procurement workflow in both interface languages, from scanned intake and analyst review through separate approval and the pinned evidence report. Recorded locally from application revision `b929858`.

**Try the public synthetic preview.** Open the sign-in page and use the bundled [English sample](https://nawa-document-intelligence-demo.onrender.com/samples/scanned-quotation-en.pdf) or [Arabic sample](https://nawa-document-intelligence-demo.onrender.com/samples/scanned-quotation-ar.pdf). In Documents, compare the draft values with the original page. Use synthetic data only. The preview uses temporary storage.

**Follow the full review.** In the local rehearsal, an analyst corrects a quotation using the pinned original. A separate reviewer records a simulated decision. The resulting report retains the source versions and hashes. The hosted preview has its own release history. If it is slow to open, start with the [recorded walkthrough](evidence/combined-portal-rehearsal.md) and [synthetic report screenshot](images/nawa-synthetic-procurement-report.png).

**Reproduce the full portal.** The current candidate is `b929858`. Its clean local Compose walkthrough covers English and Arabic scanned intake, separate approval, and source-linked reporting. The public preview follows its own release history. [Setup and reproduction command](evidence/consolidated-candidate-20261212.md#reproduce-the-browser-journey) · [Application PR #40](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/40)

![NAWA dashboard showing document intake, procurement cases, and the review queue](images/nawa-portal-overview.webp)

Historical local v0.6.6 dashboard capture, 26 November 2026.

## Measured results

At extraction revision `ed9a08e2`, six frozen digital quotations produced **28 exact values with correct page citations**, eight expected blanks and zero incorrect outputs. On a separate eight-scan set, all four guarded values required original-page review. The earlier extractor prefilled four correct delivery durations that the candidate now withholds. [Consolidated benchmark details](evidence/consolidated-candidate-20261212.md#synthetic-quotation-evaluation)

### Historical results

On a frozen ten-file synthetic holdout, the local portal candidate improved from **33 to 43 exact field values**. Incorrect outputs fell from **one to zero**. All **43 returned candidate values** matched their annotated source page and excerpt. The candidate abstained on all 11 expected unresolved fields, and both revisions rejected the malformed PDF.

The holdout covers Arabic-only and mixed-language text and English digital PDFs. It measures a deterministic extraction correction for bidirectional formatting marks. [Exact revisions, breakdowns and timing](evidence/bilingual-quotation-evaluation.md)

The first scanned holdout exposed a wrong net amount on a faded Arabic scan. The follow-up requires manual net amount entry on OCR-derived quotations and verified the review flow in a disposable browser test. The safeguard withheld two previously correct English amounts on a fresh set of six scans. [Scanned net amount safeguard](evidence/scanned-net-amount-safeguard.md) · [Original scanned evaluation](evidence/bilingual-scanned-quotation-evaluation.md)

The accessibility follow-up `1aedf08` passed **295 Windows portal integration tests**. Targeted checks verified English and Arabic keyboard focus after removing a quotation in both case forms. The hosted preview, synthetic OCR benchmarks and local portal tests have separate revision scopes. [Exact checks and results](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/44)

## Architecture

The browser calls a FastAPI service for intake, comparison, independent review, and reporting. The local Compose reference uses PostgreSQL and a worker for ingestion. Extraction preserves source page, original file hash, and version. Reviewed values and approvals are tied to the source and case revisions. The hosted synthetic preview has a smaller footprint with temporary SQLite storage. The Python demo and Windows desktop application have separate architectures.

The extraction path tested here makes no model calls. Other experiments, including the [local GPU evidence rehearsal](ENGINEERING_EVIDENCE.md), have their own configuration and results. [Architecture and trade-offs](https://github.com/shah-hussain-bangash/ai-system-design/blob/main/projects/nawa-document-intelligence/README.md) · [Local operation and recovery evidence](https://github.com/shah-hussain-bangash/ai-cloud-mlops/blob/main/projects/nawa-document-intelligence/README.md)

## Limits and next acceptance step

OCR coverage depends on scan quality and layout. Uncertain fields need a human decision, and source-linked drafts still require review. The latest evaluation uses synthetic labels authored for the project. Independent scoring, an approved real quotation corpus, and pilot observations are pending. [Manual versus assisted pilot plan](evidence/quotation-review-pilot.md) · [Proposed real-quotation protocol](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/pull/2)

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
