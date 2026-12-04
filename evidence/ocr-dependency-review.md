# NAWA OCR dependency review

Reviewed 4 December 2026 in Dubai. [PR #17](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/17) compares `3d8de7407433c5ea52410169019589b1f328a2d0` with portal revision `83de9c4eeef19d70a9063777f48a6d10aa7de896`. [PR #21](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/21) is stacked on the exact PR #17 head and had no commits behind that base at review time. Both were open, draft and reported mergeable. [PR #14](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/14) and [PR #15](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/15) were already integrated into the portal branch. These integration facts apply to the portal branch, which is separate from the repository default branch.

## Source review

PR #17 adds narrowly bounded day-first date recognition, accepts a prefix percent marker only on recognized Arabic OCR tax labels, and reduces the OCR raster bound from 2400 to 1754 pixels. The date parser still rejects ambiguous day-first dates and invalid calendar dates. The OCR excerpts and human review requirements were retained. No migration is included in this five-file change. [Pinned extraction code](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/3d8de7407433c5ea52410169019589b1f328a2d0/portal/backend/src/uae_ai/domain/extraction.py) · [Pinned OCR renderer](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/3d8de7407433c5ea52410169019589b1f328a2d0/portal/backend/src/uae_ai/rag/ocr.py)

The current draft PR #17 still prefills numeric tax from OCR. Earlier comparisons exposed a financial risk when OCR omitted a competing tax line. The later [scanned-tax review safeguard](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/ad1d2f54e7bf8e39475b1820673e0341345d126d/portal/evals/manual-tax-review-v1/README.md) in PR #21 requires the reviewer to type the rate from the source. Review PR #17 first and include the downstream safeguard in any user-facing integration. Rerun checks on the exact candidate after any authorized branch integration.

## Paired raster comparison

A new isolated comparison held the PR #17 extractor v3, Tesseract language order and bundled weights constant. It ran both raster bounds on 14 renditions of seven previously authored development quotations. Each pair used the same synthetic PDF bytes, and profile order alternated. Test containers used one CPU, 512 MiB RAM, one OCR thread and disabled networking. This was a development set and does not establish production accuracy. [Pinned fixture manifest](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/ad1d2f54e7bf8e39475b1820673e0341345d126d/portal/evals/arabic-model-v1/models-v1.json)

| Raster bounds | Correct tax | Wrong tax | Missed supported tax | Expected blanks | Correct net amount | Median rendering and OCR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2400 pixels | 3 | 2 | 7 | 2 | 6 | 405 ms |
| 1754 pixels | 2 | 2 | 8 | 2 | 6 | 279 ms |

The larger raster recovered one 13% rate on a clear Arabic quotation with Western numerals. The smaller raster reduced median processing time by 126 ms on this set. Both settings returned the same incorrect rate on the two renditions of a single conflicting quotation. This comparison isolates raster scale with the same extractor, so it does not measure the full base-to-PR improvement. Timing includes rendering, OCR and TSV parsing. It excludes upload and queue time.

## GitHub evidence and integration

The [PR #17 portal reference check](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/47289252411), [Docker smoke check](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/47289252371), and [synthetic demo checks](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/47289252375) all completed successfully for the reviewed head. The [PR #21 portal reference check](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/47315123562) applies to the downstream revision. The local comparison above is separate from those GitHub runs. No branches were merged or retargeted, and no deployment was made. The independent reviewer pilot remains pending.

## Local integration rehearsal — 4 December 2026

A disposable checkout fetched the portal base, both PR heads, and GitHub’s generated merge refs. The pinned portal base was `83de9c4eeef19d70a9063777f48a6d10aa7de896`. Giving PR #17 and then PR #21 a merge commit produced tree `af7ea7275cc7f93581562dfccb6ac26166de5269`, identical to the already tested PR #21 tree and GitHub’s generated PR #21 merge tree. Git reported no content differences or migration edits. This was a Git integration rehearsal and reused the existing runtime verification for the identical tested tree.

Squashing PR #17 first preserved its files but did not preserve its commit as an ancestor. Merging PR #21 directly after that squash conflicted in four portal files: the quotation extractor, OCR renderer, scanned browser rehearsal, and extraction tests. Rebasing only the PR #21 range onto the simulated squash produced the same tested tree. A direct squash-and-merge path needs that extra work.

For the actual integration, preserve PR #17’s ancestry with a merge commit and verify the PR #21 comparison again before promotion. If repository policy requires squash, prepare a rebased candidate, review its diff, and rerun required checks. Neither GitHub branch was changed during this rehearsal.

## Four-PR integration rehearsal — 4 December 2026

The updated sequence is [#17](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/17) → [#21](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/21) → [#22](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/22) → [#23](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/23). In a disposable checkout, each merge commit preserved the previous PR’s ancestry and matched GitHub’s generated merge tree for that stage. The final tree `397d2631e9d14362154c4624082783ae9f04962e` was identical to the PR #23 head. The cumulative diff contained 81 paths under `portal/` and no database migrations.

The exact combined tree built and ran in a temporary local Compose project with a synthetic database. Chromium verified that rejected files clear both upload forms, valid uploads and replacements still work, English and Arabic document-limit guidance appears, and a conflicting scanned quotation keeps tax blank and blocks Apply. The OCR-limit UI check used a one-page test budget. The previous local portals and GitHub branches were kept in place.

At review time, all three GitHub checks for PR #17, PR #21, and PR #22 were successful. For PR #23, [synthetic demo tests](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/47333110343) and [Docker smoke](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/47333110369) passed. [Portal reference checks](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/47333110349) were still exercising the container stack. These remote checks are separate from the completed local browser verification.

**CI completion, 4 December 2026.** The previously pending [Portal reference checks](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/47333110349) completed successfully for PR #23 at `3c7b138a86be5c25289d0c62c65cf4bf118d084c`. The run passed the Python suite, disposable-database migration check, frontend build and container workflow. All three remote checks for that revision are now successful.
