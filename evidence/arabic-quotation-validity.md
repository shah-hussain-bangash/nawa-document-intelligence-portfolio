# NAWA Arabic quotation validity-date verification

**Run date** 4 December 2026, Asia/Dubai. This follow-up tested the two bundled scans in the local Docker build and on the public Render preview at `670752f40decca3677d58dedc313543d665f36fa`, using extractor version `labelled-quotation-v2`. It uses the same two fixtures as the [historical scanned workflow](https://github.com/shah-hussain-bangash/ai-testing-prompts/blob/main/projects/nawa-document-intelligence/public-preview-acceptance.md#public-scanned-quotation-review).

| Fixture | Historical exact fields | Current exact fields | Current outcome |
| --- | ---: | ---: | --- |
| [English scan](https://nawa-document-intelligence-demo.onrender.com/samples/scanned-quotation-en.pdf) | 6 of 6 | 6 of 6 | Validity date and tax matched the original. |
| [Arabic scan](https://nawa-document-intelligence-demo.onrender.com/samples/scanned-quotation-ar.pdf) | 4 of 6 | 5 of 6 | Validity date `2027-12-31` linked to the page 1 OCR excerpt `صالج حتى: 31-12-2027`. The tax value remained blank because OCR returned `905`. |

The extractor recognizes the observed Arabic label variant only on pages marked as OCR. It accepts this day-first format when the day exceeds 12 and the date is valid. The tests cover ambiguous dates, invalid calendar dates, and unsupported formats. Human review remains required for both drafts.

**Verification.** All 20 local extraction integration tests passed. Local and public HTTP checks ran both samples through upload, OCR, and extraction with original hashes and page excerpts. A separate local browser rehearsal verified the prefilled Arabic validity date, human tax correction, comparison, approval by a separate demo reviewer, and printable reporting that retained both original hashes after a replacement.

**Reproduce.** Sign in as the demo analyst, upload each bundled PDF as a synthetic quotation, and wait for OCR. In an unsaved procurement form, choose each source and select **Extract from source**. Check the displayed validity date and page evidence against the original. The Arabic tax value requires manual source verification.

These scores apply to the two bundled samples. Faded scans, unsupported tables, and broader layouts require separate evaluation.
