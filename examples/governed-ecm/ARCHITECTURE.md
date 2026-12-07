# Architecture and decisions

## Workflow

```mermaid
flowchart LR
    A["Quotation intake"] --> B["Versioned pending record"]
    B --> C["Independent review"]
    C --> D["Workspace publication"]
    D --> E["Cited search"]
```

The submitter supplies a UTF-8 quotation in the supported field layout. Intake records supplier, reference, original source bytes as decoded UTF-8 text, source hash, uploader and monotonic revision in the workspace. Arabic and English labels are recognized. Accepted amounts are normalized using decimal arithmetic. Conflicting totals require explicit selection of a source line.

## Boundaries and decisions

| Decision | Implemented behavior and rationale |
| --- | --- |
| Scope before retrieval | The application selects the workspace from a fixed demo actor mapping. Search retrieves only published rows for that workspace before applying its literal match. This keeps filtering close to the data. A production adapter must resolve roles and workspace grants from verified identity. |
| Bind approval to source | The reviewer submits the version and its source hash. The service checks reviewer role, latest pending status, and matching hash before applying the approval. This prevents an earlier view from authorizing later content. |
| Keep evidence and application state together | SQLite transactions serialize state changes. Publication, supersession, and audit events commit together. A partial unique index limits each reference to one publication. A pending replacement leaves the current publication searchable. |
| Constrain retrieval | Buyers get the accepted source line, reference, supplier, version and hash. Rejected candidate lines and unpublished originals stay outside buyer results. Reviewers can inspect the input separately. |
| Preserve event history | The example records actor, event, time, source hash and review reason. SQLite triggers block routine update and deletion of audit rows. Database administrators still control the file and schema. |

## Target deployment design

| Area | Proposed customer design |
| --- | --- |
| Identity and authorization | Authenticate through the customer's OIDC provider. Map verified principals to tenant, workspace and role. Apply scope during storage, search, retrieval, exports and audit access. Confirm with explicit grant, denial and revoked-access scenarios. |
| Storage and retention | Store originals in access-scoped object storage and versions, workflow state and grants in a managed relational database. Agree retention, legal holds, deletion propagation and audit export with the records owner. |
| Ingestion and connectors | Use an asynchronous OCR worker for scanned files. Gate integration with the customer's ECM or ERP behind a contract specifying version identifiers, permissions, retries and execution receipts. |
| Search and generation | Index only eligible publications. Filter by access grants before retrieval and recheck the authorization and publication version before serving citations. Evaluate unsupported answers and permission changes before enabling generation. |
| Availability and recovery | Size from peak intake rate, page counts, processing duration, retrieval demand and retention assumptions. Agree recovery time and recovery point objectives with the customer. Rehearse backup restore and validate version, approval, and audit integrity before acceptance. |
| Release and operations | Separate development, staging and production. Track queue age, failed extraction, reviewer overrides and time-to-publication. Agree rollback thresholds and retention for logs and traces. |

The deployment design describes options for discovery and validation. The measured demo scope is a local SQLite process running deterministic extraction and lexical search on synthetic records.
