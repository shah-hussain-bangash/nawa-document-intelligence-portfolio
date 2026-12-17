# Scanned quotation net amount safeguard

**7 December 2026.** NAWA now leaves the net amount blank for quotations with OCR pages. It shows the OCR passage beside the original page and requires the reviewer to enter the amount before applying the draft. The change addresses a previous synthetic case in which OCR read AED 3,825.00 as AED 6.00. Replaying that case left the amount blank. [Original evaluation](bilingual-scanned-quotation-evaluation.md)

| Six fresh scans, 36 field slots | Baseline v7 | Candidate v8 |
| --- | ---: | ---: |
| Exact | 20 | 18 |
| Incorrect | 0 | 0 |
| Abstained | 16 | 18 |
| Correct source evidence | 20 | 18 |
| Complete automatic drafts | 2 | 0 |

The six synthetic PDFs cover English, Arabic and mixed-language quotations at two scan qualities. The candidate withheld all six net amounts. Two previously correct English amounts now need manual entry. The 30 other field observations and citation verdicts were unchanged. Both versions returned zero incorrect financial fields on this fresh set. The strict coverage comparison flagged the two intentional abstentions. The digital-document test retained 43 exact matches, zero incorrect and 11 abstentions.

The local browser demonstration used separate demo analyst and reviewer sessions. It verified English and Arabic manual entry, comparison, reviewer approval and original-file hashes in the printed report. The detector still depends on OCR provenance, and reviewers must read the original page. These tests used synthetic documents and did not measure reviewer time or establish independent acceptance. [Application revision for authorized source reviewers](https://github.com/shah-hussain-bangash/nawa-document-intelligence/commit/286f5d1f5485a565a9238862f71ae8baf6135f12)

## Linux reproduction — 17 December 2026

Verified the SHA-256 of all six published v3 holdout PDFs before running the pinned v7 and v8 extraction sources with Tesseract 5.5.0, English and Arabic language data, and pypdf 6.10.0. Both versions reproduced the published totals. V8 marked all six net amounts for manual review. Both versions returned zero incorrect financial fields on this fixture set.

The strict comparison gate reported a reduction from 20 to 18 exact field and citation results, all from the two previously exact English net amounts withheld by v8. The remaining field outcomes reproduced. This run verifies automated extraction behavior on the frozen synthetic images. The usability and time cost of manual verification require separate reviewer observations.

[Reproduction evidence and fixture hashes](scanned-safeguard-reproduction-2026-12-17.json)
