# Fresh scanned quotation evaluation

A later candidate now requires manual net amount entry and abstained on the failing amount when this case was replayed. [Follow-up safeguard and fresh results](scanned-net-amount-safeguard.md)

**7 December 2026 · Scanned financial accuracy check failed.** On a faded synthetic Arabic scan, OCR read a net amount of AED 3,825.00 as AED 6.00 and both extractor versions returned the wrong value. All six drafts required human review. The candidate recovered three more mixed-language fields with matching source evidence.

| Inputs | PDFs | Exact fields | Incorrect | Abstained | Correct evidence | Complete PDFs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All | 6 | 19 → 22 | 1 → 1 | 16 → 13 | 18 → 21 | 2 → 2 |
| Arabic | 2 | 3 → 3 | 1 → 1 | 8 → 8 | 2 → 2 | 0 → 0 |
| English | 2 | 12 → 12 | 0 → 0 | 0 → 0 | 12 → 12 | 2 → 2 |
| Mixed Arabic and English | 2 | 4 → 7 | 0 → 0 | 8 → 5 | 4 → 7 | 0 → 0 |
| Clear labelled | 3 | 10 → 10 | 0 → 0 | 8 → 8 | 10 → 10 | 1 → 1 |
| Faded boxed | 3 | 9 → 12 | 1 → 1 | 8 → 5 | 8 → 11 | 1 → 1 |

The arrows show baseline to candidate. The language and layout rows cover the same six PDFs and 36 field slots. Both versions withheld one intentionally conflicting tax value. Correct evidence required the right value, source page, annotated line, document version and hash. The faded Arabic scan also lost citation credit for AED because its OCR line differed from the original line.

## Method and scope

Six project-authored image-only PDFs and their answer key were frozen before scoring at `b41af58a682f55162398e6f5f4a61457bcb519c7`. The portal extractor baseline was v6 at `03c35e6e614b308f4646b1e95ea2873c27e04fa2` and the candidate was v7 at `dcc7e9df8817d7943aa0eaf319e433a4acbd2af0`. Both used Tesseract 5.5.0 with English and Arabic language data in an offline one-CPU, 512 MiB container. The median single-run time per document was 368 ms and 351 ms, including file write, OCR and extraction. There were no metered inference calls. Hardware costs were unmeasured.

The comparison check found no regression. A separate predeclared rule requiring zero incorrect financial fields failed for both revisions. This targeted synthetic run measured parser and extractor behavior. Independent reviewer effort, real quotations, handwriting and the browser workflow remain outside its scope. The next check is to reproduce plausible OCR amount substitutions on development scans and validate mitigation on another fresh set. [Full reproduction notes for authorized source reviewers](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/7e9ed6d9057e90d32fb2a9b22fd5840c38429388/portal/evals/QUOTATION-SCAN-V2-RESULTS.md)
