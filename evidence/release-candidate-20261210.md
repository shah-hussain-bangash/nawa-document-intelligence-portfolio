# NAWA full portal release candidate

Reviewed 10 December 2026. Procurement analysts need to compare bilingual supplier quotations while retaining the exact source used for each amount and approval. I built the intake, OCR review and evidence workflow so financial values can be corrected against the original page and a separate reviewer can make a simulated decision.

## Applications and revisions

| Component | Reviewed evidence |
| --- | --- |
| Python demo and Windows desktop | Separate applications already on application main at `66b0024749a7eee081d7630b191a9e72859b55a0`. Their source trees are unchanged by this candidate. |
| Full portal | React, FastAPI and extractor v8 at `fbb3ee8f4a6c262c36d76796b3d1b2808921ec99`, open for review in [draft PR #40](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/40). |
| Hosted synthetic preview | Last verified live at `766c67f40e8bb0a978a91b859dcebd2459176add`, with a separate staged change in [draft PR #41](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/41). |
| NEXUS integration experiment | [Draft PR #42](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/42) adds a local/test API login mode. It remains separate from the full portal and its browser sign-in. |

## Architecture and safety decision

The full Compose stack uses Nginx, the FastAPI service, PostgreSQL and a separate OCR worker. The portal binds reviews and reports to document versions and SHA-256 values. The worker uses leases for interrupted jobs. A maintenance overlay keeps the worker stopped and blocks HTTP drafting and other writes through the proxy during a fallback. The local Windows reproduction used a production web build, native worker and disposable SQLite. The hosted preview is a separate synthetic single-service deployment.

One faded synthetic Arabic quotation produced AED 6.00 where its original showed AED 3,825.00. A confidence threshold or unreviewed OCR prefill still allows a plausible wrong number to affect comparison. The chosen rule leaves OCR-derived net amounts blank, keeps the original page visible and requires explicit amount entry. Clean digital amounts retain automatic extraction.

| Frozen synthetic result | Exact fields | Incorrect | Abstentions | Correct source evidence |
| --- | ---: | ---: | ---: | ---: |
| Text and digital candidate | 43 | 0 | 11 | 43 |
| Fresh six-scan baseline, v7 | 20 | 0 | 16 | 20 |
| Fresh six-scan candidate, v8 | 18 | 0 | 18 | 18 |

The v8 scan candidate withheld two correct English prefills. The fresh six-scan set had no incorrect fields in either revision, and the strict coverage gate flagged the drop. The earlier faded Arabic failure was withheld on a separate regression replay. Manual amount and tax entry were exercised with synthetic originals. Reviewer correction effort and time remain unmeasured. Receipt OCR and supplied crops have separate evaluation scopes. [Frozen evaluation and configuration](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/fbb3ee8f4a6c262c36d76796b3d1b2808921ec99/portal/evals/QUOTATION-SCAN-V3-RESULTS.md)

## Reproduction and evidence

The [10 December portal CI](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/48505949482) recorded 294 Linux integration passes and one Windows-specific skip, verified SQLite migrations, built the frontend and ran the PostgreSQL Compose rehearsal, mixed-language intake and stale approvals, API/worker restart and the maintenance gate. A clean isolated checkout reproduced English and Arabic upload, source inspection, manual correction, comparison, simulated approval and the printable report. The mixed-language API exercise also checked an unrecoverable page limit, a valid replacement, stale approval rejection and pinned report reopening.

Chrome 158 on Windows verified keyboard navigation, focus recovery and both locales at 320, 360 and 390 pixels. Ten sampled contrast measurements were at least 4.94:1. The net amount and VAT instructions measured 8.52:1 and 8.19:1. A separate Chromium 159 session verified actual 200% zoom for sign-in and the upload dialog. The accessibility tree check has no screen-reader speech evidence.

In the native disposable SQLite run, queued OCR became ready 1.047 seconds after the test worker started. Quiesced capture took 0.062 seconds. Restore through approved report and original-file verification took 6.547 seconds. The schema remained `7f0600000001`. Two original downloads matched, and signed-out and cross-tenant reads were denied. These single-run timings are local observations. The local Docker engine timed out, so current-candidate local PostgreSQL restore and older-runtime rollback remain open. GitHub CI verified the guard on the current candidate and the earlier rollback rehearsal retains its own revision.

## Acceptance remaining

An independent engineer and native screen-reader/device sessions are pending. The timed synthetic pilot requires the independently checked answer key and actual consented reviewer observations. Real-document acceptance requires 30–50 authorised and anonymised quotations, targeting at least ten Arabic-only, with checked page-linked answers and frozen scoring rules. Source review and any hosted deployment are separate decisions.

## Build provenance and commands

The Linux CI job used Python 3.12.16, Node 22, locked backend and frontend dependencies, and PostgreSQL 17. The Docker build exported these manifests for its disposable stack. They identify CI outputs and were not published as release images.

| Service | CI image manifest SHA-256 |
| --- | --- |
| Web | `573a90556d9796010bf0b85b0cf693e299b94446c31a301aefce7156a2f5fbf4` |
| API | `b28e92f753eb97f04421ff88f076fcba1b1b3d7b492931da33186159f4c30a07` |
| Worker | `27043aa4b5ec5ad3c7afcb72d07f46e993477a4ac7821f261414513eb285f58c` |

The Windows clean checkout used the same locked frontend dependency tree already installed on the workstation. The lockfiles matched SHA-256 before reuse. The first local package install filled the system drive and the first screenshot attempt ran out of space there. The successful build and evidence run used the temporary drive. The native run kept SQLite and the standalone worker in disposable directories. [Setup and exact revision](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/fbb3ee8f4a6c262c36d76796b3d1b2808921ec99/portal/RELEASE-CANDIDATE.md)

From the isolated checkout, use these entry points with your disposable portal running on loopback. Install the locked development dependencies and the browser and OCR prerequisites first.

```powershell
# From portal/apps/web
npm ci
npm run build
# From portal, against the isolated Compose stack
$env:PYTHONPATH = (Resolve-Path backend/src).Path
python scripts/rehearse_scanned_browser.py --url http://localhost:18763 --channel chrome
python scripts/rehearse_mixed_quotation.py --url http://localhost:18763
```
