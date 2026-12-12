# NAWA scanned quotation review and recovery

**Verified 11 December 2026** on portal v0.6.6, extractor v12, commit `51e42541bd6729f57218652a522807ecb58b38c8`. NAWA helps procurement analysts compare English and Arabic supplier quotations while preserving the source used for each decision. The full local portal is the scope of this case study. The hosted synthetic preview, Python demo and Windows desktop app have separate release histories. [Application review](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/45) · [Earlier release evidence](release-candidate-20261210.md)

## Engineering work

A synthetic Arabic quotation showed a delivery duration of **48 days**. The bundled OCR read it as **44**, and the higher-accuracy Arabic model read it as **54**. Both outputs looked like valid durations. A separate scan showed how OCR can turn an ambiguous printed date into a plausible ISO date. The draft needed a stronger safeguard than checking whether a parsed value fits the expected format.

The portal leaves four scanned fields blank for original-page review: net amount, VAT, delivery duration and validity date. It keeps page-linked OCR passages visible. The API requires explicit values before accepting the review and checks that the quotation still refers to the current document version. The Arabic and English review form explains the source checks, and delivery entry accepts Arabic-Indic numerals. Digital-text extraction retains its existing behavior.

The assisted workflow adds manual entry even when OCR reads those values correctly. That cost has not been timed with reviewers. On the eight-scan model-development comparison, each model produced three exact delivery values, one incorrect value, three answerable blanks and one correct blank for an unsupported range. The larger model added one exact currency and the same number of exact delivery values. On the 48-day regression, v12 kept the wrong OCR excerpt visible, left the delivery input blank, rejected an incomplete review and stored the source-checked Arabic-Indic entry as 48.

## Architecture

React serves the analyst and reviewer workflows through Nginx. FastAPI handles intake, access, review and reporting. A separate worker performs OCR with Tesseract, and PostgreSQL and the evidence volume hold workflow state and original files. Report approvals retain the document version and original SHA-256. The maintenance overlay stops draft and other client API writes through the proxy while the worker is stopped. Demo identities were used for the v12 rehearsals. [Sanitized observations](v12-observations-20261211.json)

## Exact candidate evidence

| Local check | Observed result |
| --- | --- |
| Full portal tests | Windows had 314 passes. Linux had 313 passes and one Windows-only skip. |
| Build and workflow | The production frontend and Compose build passed. Digital, scanned and mixed quotation workflows ran through comparison, separate-role approval and report generation. Chrome verified scanned review and both printed source hashes. |
| Backup and restore | A fresh PostgreSQL stack restored two approved reports and four matching original-file hashes. Access restrictions and withdrawal held. An incorrect checksum stopped the restore. Restore through report verification took 50.7 seconds. |
| Previous-version fallback | The same-schema fallback to `e3225cb` ran under the read-only gate with the worker stopped. Scanned drafting was blocked. Approved reports and originals still matched. Local fallback and return through verification took 62.2 and 78.2 seconds. |

The recovery measurements came from single local rehearsals using synthetic data on PostgreSQL 17.11, schema `7f0600000001`. GitHub marked the v12 hosted checks failed before job steps began. The annotations identified a billing or spending-limit issue. [Hosted portal check](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/48781544973)

## Reproduce the workflow

Check out the exact private application revision, install its locked test requirements and run `python -m pytest -q` from `portal`. Build the production UI with `npm ci` and `npm run build` from `portal/apps/web`. Start the portal from a uniquely named Compose project with a fresh database password, an unused loopback port and disposable volumes. Then run the [scanned API rehearsal](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/51e42541bd6729f57218652a522807ecb58b38c8/portal/scripts/rehearse_scanned_quotations.py) or [browser rehearsal](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/51e42541bd6729f57218652a522807ecb58b38c8/portal/scripts/rehearse_scanned_browser.py) against that local URL. The [restoration procedure](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/51e42541bd6729f57218652a522807ecb58b38c8/portal/evals/recovery-authorization-v1/rehearse_recovery.py) uses temporary database and file volumes.

In the walkthrough, use an analyst role to upload the synthetic scans, check each original page and enter the four manual fields. Run the comparison, then switch to a separate reviewer role to approve the simulation and inspect the report’s source versions and hashes.

## Remaining acceptance

Arabic-Indic OCR remains a known weakness. Real-quotation evaluation requires approved de-identified documents and independent reference answers. The timed pilot packet is ready, and participant observations are pending. This evidence supports the sampled workflow and recovery controls. It supplies no measured reviewer time savings, customer adoption, or production recovery objective. [Pilot protocol](quotation-review-pilot.md)
