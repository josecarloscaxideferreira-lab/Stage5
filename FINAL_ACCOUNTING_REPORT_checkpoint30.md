# Development zero verification: final accounting report

Intake state: **INCOMPLETE**. Intake script SHA-256: `07f6d4a0e5b23b2aa76be2322abcd3cdd1261f4ac469df1e08e1ce0af0a2aca6`.

## Accounting

| Item | Count |
|---|---:|
| Frozen-list classes | 247 |
| Records present | 30 |
| VERIFIED | 28 |
| NOT VERIFIED | 2 |
| Pending | 217 |

### NOT VERIFIED classes (original diagnostics preserved)

- `1155|1.1.1.5`: lowest zero 0.066217; argument count 220.0; included zeros 221; reason: chi count does not match included zeros; lowest zero at or below 0.1
- `1155|1.1.2.5`: lowest zero 0.036474; argument count 220.0; included zeros 221; reason: chi count does not match included zeros; lowest zero at or below 0.1

### Incomplete attempts (not verification outcomes)

Attempt classes: none. Still pending: none.

## Claim 1: Record integrity

- Scope code identifiers match the scope document: PASS.
- Frozen list well formed: PASS.
- Records match the frozen list (names, keys, no duplicates, no orphans): PASS.
- Final hash manifest covers exactly the records and matches their hashes: PASS.
- Canonical positions 1 to 30 unchanged since the checkpoint: PASS.

## Claim 2: Classification consistency

- Recorded statuses agree with the verification rule applied to each record's own diagnostics: see reconciliation v4 (check 7).
- Reason text agrees with status: PASS.
- Failure diagnostics preserved against fixed references: PASS.
- Summary agrees with the records: PASS.
- Returned reconciliation agrees with an independent recount: PASS.

## Claim 3: Numerical verification

The runner performed the zero-finding and argument-principle verification described in the verification procedure for each class, and the status recorded for each class is the runner's result. This reconciliation did not re-perform the numerical computations. Claims 1 and 2 establish record integrity and internal consistency only. They do not establish that the zero computations were numerically correct.
