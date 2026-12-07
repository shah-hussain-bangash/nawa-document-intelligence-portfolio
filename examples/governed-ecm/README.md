# Governed Enterprise Content Management

This vendor-neutral NAWA reference implementation follows a supplier quotation from intake to controlled publication. It uses synthetic Arabic and English text files and runs locally with Python 3.11 or later. The demo uses simulated identities and SQLite. Approved search results return source excerpts with line, revision and SHA-256 references.

## Run and verify

From the repository root:

```bash
python3 examples/governed-ecm/demo.py
python3 -m unittest discover -s examples/governed-ecm -v
```

The script runs in a temporary workspace and exercises two quotations.

| Scenario | Observed behavior |
| --- | --- |
| Arabic quotation with two conflicting totals | The draft stays out of buyer search. The submitter cannot approve it. An independent reviewer must select a valid source line. |
| Approved publication | A buyer retrieves the accepted source line, quotation revision and source hash. A buyer outside the workspace receives an empty result. |
| New version | The current publication remains visible while a replacement is pending. An obsolete or hash-mismatched draft cannot be approved. Approval switches the publication atomically. |
| English quotation with one total | The same independent review publishes the source-linked amount. |
| Replay and audit | Replaying identical data returns the original version. Audit records preserve submission, publication and supersession. SQLite triggers reject row updates and deletes through DML. |

The test suite covers six workflow scenarios and five migration scenarios on synthetic input. It does not measure field accuracy on real quotations, end-user adoption or financial value. See [Architecture and decisions](ARCHITECTURE.md) for the control boundaries and [Sample scope of work](SCOPE_OF_WORK.md) for the customer engagement design.

[Local workload and recovery evidence](OPERATIONS_EVIDENCE.md) records the 30-document synthetic batch, timing breakdown and backup checkpoint validation.

[Content migration and integration design](MIGRATION_AND_INTEGRATION.md) covers the staged migration rehearsal, a proposed integration contract and a sample RFP response.

This example shares the portfolio's source-evidence and human-review approach. It is separate from the hosted NAWA portal. It uses deterministic text field parsing and literal retrieval. OCR, semantic retrieval, external identity and commercial ECM connectors are proposed integration work.
