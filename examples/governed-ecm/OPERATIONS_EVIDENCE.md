# Local workload and recovery rehearsal

On 7 December 2026, one local Python 3.12 client processed **30 synthetic quotations** in SQLite. The runner reused two small Arabic and English fixtures with unique references. Fifteen contained competing totals. The simulated reviewer selected a valid source line for each ambiguous quotation. The service published 30 records and returned 30 matching source hashes. All 30 out-of-workspace access checks returned no result.

## Observed operation timings

| Operation | Samples | Median | p95 |
| --- | ---: | ---: | ---: |
| Intake | 30 | 0.246 ms | 0.457 ms |
| Approval transaction | 30 | 0.245 ms | 0.427 ms |
| Authorized search | 30 | 0.178 ms | 0.338 ms |

These are wall-clock measurements from one local run. Approval timing covers the code path and excludes human review. Search used a known quotation reference. The dataset grew throughout the run. The test did not exercise concurrent load, network services, OCR, or an enterprise identity provider. It measures implementation behavior on this workload and cannot establish production capacity or savings.

## Recovery checkpoint

The runner took a consistent SQLite backup after 30 publications and the intake of one pending replacement. It then approved the replacement in the live database. The runner restored from the backup into a separate file and verified that:

- all 30 checkpoint publications, citations and source hashes matched
- all 61 checkpoint audit events were retained
- the replacement was pending at the restored revision, and the later approval was excluded
- the database passed its integrity check and outside-workspace search still returned no results

The **49,152-byte** backup took **0.797 ms**. Restoring to verified state took **17.077 ms**, including opening the restored database, checking integrity, comparing checkpoint citations and audit events, and testing access scope. This is a single-host, same-filesystem exercise. A customer recovery objective requires agreed targets and a rehearsal in the approved deployment environment.

## Reproduce

```bash
python3 examples/governed-ecm/operations_rehearsal.py
```

The [recorded run](operations-evidence.json) preserves local measurements. CI reruns the workload and verifies recovery invariants. Wall-clock timings can vary across runs.
