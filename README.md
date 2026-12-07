# NAWA Document Intelligence

NAWA helps procurement teams review Arabic and English supplier quotations. The portal connects document extraction and comparison to source pages and supports a separate reviewer decision.

## Live portal demo

[Open the NAWA sign-in page](https://nawa-document-intelligence-demo.onrender.com/)

- **Demo username** `nawa-demo`
- **Demo password** `NawaDemo2026!`

Use the bundled [English quotation](https://nawa-document-intelligence-demo.onrender.com/samples/scanned-quotation-en.pdf) and [Arabic quotation](https://nawa-document-intelligence-demo.onrender.com/samples/scanned-quotation-ar.pdf). The first visit can take a minute while the free instance wakes up. This is a shared workspace with synthetic data and temporary storage. Keep personal or confidential information out of the demo.

## What to try

1. Sign in as an analyst and open a sample quotation in the evidence library.
2. Compare the extracted fields with the original pages. Flag unclear or missing values for review.
3. Create a comparison and use a separate demo reviewer role to inspect the evidence and record a simulated decision.

Extraction depends on scan quality and layout. The preview can leave fields unresolved, particularly in Arabic scans. Check the source pages before relying on extracted values.

## Dashboard preview

![NAWA dashboard showing the evidence library, procurement cases, and review queue](images/nawa-portal-overview.webp)

Captured on 26 November 2026 from the local NAWA v0.6.6 portal with synthetic data.

## How it works

The browser portal calls a FastAPI backend that handles documents, comparisons, and review. The public preview runs OCR in a single Render web service and stores demo records in temporary SQLite storage. The separately tested local deployment uses a database, a worker, and an identity provider. The portal, Python demonstration, and Windows desktop application are separate project components.

## RTX 3080 evidence rehearsal

The development API retained all six source-backed fields on each of two synthetic text quotations, one English and one Arabic, through a local GPU gateway. The model could select only evidence IDs associated with the same field. Unsupported proposals were withheld and still required human review. The rehearsal recorded inference request IDs and the serving revision. This local result is separate from the hosted demo and workplace measurements.

## Project evidence

- [Synthetic cheque intake and review](evidence/cheque-review.md) · 5 December 2026

- [Public Arabic receipt OCR baseline](evidence/arareceipt-region-benchmark.md) compares two OCR language configurations on annotated amount regions from 16 real receipt images.
- [Full-page Arabic receipt OCR holdout](evidence/arareceipt-page-benchmark.md) compares whole-page and cropped OCR on 24 additional public receipts and records the accuracy and review implications.
- [Full-page OCR layout comparison](evidence/arareceipt-layout-benchmark.md) compares three page segmentation modes on 14 separate public receipt scans.

- [Quotation quality, regression tests, and workload results](evidence/quotation-quality-milestone.md) · 4 December 2026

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

The full application source is in a private repository.
