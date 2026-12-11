# NAWA full portal release candidate

Reviewed 10 December 2026. Procurement analysts need to compare bilingual supplier quotations while retaining the exact source used for each amount and approval. I built the intake, OCR review and evidence workflow so financial values can be corrected against the original page and a separate reviewer can make a simulated decision.

Latest candidate evidence was reviewed on 11 December 2026.

## Applications and revisions

| Component | Reviewed evidence |
| --- | --- |
| Combined portal candidate | `6ae73cd3895bde27fee6ba26aa16eaaa845f228c` combines the portal, accessibility follow-up and README reference. Local verification pinned PostgreSQL 17.11, Alembic schema `7f0600000001` and the web image digest. [Exact candidate](https://github.com/shah-hussain-bangash/nawa-document-intelligence/tree/6ae73cd3895bde27fee6ba26aa16eaaa845f228c) · [Sanitized observations](candidate-observations-20261211.json) |
| Python demo and Windows desktop | Separate applications already on application main at `66b0024749a7eee081d7630b191a9e72859b55a0`. Their source trees are unchanged by this candidate. |
| Full portal | React, FastAPI and extractor v8 at `fbb3ee8f4a6c262c36d76796b3d1b2808921ec99`, open for review in [PR #40](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/40). |
| Bilingual review follow-up | Draft head `47b04258ad91f61545e9e2e45801d98fdf45269f` matches the combined candidate's portal tree and includes the 200% zoom fix. Historical test attributions below retain their original revisions. [Draft PR #44](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/44). |
| Hosted synthetic preview | Last verified live at `766c67f40e8bb0a978a91b859dcebd2459176add`, with a separate staged change in [draft PR #41](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/41). |
| NEXUS integration experiment | [Draft PR #42](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/42) adds a local/test API login mode. It remains separate from the full portal and its browser sign-in. |

## Architecture and safety decision

The full Compose stack uses Nginx, the FastAPI service, PostgreSQL and a separate OCR worker. The portal binds reviews and reports to document versions and SHA-256 values. The worker uses leases for interrupted jobs. The fallback procedure stops the worker and applies a read-only Nginx overlay that blocks drafting and other client API writes through the proxy. The local Windows reproduction used a production web build, native worker and disposable SQLite. The hosted preview is a separate synthetic single-service deployment.

One faded synthetic Arabic quotation produced AED 6.00 where its original showed AED 3,825.00. A confidence threshold or unreviewed OCR prefill still allows a plausible wrong number to affect comparison. The chosen rule leaves OCR-derived net amounts blank, keeps the original page visible and requires explicit amount entry. Clean digital amounts retain automatic extraction.

| Frozen synthetic result | Exact fields | Incorrect | Abstentions | Correct source evidence |
| --- | ---: | ---: | ---: | ---: |
| Text and digital candidate | 43 | 0 | 11 | 43 |
| Fresh six-scan baseline, v7 | 20 | 0 | 16 | 20 |
| Fresh six-scan candidate, v8 | 18 | 0 | 18 | 18 |

The v8 scan candidate withheld two correct English prefills. The fresh six-scan set had no incorrect fields in either revision, and the strict coverage gate flagged the drop. The earlier faded Arabic failure was withheld on a separate regression replay. Manual amount and tax entry were exercised with synthetic originals. Reviewer correction effort and time remain unmeasured. Receipt OCR and supplied crops have separate evaluation scopes. [Frozen evaluation and configuration](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/fbb3ee8f4a6c262c36d76796b3d1b2808921ec99/portal/evals/QUOTATION-SCAN-V3-RESULTS.md)

## Reproduction and evidence

### Combined candidate verification on 11 December 2026

| Exact candidate check, 11 December 2026 | Local observation |
| --- | --- |
| Concurrent editing | Six overlapping save pairs each produced one success and one conflict. The winning edit alone persisted, with one new revision, pinned evidence and one audit event. |
| Database upgrade | SQLite and PostgreSQL reached schema `7f0600000001`. The PostgreSQL upgrade of a populated synthetic prior schema retained the document, case, workflow run and approval. The authorized reviewer could download the exact pinned original. |
| Workload and worker crash | All 36 English and Arabic synthetic uploads became ready in three capped trials. Each 12-scan burst finished in 11.8–12.9 seconds. A separate single-scan crash rehearsal reached ready 303.234 seconds after the kill request with natural lease expiry, the original preserved and the amount still withheld. |
| Browser and identity | Local Keycloak verified separate analyst and reviewer accounts through the scanned workflow, preservation of both report pins, and tenant and session denials. A separate synthetic reviewer completed TOTP enrollment and challenge. The local HTTPS run verified Secure, HttpOnly and SameSite=Lax cookies, rejected invalid writes and accepted one authorized test case. |

These observations cover two synthetic workload PDFs, one crash sample and disposable identity realms. They do not measure sustained load, reviewer speed, institutional MFA policy or hosted readiness. [Machine-readable observations](candidate-observations-20261211.json)

GitHub's hosted run for `6ae73cd` stopped before job execution. Independent review remains open. [Exact candidate hosted check](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/48732975907)

The [10 December portal CI](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/48505949482) recorded 294 Linux integration passes and one Windows-specific skip, verified SQLite migrations, built the frontend and ran the PostgreSQL Compose rehearsal, mixed-language intake and stale approvals, API/worker restart and the maintenance gate. A clean isolated checkout reproduced English and Arabic upload, source inspection, manual correction, comparison, simulated approval and the printable report. The mixed-language API exercise also checked an unrecoverable page limit, a valid replacement, stale approval rejection and pinned report reopening.

Chrome 158 on Windows verified keyboard navigation, focus recovery and both locales at 320, 360 and 390 pixels. Ten sampled contrast measurements were at least 4.94:1. The net amount and VAT instructions measured 8.52:1 and 8.19:1. A separate Chromium 159 session verified actual 200% zoom for sign-in and the upload dialog. Those browser checks apply to `fbb3ee8`. The follow-up reproduced a keyboard focus loss after closing nested quotation review and a Firefox/NVDA omission of VAT guidance. It restores focus to the extraction button and separates the VAT field description from the live warning. On `421b8b8`, NVDA in Firefox and Chrome announced the field guidance and unresolved warning in both languages. The frontend build, bilingual manual VAT regression, and full synthetic browser workflow passed on that revision. The earlier accessibility commit `ceb42c2` passed 295 native Windows integration tests, with no skips. Hosted checks for the follow-up did not execute. The NVDA sample records announcements and leaves pronunciation and independent user testing open. [Accessibility review and verification](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/44)

In the native disposable SQLite run, queued OCR became ready 1.047 seconds after the test worker started. Quiesced capture took 0.062 seconds. Restore through approved report and original-file verification took 6.547 seconds. The schema remained `7f0600000001`. Two original downloads matched, and signed-out and cross-tenant reads were denied. These single-run timings are local observations.

On the same `fbb3ee8` source, a native Windows PostgreSQL 18.6 rehearsal restored two approved reports and four pinned original hashes while preserving access restrictions. Quiesced capture took 0.221 seconds. Restore through verification took 16.108 seconds, including creation of the replacement cluster. A separate rehearsal held the same schema while falling back to extractor v6 behind the Nginx write guard. With the worker stopped, the three sampled writes returned HTTP 503 and authorized access to approved evidence continued. Returning to v8 restored drafting with the scanned amount still blank for human review. The fallback and return checks took 12.890 seconds and 14.917 seconds. These are single native runs with synthetic data and are separate from the Linux PostgreSQL 17 Compose check. [Dated recovery results](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/40)

### Current portal draft verification on 10 December 2026

Removing a quotation during an extraction request could let the late review dialog remove a different row from the unsaved form. The fix at `428fb66a3cfb2ff868dc3f281b3abaa847b94341` disables row removal and source selection while extraction is pending. Four English and Arabic browser regressions across new and saved forms verified that the unrelated quotation survives and that focus returns to Add quotation. The production build and synthetic scanned and mixed-language workflows passed using separate demo analyst and reviewer roles.

At that same revision, the local Windows suite recorded 295 passes and zero skips. The offline Linux suite recorded 294 passes and one Windows-only smoke skip. Both recorded zero failures and one LangGraph deprecation warning. The local production Compose run used PostgreSQL 17.11 and Alembic `7f0600000001`. API and worker restart preserved the checked approved report and its original-file hashes. Maintenance mode blocked three sampled writes and normal mode restored drafting. Build through readiness and restart through proxy readiness took 44.3 and 5.7 seconds respectively in this local run. [Current local verification](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/44#exact-head-postgresql-compose-and-browser-rehearsal-on-10-december-2026)

A separate fresh-volume restore at `1aedf083188e2590df229ca27999a7a2eae02a80` preserved two approved reports, four pinned originals and access denials. An incorrect checksum stopped restoration before the target started. At that earlier revision, a guarded fallback to extractor v6 blocked both tested scanned-draft requests with the worker stopped. Returning to v8 let drafting resume while withholding OCR-derived amount and VAT for manual review. [Restore evidence](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/44#exact-head-postgresql-backup-and-restore-on-10-december-2026) · [Rollback evidence](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/44#exact-head-guarded-version-rollback-on-10-december-2026)

GitHub reported that the hosted portal job for `428fb66` did not start because of a payment or spending-limit issue. The earlier successful hosted run still applies to `fbb3ee8`. [Historical hosted annotation](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/48554167267)

### Current candidate recovery — 11 December 2026

A disposable PostgreSQL 17.11 restore on `428fb66a3cfb2ff868dc3f281b3abaa847b94341` preserved two approved synthetic reports, four pinned original-file hashes and the sampled access denials. The checksum check stopped an invalid restore before target startup. The same revision passed a separate guarded fallback to `e3225cb` and returned to v8 with both scanned net amounts and VAT values still held for manual review. Alembic schema `7f0600000001` was retained in both local exercises. In single runs, restore through evidence verification took 49.814 seconds, fallback through verification took 60.703 seconds, and return through drafting and report verification took 77.834 seconds. [Fresh-volume restore](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/44#current-draft-backup-and-restore-on-11-december-2026) · [Guarded rollback](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/44#current-draft-guarded-rollback-on-11-december-2026)

### Hosted preview entry check on 10 December 2026

In a fresh Chrome 158 session, the [public synthetic preview](https://nawa-document-intelligence-demo.onrender.com/) showed sign-in at the homepage and on a direct visit to Documents. The advertised synthetic analyst session opened Documents in English and Arabic. Signing out returned to sign-in and protected session and workspace requests returned HTTP 401. Both public quotation samples returned valid PDFs. The language switch kept its English accessible name in Arabic mode, although the Documents interface switched to Arabic and right-to-left layout.

This check exercised sign-in, Documents navigation and sign-out with the public synthetic preview. No shared document or case was changed. The currently deployed source revision was not independently identified. The local portal and earlier dated hosted evidence retain their own scopes.

### Combined checkout demonstration on 11 December 2026

Local integration commit `31cec7412ec44168528ed99a2681540537f5a45e` combines the portal review in #40, the accessibility and quotation-row changes in #44, and the README follow-up in #43. Its portal tree is identical to the one verified at `428fb66`. The Python demo and Windows desktop directories still match application `main`.

A fresh Chrome 158 walkthrough on the combined checkout exercised synthetic English and Arabic scanned intake, original-page and SHA-256 verification, manual entry of amount and VAT, financial comparison, approval by a separate demo role, and the pinned printable report. Four screenshots and three short role-specific clips were captured locally. Six browser viewport checks at 320, 360 and 390 pixels across both languages passed without document overflow. Ten sampled contrast readings ranged from 4.94:1 to 15.05:1. The result covers selected browser states. Supervised NVDA speech verification and physical-device checks remain open. [Application review handoff](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/40#independent-review-handoff)

The 11 December zoom follow-up in [draft PR #44](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/44#200-quotation-reflow-fix-on-11-december-2026) is now at `47b04258ad91f61545e9e2e45801d98fdf45269f`. It fixes page overflow caused by the procurement table’s hidden Actions heading. The identical local portal tree passed the actual 200% Chromium check in English and Arabic, including keyboard VAT recheck and quotation removal. The earlier recorded demonstration and recovery evidence keep their original revisions. [Latest hosted execution blocker](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/48731561181)

### NVDA speech sample on the combined candidate

On 11 December 2026, NVDA 2026.3.2 sampled the bilingual quotation review on `6ae73cd`. Firefox 153.0 matched all 13 expected English phrases and all 13 Arabic phrases. Chrome 158.0.8127.108 matched 12 of 13 English phrases and all 13 Arabic phrases. Both browsers announced the VAT field guidance, unresolved warning and focus return to Add quotation in both languages. Chrome missed the initial English Upload document announcement. The sample covers one synthetic workflow. Independent assistive-technology acceptance and physical-device testing remain open.

In two additional Chrome sessions on the same candidate, all six English and Arabic keyboard trials per session reached the Upload document button, opened the dialog, and returned focus after Escape. NVDA matched 4 of 30 expected phrases in the first session and all 30 in the second, which also confirmed the portal was the Windows foreground window at each sampled checkpoint. The difference between sessions remains unexplained. The follow-up did not isolate a portal defect.

The same candidate also passed the quotation review reflow check at actual 400% Chromium 159 tab zoom. In a 320 by 240 CSS-pixel viewport, sign-in, upload and review fit without page-level horizontal scrolling in the sampled flow. The English and Arabic VAT recheck remained keyboard accessible, and removing the reviewed row preserved the other row and returned focus to Add quotation. Viewport-only captures confirmed the action was visible. The check covers those screens and paths in Chromium.

On the same candidate, Chromium 159 emulated light and dark forced-color palettes in English and Arabic. All four scenarios preserved a visible three-pixel focus outline on the VAT recheck button, VAT field and Add quotation control. The warning stayed visible in both languages, and removing one quotation preserved the other row. This check used browser emulation and synthetic data.

### Digital financial boundary evaluation on 11 December 2026

A separate frozen set of six synthetic digital quotations tested gross-only totals, negative amounts, conflicting currencies and ambiguous tax and date formatting. On `6ae73cd`, 28 of 36 fields were exact, eight were expected abstentions, and no incorrect outputs were observed. All 28 emitted values matched their annotated source page and excerpt. The exact counts were 11 for English, 10 for Arabic and 7 for mixed language, with two documents per group. The set used searchable PDFs and UTF-8 text with project-authored references. It measures digital extraction and abstention behavior under the sampled conditions.

### Fresh image-only scan evaluation on 11 December 2026

On `6ae73cd`, three frozen synthetic scans returned nine exact fields with nine correct citations, zero incorrect outputs and nine blanks across 18 fields. The skewed English, faded Arabic and boxed bilingual scans returned four, two and three exact fields respectively. Six blanks were the required amount and VAT confirmations. The other three were delivery and validity on the faded Arabic scan and validity on the bilingual scan. A fourth scan with a blank page returned HTTP 409 for draft creation. The portal ran with a separate OCR worker and verified each original download against its frozen bytes. The set covers one project-authored scan per language and layout.

## Acceptance remaining

Independent engineering review and broader device and assistive-technology user testing are pending. All four frozen synthetic pilot scans passed API and assisted-mode browser preflight on `421b8b8`, including matching original bytes, page rendering and blank amount and VAT fields. The timed pilot still requires a checked answer key and actual reviewer observations. No human timing or error-rate results have been collected. Real-document acceptance requires 30–50 authorised and anonymised quotations, targeting at least ten Arabic-only, with checked page-linked answers and frozen scoring rules. Source review and any hosted deployment are separate decisions.

A separate scripted preflight on 11 December verified that all four frozen synthetic pilot originals also work on `6ae73cd`. The API and browser matched the original bytes, the browser rendered the pinned pages, and scanned amounts and VAT required human entry. These are setup observations. The pilot protocol and scoring revision stay pinned pending the independent answer-key check and a facilitator decision on the timed-session build.

## Build provenance and commands

The Linux CI job used Python 3.12.16, Node 22, locked backend and frontend dependencies, and PostgreSQL 17. The Docker build exported these manifests for its disposable stack. They identify CI outputs and were not published as release images.

| Service | CI image manifest SHA-256 |
| --- | --- |
| Web | `573a90556d9796010bf0b85b0cf693e299b94446c31a301aefce7156a2f5fbf4` |
| API | `b28e92f753eb97f04421ff88f076fcba1b1b3d7b492931da33186159f4c30a07` |
| Worker | `27043aa4b5ec5ad3c7afcb72d07f46e993477a4ac7821f261414513eb285f58c` |

The Windows clean checkout used the same locked frontend dependency tree already installed on the workstation. The lockfiles matched SHA-256 before reuse. The first local package install filled the system drive and the first screenshot attempt ran out of space there. The successful build and evidence run used the temporary drive. The native run kept SQLite and the standalone worker in disposable directories. [Setup and exact revision](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/fbb3ee8f4a6c262c36d76796b3d1b2808921ec99/portal/RELEASE-CANDIDATE.md)

From an isolated checkout of `6ae73cd3895bde27fee6ba26aa16eaaa845f228c`, use these entry points with your disposable portal running on loopback. Install the locked development dependencies and the browser and OCR prerequisites first. [Pinned setup](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/6ae73cd3895bde27fee6ba26aa16eaaa845f228c/portal/README.md#reproduce-the-portal-from-a-clean-checkout)

```powershell
# From portal/apps/web
npm ci
npm run build
# From portal, against the isolated Compose stack
$env:PYTHONPATH = (Resolve-Path backend/src).Path
python scripts/rehearse_scanned_browser.py --url http://localhost:18763 --channel chrome
python scripts/rehearse_mixed_quotation.py --url http://localhost:18763
```
