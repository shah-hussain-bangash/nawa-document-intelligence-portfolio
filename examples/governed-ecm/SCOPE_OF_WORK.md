# Sample scope of work

**Engagement:** Governed supplier quotation pilot for one procurement workspace.

**Outcome:** Evaluate whether source-linked extraction and controlled publication can reduce quotation handling effort while preserving independent review and traceable access decisions.

## Discovery questions

- Which quotation layouts, languages and mandatory fields drive current review effort?
- Who can submit, review, publish, search and administer each workspace?
- Which system owns document versions, grants, retention and records policies?
- What are the baseline handling time, correction frequency, case volume, and acceptable thresholds for wrong or missing financial values?
- Which approved test environment, identity provider and document samples are available? Who can accept the results?

## Delivery and effort

Effort shown is illustrative **person-days**, subject to discovery. It is an implementation estimate for a pilot with one workspace and one identity integration.

| Phase and deliverable | Architect | Engineer | QA | Total |
| --- | ---: | ---: | ---: | ---: |
| Discovery and agreed baseline | 2–3 | 0 | 0 | 2–3 |
| Solution design, access model and acceptance plan | 2–3 | 1–2 | 0–1 | 3–6 |
| Build intake, approval, publication, search and one identity mapping | 1–2 | 5–8 | 1–2 | 7–12 |
| Execute acceptance, review measures and resolve findings | 1–2 | 1–2 | 3–5 | 5–9 |
| Handover, runbook and pilot recommendation | 1–2 | 1–2 | 1–2 | 3–6 |
| **Total before contingency** | **7–12** | **8–14** | **5–10** | **20–36** |

Review an illustrative **15% effort contingency** during discovery for inconsistent samples or identity mapping changes. At these ranges that adds approximately 3–6 person-days, producing **23–42 person-days** for planning. Commercial pricing depends on agreed role rates, tax, and hosting or licensing costs. The owner supplies those inputs before a proposal is issued.

## Assumptions, dependencies and exclusions

- The customer provides an approved environment, a decision maker, a separate reviewer, and a representative set of de-identified Arabic and English documents with verified reference values.
- One identity integration is in scope. Connector credentials, infrastructure and permissions depend on the customer's named owners.
- The pilot excludes organization-wide rollout, historical migration, commercial OpenText xECM implementation, SAP/Oracle integration, production SLAs, and legal or compliance certification.
- If sample access, identity mapping, or reviewer availability slips, revise delivery dates and estimate with the sponsor.

## Acceptance and value measurement

1. Authorized users can retrieve approved content with a citation that resolves to the accepted source revision. Unpublished, revoked, and out-of-scope access cases return no protected content.
2. The independent reviewer can inspect conflicts and bind a decision to the source revision. Stale approval attempts fail and the audit export identifies the actor, revision and outcome.
3. Stakeholders sign off the pilot evaluation. Compare representative baseline and assisted cases using sample counts, median handling time, corrections, wrong or missing fields, reviewer overrides and cost per completed case. Agree success thresholds before the run.
4. Deliver the design, operating runbook, known limitations and a rollout recommendation. Acceptance is recorded by the named customer sponsor.
