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

## Evidence and open gates

- **Local browser verification completed.** The final draft ran the English and Arabic scanned journeys through separate demo reviewer approval and reporting. The local stack used schema `7f0600000001` and was removed afterward. [Exact-revision workflow receipt](verification/bilingual-workflow-eb6e82f.json)
- **Contrast regression completed.** The test reproduced 1.94:1 for the original Arabic desktop chart and measured at least 5.74:1 for the corrected chart at both tested widths. [Baseline and candidate evidence](consolidated-candidate-20261212.md#portal-readability-and-arabic-analytics-follow-up)
- **Hosted checks and review remain open.** Eight hosted jobs on the draft recorded zero executed steps. GitHub returned no review submissions on PR #40 or PR #47 at this review. [Hosted portal run](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/49241896870)
- **External acceptance remains pending.** This includes Arabic screen-reader financial-cell verification, physical-device accessibility, independently checked authorized quotations and the timed human pilot. [Evidence and limitations](consolidated-candidate-20261212.md#arabic-screen-reader-follow-up) · [Pilot protocol](quotation-review-pilot.md)

The immediate review decision is whether to include PR #47’s two commits on the source branch of PR #40. Hosted test execution and engineering review remain separate gates for application integration. The branch comparison was read-only.
