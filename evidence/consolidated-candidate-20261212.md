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

## Reproduce the browser journey

With source access, use the [clean-checkout setup at the tested revision](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/ed9a08e2adee6ab152a52f3077b87990c9a550c9/portal/README.md#reproduce-the-portal-from-a-clean-checkout). Use the locked test Python environment, Chrome and a disposable Compose stack with synthetic inputs. From `portal/`, run the script against the loopback URL of that stack. The example uses the setup guide’s port.

```powershell
$env:PYTHONPATH = 'backend/src'
python scripts/rehearse_scanned_browser.py --url http://localhost:18763 --channel chrome --locale both
```

Expect an English and an Arabic review journey, separate reviewer approval, and matching original hashes in printable and JSON reports after replacement. The public preview uses a different release and does not reproduce this local result.
