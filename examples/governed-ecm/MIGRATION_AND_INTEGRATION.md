# Content migration and integration design

## Demonstrated migration

The runner maps synthetic legacy quotation records into a fresh, local NAWA staging workspace. Its dry run reads a small in-process manifest and reports the mapping. Its staging mode checks all records before opening a temporary database. It then checks each staged reference, source hash, review status and buyer visibility before exposing the database at a new path.

| Acceptance case | Observed result |
| --- | --- |
| English and Arabic records plus one exact replay | Three input records mapped to two distinct target records. One replay was skipped. |
| Staging and publication | Two drafts were staged with their original SHA-256 values. Neither was visible to buyer search. The normal reviewer workflow is required for publication. |
| Manifest mismatch | An unrecognized workspace, changed checksum, conflicting legacy ID, duplicate target reference or missing supplier was rejected at preflight. |
| Interrupted staging | A simulated failure after the first write left no database at the requested target path. An existing target path is protected from overwrite. |

Run from the repository root on a filesystem that supports hard links:

```bash
python3 examples/governed-ecm/migration_rehearsal.py
python3 examples/governed-ecm/migration_rehearsal.py --stage ./synthetic-ecm-staging.sqlite
python3 -m unittest discover -s examples/governed-ecm -v
```

The staging command requires a fresh filename and a writable parent directory. The resulting file is a local, synthetic staging artifact. The rehearsal covers a single workspace and passes input bytes directly to the implementation. It does not establish vendor connector behavior, legacy permissions parity, record retention compliance or production cutover readiness.

## Proposed integration contract

| Source field | Target and control |
| --- | --- |
| Source system, object ID, and version ID | Persist the external identity and source version in an integration ledger. Use them as the replay key. Reject the same key with different content or access metadata. |
| Binary content, media type, and checksum | Store the original in a private location and record its verified SHA-256. Quarantine invalid or unsupported media before indexing. |
| Quotation reference, supplier and detected language | Map to versioned procurement metadata. Require verified values and send missing, conflicting or uncertain fields to review. |
| Legacy workspace and role grants | Resolve source principals against approved identity mappings to target workspace and role. Quarantine unresolved grants. Validate representative allowed, denied and revoked-access cases before cutover. |
| Source retention class and legal hold | Map with the records owner. Reconcile inherited retention and hold rules before enabling any lifecycle action. |
| Import status and receipt | Record pending, rejected or reconciled state, source identity, target revision, checksum and attempt correlation ID. Check authoritative receipt status before retrying an uncertain outcome. |

## Sample RFP response

**Requirement.** Migrate bilingual supplier quotations with traceable versions, preserved access rules and independently approved publication.

**Proposed approach.** Inventory source volumes, object versions, grants and document types. Agree a field and permission mapping with the content and identity owners. Run a read-only dry run before staging. Reconcile source and target counts, checksums and representative principal access before approving a limited wave. Keep the current system authoritative until stakeholders sign off. Rehearse rollback to the agreed checkpoint and determine how records created after the checkpoint will be reconciled.

**Delivery risks.** Legacy permission inheritance, missing source metadata, multiple identifiers for one business object, unreadable scans, unsupported record classes and unknown extraction quality. The discovery workshop should confirm the source inventory, expected growth, approved staging, change windows, accountable owners and access to independent labels.

**Acceptance evidence.** Dry-run exception register, source and target inventory reconciliation, representative access parity tests, sampled checksum verification, proof of independent publication review, signed cutover and rollback decisions, and agreed target thresholds for performance and record integrity.

This response illustrates a proposed engagement. Effort assumptions, dependencies and exclusions are in the [sample scope of work](SCOPE_OF_WORK.md). No customer proposal or OpenText engagement was performed.
