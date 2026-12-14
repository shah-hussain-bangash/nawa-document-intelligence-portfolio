# NAWA pre-deployment review record

Reviewed on 14 December 2026. This record covers the full NAWA portal and its pending Arabic Analytics follow-up. Deployment remains deferred.

| Review target | Exact revision | State |
| --- | --- | --- |
| Application `main` | `66b0024749a7eee081d7630b191a9e72859b55a0` | Base of [PR #40](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/40) |
| Portal candidate | `b929858b4639e7a1350e7a19420e7847bd64fad9` | Open [PR #40](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/40) |
| Portal candidate with the Arabic Analytics correction | `eb6e82fb601cc324418f46ac2c7b205ccc72d280` | Open [draft PR #47](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/47) against the PR #40 source branch |

## Integration check

The draft is two commits ahead of the portal candidate with zero commits behind. Its three changed files contain one stylesheet correction, the browser regression, and the test instructions. The portal candidate is an ancestor of the draft, and `main` is an ancestor of both. The Python demo and Windows desktop directories match `main`.

[PR #45](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/45) is already an ancestor of the draft. A stable patch-ID check also confirmed the one change from [PR #43](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/43) and all five from [PR #44](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/44). Their review history remains useful. The candidate already carries their audited changes.

## Local evidence on the exact draft

| Area | Verification at `eb6e82fb601cc324418f46ac2c7b205ccc72d280` |
| --- | --- |
| Bilingual workflow | English and Arabic synthetic scans completed intake, OCR, review, separate approval and reporting. Report and JSON hashes stayed pinned after source replacement. [Browser workflow](verification/bilingual-workflow-eb6e82f.json) |
| Portal suite and schema | Windows passed 316 tests. Linux passed 315 and skipped one Windows-only test that passed on Windows. Both disposable databases reached schema `7f0600000001` with no drift. [Suite and schema results](verification/portal-suite-eb6e82f.json) |
| Identity and web security | Disposable Keycloak sign-in, role and tenant checks, revocation, reviewer TOTP, and loopback production-mode cookie, CSRF and origin checks passed in the tested scenarios. [Identity and HTTPS results](verification/portal-identity-eb6e82f.json) |
| Recovery | Local restore preserved two reports, four original hashes and their access restrictions. Same-schema rollback blocked scanned drafting. After return, both test drafts withheld all four guarded fields. [Restore and rollback results](verification/portal-recovery-eb6e82f.json) |
| Accessibility fix | The Arabic desktop chart regression failed at 1.94:1 on the baseline. The corrected draft reached 5.74:1 at both tested widths. [Contrast and regression evidence](consolidated-candidate-20261212.md#portal-readability-and-arabic-analytics-follow-up) |
| Separate applications | The Python demo passed 123 tests and its local Docker smoke check. The Windows desktop passed its Release build, 18 WPF checks, 17 backend tests and 21 native-client checks. [Python demo](verification/python-demo-ci-eb6e82f.json) · [Windows desktop](verification/windows-desktop-eb6e82f.json) |

## Capability matrix

The full portal candidate is `eb6e82fb601cc324418f46ac2c7b205ccc72d280`. The Python demo, Windows desktop and hosted preview are separate review targets. The assigned-case prototype and audit follow-up are outside the full portal candidate. [Prototype PR #46](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/46) · [Audit draft PR #48](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/48)

| Capability | Current implementation | Exact-revision evidence | Limitation | Remaining acceptance |
| --- | --- | --- | --- | --- |
| Quotation intake and OCR | Upload, worker processing and original-page evidence | `eb6e82f` [synthetic browser workflow](verification/bilingual-workflow-eb6e82f.json) | English and Arabic scans in this run | Independently checked multilingual and mixed-layout quotations |
| Financial comparison and reporting | Reviewed inputs feed comparison, independent approval and export. Changes to the source leave issued report hashes pinned. | `eb6e82f` [browser workflow](verification/bilingual-workflow-eb6e82f.json) | Synthetic local records | Repeat with permissioned, de-identified inputs |
| Scanned-field safeguards | Unsupported amount, VAT, validity date and delivery duration require review | `eb6e82f` [restore and rollback](verification/portal-recovery-eb6e82f.json) | Two post-return drafts in this rehearsal | Measure incorrect fields, abstentions and correction effort on independently checked inputs |
| Identity and access | Disposable Keycloak identity, role checks, tenant isolation and reviewer TOTP | `eb6e82f` [identity and HTTPS checks](verification/portal-identity-eb6e82f.json) | Local test realm and loopback HTTPS | Institutional identity and deployment acceptance |
| Restore and rollback | Restore preserves tested original hashes, reports and access restrictions. Rollback blocks scanned drafting. | `eb6e82f` [recovery rehearsal](verification/portal-recovery-eb6e82f.json) | Disposable data and same-schema rollback | Operational recovery objectives under representative workload |
| Dashboard and accessibility | Capability register and corrected Arabic chart text contrast | `eb6e82f` [dashboard register](verification/dashboard-register-eb6e82f.json) · [contrast evidence](consolidated-candidate-20261212.md#portal-readability-and-arabic-analytics-follow-up) | Tested chart widths and a bounded manual review | Arabic screen-reader financial-cell speech and physical-device acceptance |
| Assigned-case audit | Case-linked audit visibility follows current assignment in the experimental branch | `202ad5a53bc111de538aa7b7dfba98854ed53336` [audit draft and local verification](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/48) | Historical entries without a typed link stay out of the feed. Hosted jobs recorded zero executed steps. | Shared-document mutation authority, historical assignment mapping and revocation during in-flight actions |
| Manual document retry | A concurrent retry preserves the worker’s committed lease and allows it to publish | `35a956b` Windows SQLite integration · `c70ef2f81a72dd2a2575b024a6c99aa0adbd774a` disposable PostgreSQL 16 [draft and reproduction](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/48) | PostgreSQL used deterministic parser output and a model-created schema. Eight hosted jobs stopped before execution. | Shared-source authority and broader revocation interleavings |
| Assignment revocation during comparison | Publication checks the current case assignment under the case lock. An assigned user can start a fresh run after cancellation. | `09cc8eaf88111693a154fc9b63b491b4b832ca37` [SQLite and PostgreSQL regression evidence](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/48) | The rehearsal revoked access after calculation and before publication. | Rapid reassignment and other write routes |
| Session loss during comparison | Publication requires the originating session to remain active. Logout and expiry cancel its publication. | `7cf0b2330f62a982107aaccb860de173a73ae132` [SQLite and disposable PostgreSQL checks](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/48) | Synthetic portal sign-in. The tests end the session after computation and before publication. | External identity-provider logout and other in-flight write routes |
| Access loss during an evidence edit | The edit rechecks case assignment and the originating portal session before saving. A denied edit preserves the pending approval and original case revision. | `cb37a859d427783d8f9b8836d6165e71349f6c84` [SQLite and PostgreSQL regressions](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/48) | The checks cover revocation and local logout between quote preparation and saving. | Upstream identity-provider logout, shared-source governance and other mutation routes |
| Reviewer access loss during approval | The final decision rechecks the reviewer’s assignment and original session. Access loss leaves the approval pending. | `5bef293ef3eb31fc48f8eb73231ee501633348eb` [SQLite and PostgreSQL decision checks](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/48) | Revocation and local logout were exercised after the initial read. Retrying after access restoration produced one audit event. | Upstream identity-provider logout |
| Source replacement or withdrawal during approval | Source changes and approval decisions acquire the same case lock for existing links | `736f2a21dd87af711890327177226346004ef2bd` [four disposable PostgreSQL race checks](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/48) | Both orders were checked for each operation. The test uses synthetic records. | Concurrent creation of source links, filesystem cleanup failures and shared-source authority |
| Human review pilot | Manual and assisted tasks prepared for a timed comparison | [Pilot protocol](quotation-review-pilot.md) | Study prepared, observations pending | Independent answer-key check and recorded sessions with consenting reviewers |

## Open gates and next decision

- **Application integration.** PR #47 is a clean two-commit fast-forward of PR #40’s source branch. Review and authorization are pending before advancing that branch. Main and deployment are separate decisions.
- **Hosted CI.** Across PR #40 and PR #47, 16 jobs recorded zero executed steps. The portal run annotations identify an account payment or spending-limit restriction. Rerun after Actions capacity is available. [PR #40 hosted run](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/49233596173) · [PR #47 hosted run](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/49241896870)
- **Independent quotation evaluation.** Collect 30–50 approved, de-identified quotations, targeting at least ten Arabic-only, and freeze independently checked, page-linked answers. Only synthetic paired runs are available so far. [Evaluation protocol and rehearsal](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/pull/2)
- **Human review pilot.** Obtain the blind reference check and run the timed tasks with four consenting bilingual reviewers. Actual reviewer speed, corrections and errors are pending. [Pilot protocol](quotation-review-pilot.md)
- **Accessibility and deployment acceptance.** Arabic financial-cell speech, physical-device behavior, institutional identity, and deployed TLS remain unverified. [Speech evidence and limitations](consolidated-candidate-20261212.md#arabic-screen-reader-follow-up)

Local results describe the tested revisions and synthetic inputs. Application branches were left at their reviewed heads, and deployment remains deferred.
