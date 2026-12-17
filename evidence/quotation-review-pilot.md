# Manual versus NAWA-assisted quotation review

**Status on 7 December 2026:** Planned. There are no participant observations.

The pilot compares source-only review with the same task assisted by the NAWA draft and comparison view. Recruit four or more consenting reviewers with relevant procurement or finance experience and the language skills needed for their assigned documents. A separate bilingual labeler prepares source-page and field keys, and a second reviewer adjudicates any disagreement before NAWA output is shown. Obtain the document owner's permission and a private environment before using real quotations. Synthetic documents can be used for a bounded usability pilot.

Each participant completes one matched case per condition. Balance the order and pack assignments. Both conditions use the same six fields, source-verification requirements, and 12-minute limit. Record completion, active time, elapsed time, first and final values, corrections, final errors, material errors missed, abstentions, and correct source checks. Score final outcomes against the frozen answer key and keep participant identities and consent records private.

The prespecified acceptance thresholds are at least four completed pairs, a median paired active-time reduction of at least 15%, no increase in final or missed material errors in the assisted arm, zero unsupported financial confirmations in that arm, and at least 90% correct assisted source checks. Keep incomplete work visible and report counts, medians, and denominators. The result would inform a larger evaluation.

The [real-document cohort protocol](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/pull/2) tracks the separate approved corpus and first-pass evaluation. The [application study handoff](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/codex/nawa-flagship-bilingual-evidence/portal/evals/QUOTATION-REVIEW-STUDY.md) requires repository access.

## Independent reproduction and performance check

**Status.** Prepared for independent review. Reviewer observations and new performance measurements are pending.

1. Ask a reviewer who has not worked on the selected change to run the README walkthrough at a pinned commit using the bundled synthetic quotations. Record their setup time, blocked steps, and whether they reached the source-page evidence and final comparison.
2. Ask the reviewer to compare a small English and Arabic holdout against a separately prepared source-page answer key. Keep tuning cases out of the holdout. Record exact matches, source-supported values, abstentions and material errors separately by language and document type.
3. Run the same batch on a named environment. Record the tested commit, runtime and model where applicable, hardware, document and page count, cold or warm state, and concurrency. Time each document from accepted upload to comparison-ready results. Report successful and failed counts and median and p95 latency with the sample size.
4. Report measured provider cost per document only where actual usage and billing data are available. Record local inference separately and label unmeasured costs. Keep the reviewer feedback and timing records private until the owner approves publication.
5. Publish an aggregate results table and list the changes made in response to the independent review. Link the [existing bilingual quotation evaluation](bilingual-quotation-evaluation.md) as the current benchmark reference.
