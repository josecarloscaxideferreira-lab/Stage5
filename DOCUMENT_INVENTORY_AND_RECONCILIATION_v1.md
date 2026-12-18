# Stage 6 document inventory and reconciliation (v1)

Read-only inventory of the repository at origin/main 666d888 (2026-12-17). Hashes are SHA-256 of the files as committed. Nothing here adopts, signs, freezes or authorises anything.

## 1. Inventory

| File | Bytes | Last commit | Status stated in the document | SHA-256 (first 16) |
|---|---:|---|---|---|
| `PROTOCOL_STAGE6_DRAFT_v4.md` | 11616 | 2026-12-16 | DRAFT, NOT FROZEN | 71da2f34bd55a057 |
| `PROTOCOL_STAGE6_AMENDMENT_v5.md` | 4643 | 2026-12-16 | DRAFT (applies to v4) | 0cea55a48f1035da |
| `PROTOCOL_STAGE6_AMENDMENT_v6.md` | 3006 | 2026-12-16 | DRAFT pending approval (applies to v4 and v5) | 4155d4345181d47c |
| `OBSERVATION_SPEC_CANDIDATE_v1.md` | 4739 | 2026-12-16 | CANDIDATE, NOT FROZEN | 525d6fb6dd12b25b |
| `held_out_observed_v1.py` | 6382 | 2026-12-16 | CANDIDATE implementation; computes no held-out observation | 1c502858f82edddd |
| `TRACK2_VALIDATION_v2.py` | 5786 | 2026-12-16 | validation script | e545b9a051f4357b |
| `TRACK2_VALIDATION_v2_RESULTS.json` | 1264 | 2026-12-16 | all_pass true (reported); candidate sha 1c502858... | 6ab9335269b70f1c |
| `DIVISOR_RECORD_v1.md` | 3314 | 2026-12-16 | recommendation recorded, NOT adopted | b5d945ffd88ccbff |
| `DECISION_LOGIC_ROUTES_v2.md` | 3397 | 2026-12-16 | prepared for director, NOT a decision | 9d3d2e88d74787ee |
| `DIRECTOR_DECISION_RECORD_v1.md` | 8425 | 2026-12-16 | UNSIGNED template; no decisions adopted | 1ae6e5cbb8860b89 |
| `NORMALISATION_DECISION_ITEM_v1.md` | 2207 | 2026-12-14 | decision item | 8e060754f227f900 |
| `DIRECTOR_STATEMENT_NORMALISATION_v1.md` | 793 | 2026-12-14 | statement (13-12-2026) preferring Option 1; not a signed entry, not G2 | 17982f5d640dc1ee |
| `predict_stage6_cnt_v1.py` | 3251 | 2026-12-14 | Stage 5-specific cnt predictor (20 characters, modulus 1155) | 643421c8de7a0d52 |
| `CALIBRATION_CONSTANTS_SCRIPT_v1.5.py` | 19966 | 2026-12-13 | accepted? NO: acceptance entry unsigned | f5c55cbd6e204326 |
| `STAGE6_CALIBRATION_ADDENDUM_v1.4_FOR_COUNTERSIGNATURE.md` | 30275 | 2026-12-13 | revision 8, NOT countersigned | bddb315f6ad72803 |
| `dev_obs.json` | 30087 | 2026-12-13 | development observations (historical use, not blind) | 63642417f92b5bbd |

All seven documents named as missing earlier (protocol, observation spec, held-out implementation, divisor record, decision routes, director decision record, Track 2 results) are present in the current tree. They were absent from my first clone, which predates their 16 December commits.

## 2. Reconciliation findings

- **Decisions are all unsigned.** `DIRECTOR_DECISION_RECORD_v1.md` states: no decisions adopted, no acceptances recorded, G1 not done, G2 not authorised. Its six scientific decisions are divisor, multiplier/delta_abs, d_min, joint-threshold rule, zero-variance handling and sequencing. Normalisation is not among them; it is tracked by `NORMALISATION_DECISION_ITEM_v1.md` and the 13-12-2026 statement.
- **Normalisation is consistent with the protocol text.** Protocol v4 sections 3 and 4 define O and M_F, M_D, T with cnt_d(x) throughout, which is Option 1. The Stage 5 frozen predictor used li differences; that is the discrepancy the decision item resolves. The formal signed entry is still outstanding.
- **Protocol version chain is all draft.** DRAFT, v2, v3, v4 are full drafts; v5 amends v4; v6 amends v4 and v5 and is "DRAFT pending approval". v6 section 6 says counts above height 145 are not verified by check C0 until C0 is extended to 150.09, and that the held-out run begins only after v6 is approved.
- **Observation implementation is candidate only.** `held_out_observed_v1.py` computes no held-out observation. Its constants point to absolute sandbox paths (`/home/claude/Stage5/...`). The observation spec v1 lists items the research owner must confirm before freezing. Track 2 validation v2 reports all checks pass.
- **No general-conductor Stage 6 predictor exists in the repo.** `predict_stage6_cnt_v1.py` is Stage 5-specific (20 characters, modulus 1155, `zeros5/` files). A candidate that reads the development verification records, truncates at H_eff, starts tail integrals at H_eff and uses cnt_d must be written, reviewed and hashed before any development prediction.
- **Execution environment specification v1.1 is not satisfied by the Phase 1 run.** The spec (found inside `G1_PACKAGE_REVIEW_v7.tar`, not loose in the tree) requires: settings fingerprint 8ed588c2f417...; an environment record; a 13|6 self-test at H = 150 with exact match; the runner `checkpointed_record.checkpointed_record()`; and `settings_sha256` on every development record. The Phase 1 records were produced with DEV_RUNNER_PACKAGE_v1 under DEV_ZERO_AUTHORISATION_SCOPE_v3: 0 of 247 records carry `settings_sha256`, no environment record or self-test was produced, and the spec's runner code (`heldout_pipeline_v2.py`, `checkpointed_record`) is in neither the repo nor its archives, so the fingerprint cannot be recomputed here. The reference environment (Python 3.12.3, numpy 2.5.4, scipy 1.18.1, glibc 2.39) matches the sandbox that produced the Phase 1 records. Whether the Phase 1 run is "the development run" of the spec, or a separate scoped zero verification, is for the director to rule.
- **G2 scope.** Template v9 line 42 says development predictions P_D and P_F are produced only under G2, from development classes alone. The director record's Gate 3 words G2 as the director's written authorisation for development verification of the 247 classes with the fingerprint above. The relation between that wording and the scoped zero-verification authorisation (scope v3, signature line blank in the repo copy) should be stated explicitly in the G2 text.
- **Held-out pool state.** The routes document states that held-out verification records already exist (245 VERIFIED, 23 NOT VERIFIED). Held-out observations and predictions have not been produced. "Untouched" is therefore accurate for observations and predictions, not for zero verification.
- **Calibration acceptances are unsigned.** Verifier v1.9, script v1.5, G1 tools v7, the negative-control suites and the anchor reproducibility option all await director entries; candidate v7 is not freezable and v8 is to be built after criteria v1.3.

## 3. What I verified myself
Hashes above; dev_obs.json matches the SHA-256 stated in the observation spec (63642417f92b5bbd...); the development pool counts (479 records, 247 classes, 15 real, 232 pairs) match the class list and Track 2 check M2; the count-normalised predictor reproduces the stored Stage 5 values (see NORMALISATION_VERIFICATION_NOTE_v1.md). I did not re-run Track 2 validation, the calibration harness or the G1 verifier tests.

