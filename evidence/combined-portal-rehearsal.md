# NAWA combined portal rehearsal

## Local release candidate, 21 December 2026

NAWA helps a procurement analyst compare supplier quotations after checking the original Arabic or English page. An analyst can correct or leave fields unresolved. A separately assigned reviewer decides whether the comparison is ready for simulated approval. I built the review safeguards, source-version links, assignment and session checks, and disposable verification flows.

The local reference uses a React interface and Nginx proxy, a FastAPI API, a separate ingestion worker, PostgreSQL, and an original-file volume. The report keeps the source versions used for the approval even when a newer quotation arrives. The packaged portal source was `ed97ec91c1a4149f67137cad6dc1e8f6ae8b7d10` with schema `c12500000004`. The hosted preview, Python demo, and Windows desktop application have separate release histories.

| Verification | Observed result |
| --- | --- |
| Automated portal tests | **402 passed** on WSL Linux with one Windows-only skip. **35 Windows tests** passed in the focused assignment, retry and restore suites. |
| Browser workflow | English and Arabic demo flows and an Arabic Keycloak flow passed on the packaged portal. The assigned reviewer could open the report and lost access after revocation. The tagged export retained original source links and version pins. |
| Local recovery | Same-host restore took **110.438 s** including bundle checks and image loading. Four pinned original-file hashes and the approved report history matched. Cross-tenant, unassigned and signed-out access remained denied. |
| Restore after a later revocation | The quarantined older snapshot contained a stale reviewer assignment. Clearing the restored sessions left the assignment flagged, and the workspace stayed closed. |
| Accessibility | On the earlier packaged revision `8c135af`, both printable report languages passed 200% zoom and keyboard table scrolling. NVDA spoken cell navigation remained unverified after foreground focus changed. |

### Extraction quality and trade-off

The frozen offline benchmark at the earlier application revision `8c135afe7074c014c832a96e885fe99ff5ee8958` used 12 synthetic documents. It produced **45/49 exact supported fields**, **zero incorrect outputs**, and **45/45 correct returned citations**. Three OCR amounts were withheld for manual review and one faded Arabic VAT value was missed. The strict historical coverage comparison failed because it expected those three amounts as prefills. The candidate also requires source confirmation for scanned VAT, validity dates and delivery duration in the portal. The benchmark measured field output and evidence, and the browser checks measured the review workflow.

### Reproduce and interpret

With access to the application source, use a clean checkout at the recorded revision. From `portal/`, install the locked dependencies and start a separate loopback-only Compose project with demo identities, a fresh PostgreSQL database and a worker. Use the bundled synthetic English and Arabic scans. The browser and source-version checks rely on a separately assigned reviewer.

```sh
python -m pytest -q -rs
python scripts/rehearse_scanned_browser.py --url http://localhost:18763 --locale both --nominate-admin
```

The hosted preview may be used for an introductory walkthrough with synthetic documents. Treat it as a separate build. The earlier entries below retain their original observations and version references.

The independent real-quotation evaluation requires authorized de-identified PDFs and page-linked answers checked by a separate reviewer. The timed pilot passed scripted setup checks for four synthetic PDFs and has no recorded participant observations. Hosted CI could not start, a second-host restore is pending, and deployment is deferred. Local timings are observed test durations.

## Historical integration rehearsals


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
