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
