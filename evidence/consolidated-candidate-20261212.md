# NAWA consolidated portal evidence

Observed locally on 12 December 2026 using synthetic documents and disposable services. Tested source `ed9a08e2adee6ab152a52f3077b87990c9a550c9`, portal 0.6.6, extractor `labelled-quotation-v12`, and Alembic schema `7f0600000001`. The private review branch at `3a76fed8944d119db93999bea544ce10bac2793c` adds five documentation changes. The Python demo, Windows desktop application and hosted synthetic preview have separate revision histories. [Revision-pinned application evidence, repository access required](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/3a76fed8944d119db93999bea544ce10bac2793c/docs/07-case-study/NAWA_PORTAL_CURRENT_CANDIDATE.md)

## Synthetic quotation evaluation

| Frozen set | Observations |
| --- | --- |
| Six digital quotations, two English, two Arabic and two mixed | 28 exact prefills with correct page citations, eight expected blanks, zero incorrect values. English returned 11 and withheld one. Arabic returned 10 and withheld two. Mixed returned seven and withheld five. |
| Eight scanned quotations | All eight reached OCR ready. Net amount, VAT, validity date and delivery duration required original-page review on every draft. Six cases with supported date and delivery values accepted verified entries. The two ambiguous or unsupported cases were rejected. |

The same eight scans were compared with historical v10 source `811cd549e5dbd834395845bb787ea563ee99877b`. V10 correctly prefilled four delivery durations, while v12 withheld all eight, including six answerable durations and two unsupported values. Neither revision emitted an incorrect delivery prefill in this set. The candidate gives up automatic coverage for scanned financial and metadata fields. Reviewer effort and time savings require human observations.

## Local engineering verification

- Windows portal regression recorded 315 passes. Linux recorded 314 passes and one Windows-only skip. Fresh SQLite migrations reached the expected head on both.
- A clean Compose stack using PostgreSQL 17.11 completed digital, scanned and mixed-language workflows. English and Arabic browser rehearsals exercised keyboard report access, PDF and JSON exports, and pinned original hashes after a source replacement. An earlier accessibility check found limited NVDA table navigation in Chrome’s saved-PDF viewer. The HTML report supported the sampled table navigation.
- Disposable Keycloak verified separate roles, cross-tenant access denial and membership revocation. PostgreSQL and file restoration preserved two approved reports and four pinned originals with their access restrictions. Verification completed in 54.282 seconds in one local run. Guarded fallback blocked scanned drafting until the candidate returned.
- Hosted GitHub Actions jobs stopped before executing any steps. The evidence covers local engineering verification. Deployment, institutional identity, approved real quotation acceptance and timed reviewer sessions remain pending.

## Bounded workload and worker crash recovery

Both rehearsals used source `ed9a08e2adee6ab152a52f3077b87990c9a550c9`, pinned local images, PostgreSQL 17.11 and disposable synthetic data.

- **Concurrent intake.** All 36 uploads reached ready across three fresh trials. Each trial used four upload clients and repeated one English and one Arabic scan six times each. The 12-document bursts took 12.342–12.895 seconds. Per-trial upload p95 was 2.075–2.094 seconds. The oldest sampled queued job was nine seconds. Three additional uploads remained queued with the worker stopped and reached ready 3.002–3.087 seconds after its start was requested. API and worker were each capped at one CPU and 512 MiB. [Revision-pinned workload exercise](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/ed9a08e2adee6ab152a52f3077b87990c9a550c9/portal/scripts/rehearse_quotation_workload.py)
- **In-flight OCR crash.** A disposable worker was stopped after rasterizing one synthetic English page and before text recognition. The replacement respected the active lease. The scan reached ready on its second attempt **299.784 seconds** after the kill request, including the **297.644 seconds** of lease time remaining. The downloaded original matched the uploaded bytes, and net amount, VAT, validity date and delivery duration remained subject to manual review. [Revision-pinned worker lease logic](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/ed9a08e2adee6ab152a52f3077b87990c9a550c9/portal/backend/src/uae_ai/worker.py)

The bursts measured bounded local intake. The crash timing is one local observation at the start of OCR. Sustained throughput, recovery at other crash points, and production service targets remain unverified.

## Microsoft Edge bilingual PDF verification

On 12 December 2026, Edge `158.0.4370.61` printed the synthetic English and Arabic evidence reports from source `ed9a08e2adee6ab152a52f3077b87990c9a550c9`. Each report spanned three A4 pages. All six pages were inspected, with visible margins of at least 13.83 mm. Table headings repeated on continuation pages, all 20 financial totals stayed intact, and each report retained all 20 source IDs and SHA-256 hashes.

The structure check verified six localized headings in order, six scoped column headers, 20 ordered rows, document language and structure-based tab order in each PDF. Screen-reader navigation in Edge’s PDF viewer remains unverified. [Revision-pinned report renderer](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/ed9a08e2adee6ab152a52f3077b87990c9a550c9/portal/backend/src/uae_ai/domain/reports.py)

## Narrow report follow-up and integrated regression

The browser report now keeps amounts and currency codes together and lets keyboard users scroll the labelled quotation table. The follow-up corrects column labels that could split mid-word at high zoom. Chromium verified actual 200% and 400% zoom in English and Arabic at local fix revision `7dd3e6f3b86e9d5f02151d4f5f01e7ae458dc44b`. At 400%, the keyboard reached the final column in both languages with a visible outline in Chromium’s forced-colors mode. Chrome and Edge passed the narrow-width and PDF structure checks. The 12 printed page images matched the earlier verified output pixel for pixel.

[English synthetic report at 400% zoom](report-reflow/en-400-forced-colors.png) · [Arabic synthetic report at 400% zoom](report-reflow/ar-400-forced-colors.png)

The same runtime change was verified in the consolidated local candidate `2de4be723f70baea62c5d33238f14e23fc0a3ed3`. A clean Compose build completed digital, scanned and mixed workflows and both language journeys through approval and reporting. The pinned originals and approved report still verified after restarting the API and worker. Windows recorded 315 passes. Offline Linux recorded 314 passes and one Windows-only test skipped and covered on Windows. Both fresh SQLite migrations reached `7f0600000001` with no drift. A later NVDA sample on that revision captured the English Supplier and Net amount headers and the first amount. The Arabic sample was inconclusive after foreground focus was interrupted. The change was subsequently included in application PR #40.

## Restore and guarded rollback on the report follow-up

The locally integrated report revision `2de4be723f70baea62c5d33238f14e23fc0a3ed3` preserved two approved synthetic reports and four pinned originals during a matched PostgreSQL and file restore. The English and Arabic print routes kept their source hashes and access restrictions. A mismatched backup checksum blocked startup. Restore through verification took **57.501 seconds**.

A separate same-schema drill fell back to `e3225cbd0d2973696a6661e40cbf1ee79683bb63` with the worker stopped and the API behind the read-only proxy. Both scanned draft probes returned HTTP 503. Fallback through verification took **61.305 seconds**. Return through core verification took **78.669 seconds**, after which both scanned drafts again withheld net amount, VAT, validity date and delivery duration. Bilingual report checks before and after the rollback preserved the source hashes and access restrictions. These are individual local observations using disposable data.

## Browser regression and CI installation rehearsal

Local workflow revision `49171abc4b24baee4ad59599e4ce12002d54e888` adds the English and Arabic browser rehearsal to the existing portal CI stack. The rehearsal passed locally on Windows and on Linux with bundled Chromium. It checked separate approval, keyboard scrolling at 320 CSS pixels, and matching source hashes in the printed report and JSON export.

A clean Ubuntu 24.04 container with an empty browser cache ran the planned install command. Playwright 1.62.0 installed the system dependencies and Chromium headless shell 151.0.7922.34. The new browser opened a synthetic page and generated an A4 PDF. The clean installation check and the Linux portal journey were separate local runs. The workflow was subsequently included in application PR #40. The hosted jobs on the candidate stopped before running any steps.

## Disposable identity compatibility follow-up

Application PR #40 now includes fixture revision `b929858b4639e7a1350e7a19420e7847bd64fad9`. The change makes generated local identity certificates work with Python 3.14's strict TLS verification. The disposable Keycloak workflow passed in Python 3.14.8 with certificate verification enabled and the unchanged application images from `49171abc4b24baee4ad59599e4ce12002d54e888`. The full local suite recorded 316 Windows passes and 315 Linux passes. The one Windows-only test skipped on Linux passed on Windows. Hosted jobs stopped before executing any steps. [Application PR #40](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/40) · [Hosted run](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/49233596173)

## Desktop WebKit report check

On 14 December 2026, Playwright WebKit 27.2 on Windows rendered the synthetic quotation report directly from `b929858b4639e7a1350e7a19420e7847bd64fad9`. All six English and Arabic scenarios at 320, 390 and 1280 CSS pixels exposed six localized column headers and 120 data cells. There was no page-level horizontal overflow or unwanted line break within a financial value or header word. Focus moved from Print to the labelled table region with a visible outline. Keyboard arrows reached the far edge in all four narrow cases, including both Arabic right-to-left layouts.

This run covered report HTML in desktop WebKit. Physical iOS or macOS Safari, screen-reader speech, and PDF output remain outside this check. [Measured results](verification/webkit-report-b929858.json)

## English and Arabic report contrast

On 14 December 2026, Chrome 158.0.8127.108 on Windows checked computed foreground and background colors in the synthetic report rendered from `b929858b4639e7a1350e7a19420e7847bd64fad9`. The six scenarios covered English and Arabic at 320 CSS pixels in the default palette and Chromium-emulated light and dark forced colors. All ten sampled text areas per scenario met the 4.5:1 threshold. The lowest default-palette sample was 5.87:1, and the keyboard outline around the focused quotation table measured 7.94:1 against its adjacent background. In forced colors, the sampled text measured 21:1 and the outline measured 15.13:1 in light mode and 14.37:1 in dark mode.

The test samples the browser report palette and table outline. It does not establish contrast for the entire portal, native Windows high-contrast themes, saved PDFs, or WCAG conformance. [Measured results](verification/report-contrast-b929858.json) · [W3C minimum text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) · [W3C non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)

## Arabic screen-reader follow-up

On 14 December 2026, NVDA 2026.3.2 with Chrome 158.0.8127.108 sampled the synthetic Arabic HTML report rendered from `b929858b4639e7a1350e7a19420e7847bd64fad9`. With the report in the foreground, table quick navigation announced the Arabic Supplier column header (المورّد). The sample did not confirm spoken net amount labels or values. A retry with dedicated Windows arrow-key events repeated the Supplier announcement before losing focus during value navigation. This is partial evidence for the browser report. Arabic cell navigation, PDF viewer speech and assistive-technology conformance remain open. [Sanitized speech receipt](verification/nvda-ar-report-b929858.json)

## Portal readability and Arabic Analytics follow-up

On 14 December 2026, clean disposable Compose builds of the candidate `b929858` and the CSS follow-up `4c825f4` were checked in Chrome 158.0.8127.108 with synthetic data. The check covered sign-in and ten portal routes at 320 and 1366 CSS pixels in English and Arabic. Both revisions had zero automatic axe-core contrast violations and no page-level horizontal overflow across 44 scenarios. Axe left 332 element instances per revision for further review.

Rendered-pixel measurements found an Arabic desktop Historical workload axis label at 1.94:1 on the candidate. Keeping chart coordinates left-to-right within the right-to-left page raised the lowest Arabic desktop Analytics label to 5.74:1 on the follow-up. All 54 sampled text groups met the 4.5:1 threshold after the fix. The follow-up is a separate draft against the branch used by application PR #40. [Measured results](verification/portal-contrast-b929858-4c825f4.json) · [Application draft PR #47](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/47)

The tracked browser regression at `eb6e82fb601cc324418f46ac2c7b205ccc72d280` was run against both disposable builds. It failed as expected on the original `b929858` at 1366 CSS pixels (1.94:1) and passed on `eb6e82f` at 1366 and 320 CSS pixels (5.74:1 at both widths). The existing English run also passed all 37 sampled contrast groups on the follow-up. Both stacks were removed after testing. [Run command and prerequisites](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/eb6e82fb601cc324418f46ac2c7b205ccc72d280/portal/evals/workspace-recovery-v1/README.md#arabic-analytics-chart-regression)

## Bilingual workflow on the Arabic Analytics draft

On 14 December 2026, a clean local Compose build of application draft PR #47 at `eb6e82fb601cc324418f46ac2c7b205ccc72d280` completed the English and Arabic scanned quotation journeys in Chrome 158.0.8127.108. The scripted analyst and reviewer were separate demo accounts. Each journey verified upload, OCR, original-page inspection, comparison, simulated approval, keyboard access to the narrow report, and matching source hashes in the browser report and JSON export after source replacement. The report also generated an A4 PDF. The disposable stack was removed after verification.

GitHub Actions reported eight failed jobs across push and pull-request runs. Each recorded zero executed steps. This leaves hosted verification open. PR #47 remains a draft against the branch used by PR #40. [Local and hosted verification record](verification/bilingual-workflow-eb6e82f.json) · [Application draft PR #47](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/47)

The [pre-deployment review record](release-readiness-20261214.md) identifies the exact branch relationship, changes already represented from earlier PRs, and open integration and acceptance gates.

## Separate Python demo checks

On 14 December 2026, the Python demo from `eb6e82fb601cc324418f46ac2c7b205ccc72d280` ran locally in Linux containers with Python 3.11.18, English and Arabic Tesseract data, and an isolated PostgreSQL 17.12 service. All 123 tests passed with zero skips, including the two PostgreSQL persistence and restart tests.

A separate image built from the tracked root Dockerfile passed the localhost dashboard check with a read-only container, temporary writable directory and dropped capabilities. Its health check passed, the synthetic English sample was available, and loading it returned a total of AED 1,050.00. The temporary containers and network were removed. These results belong to the standalone Python demo and are local evidence for the hosted demo and Docker jobs that stopped before execution. [Local demo check receipt](verification/python-demo-ci-eb6e82f.json)

## Separate Windows desktop checks

On 14 December 2026, the Windows desktop source exported from `eb6e82fb601cc324418f46ac2c7b205ccc72d280` matched the desktop tree on application `main`. The VB.NET WPF Release build completed with zero warnings and errors on .NET SDK 10.0.401. The WPF harness passed 18 recovery and state checks. The desktop backend passed 17 tests with zero skips, including a disposable PostgreSQL restart and concurrency check and an English scanned-PDF OCR check. The compiled client passed another 21 checks against a separate temporary SQLite service.

The tests ran in separate disposable sessions. The PostgreSQL container removal was confirmed before running the native-client harness. These checks apply to the Windows desktop and its own FastAPI service. They do not supply hosted CI or independent acceptance for the full portal. [Windows desktop verification](verification/windows-desktop-eb6e82f.json)

## Full portal test suite on PR #47

On 14 December 2026, the full portal test suite ran locally from `eb6e82fb601cc324418f46ac2c7b205ccc72d280`. Native Windows passed all 316 tests. Offline Linux passed 315 and skipped the Windows-specific process-control test, which passed in the Windows run. Both disposable SQLite databases migrated to `7f0600000001`, and Alembic reported no schema drift. Both runs emitted the existing LangChain pending-deprecation warning.

This evidence covers the portal backend tests and schema validation. The clean local browser journey and separate demo and desktop results are recorded above. GitHub-hosted execution remains open. [Exact-revision suite results](verification/portal-suite-eb6e82f.json)

## Restore and guarded rollback on PR #47

On 14 December 2026, the exact draft at `eb6e82fb601cc324418f46ac2c7b205ccc72d280` completed both rehearsals in disposable local PostgreSQL stacks using synthetic quotations. Matched database and original-file restoration preserved two approved reports and four pinned originals. English and Arabic print routes kept their original hashes and access restrictions. A mismatched checksum blocked restore. Restoration through evidence verification took 55.633 seconds.

The same-schema fallback to `e3225cbd0d2973696a6661e40cbf1ee79683bb63` kept the OCR worker stopped and the fallback API off host ports. The maintenance proxy rejected scanned drafting. After returning to the candidate, the worker became ready and both test drafts again withheld net amount, VAT, validity date and delivery duration. Fallback through evidence verification took 61.588 seconds. Return through drafting and evidence verification took 77.085 seconds, with the bilingual print checks verified separately. These are local observations using synthetic data. [Recovery receipt](verification/portal-recovery-eb6e82f.json)

## OIDC and reviewer MFA on PR #47

On 14 December 2026, the full portal at `eb6e82fb601cc324418f46ac2c7b205ccc72d280` completed the English and Arabic scanned workflows with Chrome, Keycloak 26.4.7 and Python 3.14.8. S256 PKCE sign-in mapped separate test accounts to analyst and reviewer roles. The authorized reviewer received HTTP 200 for both localized print reports with matching pinned hashes. Another tenant received HTTP 404. Deactivating the reviewer's application membership revoked existing access with HTTP 401 and denied a fresh callback with HTTP 403 while the Keycloak account stayed enabled.

A separate disposable realm required TOTP for one synthetic reviewer. The session endpoint returned HTTP 401 during enrollment, after password only, and after an incorrect code. A valid code granted the reviewer a session. Local sign-out ended that session. Both scenarios used disposable SQLite, a local test certificate and synthetic identities, and removed their test resources. Institutional identity, organization-wide MFA and deployed TLS remain open. [Exact-revision identity results](verification/portal-identity-eb6e82f.json)

## Local production-mode HTTPS on PR #47

On 14 December 2026, the portal at `eb6e82fb601cc324418f46ac2c7b205ccc72d280` ran with production settings on loopback HTTPS through Caddy, OIDC enabled and demo seeding disabled. The OAuth state and session cookies had Secure, HttpOnly and SameSite=Lax attributes. Browser JavaScript could not read the session cookie. Anonymous workspace access returned HTTP 401, and demo sign-in returned HTTP 403.

With an authenticated synthetic analyst, the write without a CSRF token and the write from a foreign origin each returned HTTP 403 and created no case. The authorized write with the expected origin and token returned HTTP 201. Local sign-out returned the session endpoint to HTTP 401. This used a disposable realm, local test certificates, and SQLite. Deployment and institutional identity are outside this result. [Session and identity results](verification/portal-identity-eb6e82f.json)

## Bilingual dashboard register on PR #47

On 14 December 2026, the clean local build at `eb6e82fb601cc324418f46ac2c7b205ccc72d280` showed sign-in first for a signed-out browser opening an existing procurement route. After synthetic analyst sign-in, the dashboard displayed all 38 register entries numbered in order across five groups in both interface languages. The browser matched every recorded English and Arabic title in both interface languages, for 152 matching searches. It also verified the empty state, clearing the filter and the related route destinations. The disposable stack was removed. This verifies the register and its filtering. Each listed capability retains its own implementation and acceptance status. [Register check](verification/dashboard-register-eb6e82f.json)

## Reproduce the browser journey

The 14 December 2026 local browser recording ran from a clean build of `b929858b4639e7a1350e7a19420e7847bd64fad9`. With source access, use the [clean-checkout setup at that revision](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/b929858b4639e7a1350e7a19420e7847bd64fad9/portal/README.md#reproduce-the-portal-from-a-clean-checkout). Use the locked test Python environment, Chrome and a disposable Compose stack with synthetic inputs. From `portal/`, run the script against the loopback URL of that stack. The example uses the setup guide’s port.

```powershell
$env:PYTHONPATH = 'backend/src'
python scripts/rehearse_scanned_browser.py --url http://localhost:18763 --channel chrome --locale both
```

Expect an English and an Arabic review journey, separate reviewer approval, and matching original hashes in printable and JSON reports after replacement. The public preview uses a different release and does not reproduce this local result.
