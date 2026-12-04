# NAWA combined portal rehearsal

**Run date** 4 December 2026, Asia/Dubai. A disposable local Compose stack used portal source base `83de9c4eeef19d70a9063777f48a6d10aa7de896` plus the exact files from three draft pull requests. Their diffs cover 11 distinct files. All 11 local files matched their pinned GitHub revisions before the build.

| Draft | Verified revision | Scope |
| --- | --- | --- |
| [#16](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/16) | `f4a2ed1896d3d36821ac95ccf6b536d4fda038b6` | Alert delivery and retry |
| [#17](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/17) | `3d8de7407433c5ea52410169019589b1f328a2d0` | Bilingual quotation OCR |
| [#18](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/18) | `4f40b8ba1216dbc7ff10245abef67d7041109148` | Bilingual search and keyboard navigation |

The stack ran a web proxy, API, worker, and fresh PostgreSQL database with synthetic fixtures. The test used Chrome on Windows and a loopback alert receiver.

| Check | Observed result |
| --- | --- |
| Bilingual dashboard and header search | The existing demo sign-in worked. English and Arabic page names matched in both interface languages. At 320 CSS pixels the register fit, its five links had distinct accessible names, and keyboard navigation opened Procurement. |
| Scanned quotation workflow | Both bundled PDFs reached OCR-ready. The draft showed page evidence and the expected Arabic tax and validity date. The analyst reviewed the sources, ran the comparison, and a separate reviewer approved the simulation. The printable report retained both original hashes after a source replacement. |
| Worker recovery while alerts were unavailable | The test stopped the real worker. Web readiness stayed healthy. The local receiver returned HTTP 503 before and after the worker restarted. It then accepted the original outage event followed by its recovery event, with a stable outage ID and no additional steady-state request. |
| Evidence after worker recovery | A fresh reviewer session reopened the approved JSON report and downloaded both version 1 originals. Each download matched its saved SHA-256. |

**Reproduce.** Start from the pinned portal base, apply the three draft diffs in a disposable worktree, and build a fresh Compose project. Use the existing scan browser rehearsal and alert runbook. Keep the webhook on loopback and use the bundled synthetic documents.

This is a local combined rehearsal. The pull requests remain open for review. An approved external alert destination and staging responders still need verification. The application PRs require repository access.

## Follow-up integration rehearsal — 4 December 2026

GitHub lists [#14](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/14) and [#15](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/15) as merged into the portal source branch. The pending review order is [#17](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/17), [#21](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/21), [#22](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/22), [#23](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/23), [#24](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/24), [#25](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/25), [#26](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/26), then [#27](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/27). PR #17 is open for review. PRs #21–#27 remain drafts. PR #20 targets the default branch separately and was outside this portal rehearsal. The application links require repository access.

The follow-up used the stack through `081d4e554f314a335dc31c41531dc2042ff70080`, then added [#18](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/18) at `4f40b8ba1216dbc7ff10245abef67d7041109148`, [#19](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/19) at `d9ea8c5813a9b7c9e4d099a0869a31d628fd8c70`, and [#16](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/16) at `f4a2ed1896d3d36821ac95ccf6b536d4fda038b6`. The local Git tree `780ddd46cc005a72172d8cc4918be9ca37c2e12f` combined without textual conflicts. The diff check reported one pre-existing trailing blank line in the quotation-quality report. No GitHub branch was merged or retargeted during this rehearsal.

| Verification | Observed result |
| --- | --- |
| Disposable Compose build | The web, API, worker and database started. The TypeScript and Vite build succeeded. |
| Browser case recovery | All five Chromium scenarios passed, including stale concurrent edits, a background refresh, failed reloads, and Arabic keyboard recovery. |
| Scanned quotations | Each of the two labeled synthetic scans matched all six fields with OCR evidence, followed by independent simulated approval. The blank-page and malformed-input cases returned the expected 409 and 422 responses. |
| Local API and worker restart | The same readiness probe as the hosted job saw two HTTP 502 responses, then readiness after 2.05 seconds of polling. The saved report and original files verified afterward. |
| Hosted PR #27 restart check | The first attempt exhausted its readiness retries with HTTP 502 after service restart. The failed job was rerun on the same revision and passed, including the restart and saved-evidence checks. The cause of the first failure remains unconfirmed. [GitHub Actions run](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/47342378476) |

To reproduce locally, combine the pinned changes in the order above, build a disposable Compose project, and run `portal/evals/case-edit-concurrency-v1/verify_case_edit_concurrency.py` with the source-recovery helper. Then run the existing quotation and scanned-quotation rehearsal scripts, restart the API and worker, probe `/health/ready` through the web service, and run quotation receipt verification. This run used synthetic demo identities and temporary PostgreSQL. It did not exercise the GPU gateway or send an external alert.
