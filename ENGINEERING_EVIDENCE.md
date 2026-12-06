# NAWA engineering evidence

[![Public NAWA evidence check](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/actions/workflows/evidence-check.yml/badge.svg?branch=main)](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/actions/workflows/evidence-check.yml)

This public companion provides a walkthrough and the archived synthetic OCR evidence. Its CI job checks that the published results match the archived fixture records. The OCR regression itself ran in the separate source application, which also includes its test suite, Dockerfile, local environment example, security policy and architecture decisions.

| Scope | Result |
| --- | --- |
| English fixtures | 12/12 exact fields and 12/12 OCR page references |
| Mixed Arabic and English fixtures | 12/12 exact fields and 12/12 OCR page references after the directional-mark fix |
| Arabic-only fixtures | Both fixtures required manual review |
| VAT outcomes | The valid and incorrect VAT cases were classified correctly for English and mixed fixtures |

The six files were generated for this test. [Public JSON evidence](evidence/mixed-script-ocr-2026-12-04.json)

On a separate 24-receipt public holdout, whole-page bilingual OCR recognized 42/116 annotated amounts exactly. The same OCR recognized 86/116 with supplied crops. [Full-page receipt evaluation and reproduction](evidence/arareceipt-page-benchmark.md)

## Architecture trade-offs

- **Keep source evidence.** Normalize directional marks for field parsing and preserve the original OCR line for reviewers. This helps recover mixed-script fields while maintaining a traceable decision.
- **Require the fields needed for financial checks.** Route a quotation to review when required amounts are missing. This protects downstream calculations and raises the manual review rate when OCR quality is weak.
- **Score by language and layout.** Keep Arabic-only evidence separate from mixed-script evidence. The corrected mixed-script result leaves the Arabic-only acceptance gap visible.

The [private source repository](https://github.com/shah-hussain-bangash/nawa-document-intelligence) requires access. The public companion and the source repository have separate contents and CI checks.
