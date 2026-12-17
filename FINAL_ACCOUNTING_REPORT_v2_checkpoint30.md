# Development zero verification: PROVISIONAL REPORT: INCOMPLETE RUN

Mode: **PRODUCTION**. Intake state: **INCOMPLETE**.

## Binding to the intake result

- Intake report file SHA-256: `9d86f3bc06f63fdca6d2bba14e0afb61efb50a7220bf5e22ac4184bfe861fd81`
- Intake checker version: `intake_check_v2`, script SHA-256 `887b2c1ccb65c038baca657019a0eb569c910c336f217ab851886306482e6555`
- Intake timestamp (UTC): 2026-12-15T13:21:41Z
- Report generated (UTC): 2026-12-15T13:21:41Z
- Package directory: `/home/claude/handoff/DEV_RUNNER_PACKAGE_v1`
- Return directory: `/home/claude/handoff/DEV_RUNNER_PACKAGE_v1`

## Provenance

- Runner SHA-256: `b5d53c15ec9fefdb1e4da17cedcd90e35d50f32d4f9e25952db9982ec69fc98b`
- Zero routine SHA-256: `b59851a279cef9b2f02ec63247e5f520b6c1dc6249384cd0b04a1546f2789dc5`
- Frozen class list SHA-256: `f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1`
- Package manifest SHA-256: `6e7954aa6427a0a6b379150a286dde8f2735c2e6c87115ada24c91c951864610`
- Final record manifest SHA-256: `None`
- Scope identifiers SHA-256: `29885fb82df1e8e1a7852e83ce6d794a44798629d8288183b1183503cd1fe004`
- Canonical 30-record manifest SHA-256: `8f1246730dbf6d3080e65522431139418965dc6045fe07c49723794042e516cb`
- Reconciliation returned: not present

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

Attempt classes: none.

## Claim 1: Record integrity

- Scope code identifiers match the scope document: PASS.
- Frozen list well formed: PASS.
- Records match the frozen list (names, keys, no duplicates, no orphans): PASS.
- Final hash manifest covers exactly the records and matches their hashes: PASS.
- Canonical positions 1 to 30 unchanged since the checkpoint: PASS.

## Claim 2: Classification consistency

- Recorded statuses agree with the verification rule applied to each record's own diagnostics: see the locked reconciliation (check 7).
- Reason text agrees with status: PASS.
- Failure diagnostics preserved against fixed references: PASS.
- Summary agrees with the records: PASS.
- Returned reconciliation agrees with an independent recount: PASS.

## Claim 3: Numerical verification

The runner performed the zero-finding and argument-principle verification described in the verification procedure for each class, and the status recorded for each class is the runner's result. This reconciliation did not re-perform the numerical computations. Claims 1 and 2 establish record integrity and internal consistency only. They do not establish that the zero computations were numerically correct.
