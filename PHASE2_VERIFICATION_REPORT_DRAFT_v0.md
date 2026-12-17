# Stage 6 — Development zero verification: Phase 2 report (DRAFT v0)

Status: draft for director review. Read-only analysis of the 247 development records in `RECORDS_DEV_ZERO_SANDBOX_CHECKPOINT_10.tar.gz`. No record was modified, reclassified or re-run for this report. No observed values, predictions, Δ or calibration constants were computed. Descriptive statistics only; the p-values below are exploratory, uncorrected, and not part of any frozen criterion.

## 1. Headline

- Classes processed: 247 of 247 (frozen-list positions 1–247, contiguous, no orphans or filename mismatches).
- VERIFIED: 235. NOT VERIFIED: 12.
- The status rule was not changed at any point, including the 0.1 lower contour boundary.

## 2. Breakdowns (classes done, NOT VERIFIED)

| Conductor | Classes | NOT VERIFIED |
|---:|---:|---:|
| 3 | 1 | 0 |
| 5 | 2 | 0 |
| 7 | 3 | 0 |
| 11 | 5 | 0 |
| 15 | 2 | 0 |
| 21 | 3 | 0 |
| 33 | 5 | 0 |
| 35 | 8 | 0 |
| 55 | 14 | 0 |
| 77 | 23 | 0 |
| 105 | 8 | 0 |
| 165 | 14 | 1 |
| 231 | 23 | 2 |
| 385 | 68 | 4 |
| 1155 | 68 | 5 |

| Parity | Classes | NOT VERIFIED |
|---|---:|---:|
| odd | 124 | 8 |
| even | 123 | 4 |

| Character | Classes | NOT VERIFIED |
|---|---:|---:|
| real | 15 | 0 |
| non-real | 232 | 12 |

Exploratory Fisher exact tests (uncorrected, descriptive only): odd vs even parity p = 0.376; real vs non-real p = 1.000; conductor 1155 vs all others p = 0.320.

## 3. The 12 NOT VERIFIED classes

Per side: included = zeros in (0, H_eff]; low = zeros at or below 0.1; residual = included − low − contour count (0 means the finder's list agrees with the argument-principle count once zeros below the contour floor are set aside).

| Pos | Class | Cond. | Parity | Lowest zero | Reason (as recorded) | χ: incl / low / count / res / steps / max phase | conj: incl / low / count / res / steps / max phase |
|---:|---|---:|---|---:|---|---|---|
| 13 | `1155|1.1.1.5` | 1155 | even | 0.066217 | chi count does not match included zeros; lowest zero at or below 0.1 | 221 / 1 / 220 / +0 / [0.02, 0.01] / 0.2846 | 219 / 0 / 219 / +0 / [0.02] / 0.1195 |
| 22 | `1155|1.1.2.5` | 1155 | odd | 0.036474 | chi count does not match included zeros; lowest zero at or below 0.1 | 221 / 1 / 220 / +0 / [0.02] / 0.2943 | 219 / 0 / 219 / +0 / [0.02, 0.01] / 0.3922 |
| 42 | `1155|1.1.4.7` | 1155 | odd | 0.056213 | chi count does not match included zeros; lowest zero at or below 0.1 | 221 / 1 / 220 / +0 / [0.02] / 0.4123 | 219 / 0 / 219 / +0 / [0.02, 0.01] / 0.3383 |
| 44 | `1155|1.1.4.9` | 1155 | odd | 0.091281 | conj phase 0.521 >= 0.5 at minimum step 0.005; lowest zero at or below 0.1 | 220 / 0 / 220 / +0 / [0.02] / 0.1161 | 221 / 1 / 220 / +0 / [0.02, 0.01, 0.005] / 0.5211 |
| 47 | `1155|1.1.5.3` | 1155 | even | 0.04589 | chi count does not match included zeros; conj count does not match included zeros; lowest zero at or below 0.1 | 219 / 0 / 220 / -1 / [0.02] / 0.1256 | 220 / 1 / 219 / +0 / [0.02] / 0.3565 |
| 91 | `165|1.1.8` | 165 | even | 0.954826 | conj count does not match included zeros | 174 / 0 / 174 / +0 / [0.02] / 0.0994 | 172 / 0 / 173 / -1 / [0.02] / 0.0997 |
| 103 | `231|1.1.3` | 231 | odd | 0.3484 | chi count does not match included zeros | 181 / 0 / 182 / -1 / [0.02] / 0.1098 | 182 / 0 / 182 / +0 / [0.02] / 0.1042 |
| 121 | `231|1.3.3` | 231 | odd | 0.033234 | chi count does not match included zeros; lowest zero at or below 0.1 | 183 / 1 / 182 / +0 / [0.02] / 0.2849 | 181 / 0 / 181 / +0 / [0.02] / 0.15 |
| 149 | `385|1.2.4` | 385 | odd | 0.081902 | conj count does not match included zeros; lowest zero at or below 0.1 | 193 / 0 / 193 / +0 / [0.02] / 0.1194 | 195 / 1 / 194 / +0 / [0.02, 0.01] / 0.4957 |
| 169 | `385|1.4.6` | 385 | odd | 0.067826 | conj count does not match included zeros; lowest zero at or below 0.1 | 193 / 0 / 193 / +0 / [0.02] / 0.1311 | 195 / 1 / 194 / +0 / [0.02, 0.01] / 0.2917 |
| 178 | `385|1.5.6` | 385 | even | 0.084219 | chi count does not match included zeros; lowest zero at or below 0.1 | 194 / 1 / 193 / +0 / [0.02, 0.01, 0.005] / 0.3071 | 193 / 0 / 193 / +0 / [0.02] / 0.1128 |
| 191 | `385|2.2.1` | 385 | odd | 0.044508 | chi count does not match included zeros; lowest zero at or below 0.1 | 195 / 1 / 194 / +0 / [0.02] / 0.3408 | 194 / 0 / 194 / +0 / [0.02] / 0.1341 |

Classification from the stored data (descriptive):
- **Discrepancy fully explained by zeros below the 0.1 contour floor (9 classes):** 13, 22, 42, 44, 121, 149, 169, 178, 191. For these, every side has residual 0.
- **At least one side with an unexplained excess (3 classes):** 47, 91, 103. In each, the contour counts one more zero than the finder returned on one side (position 47 χ, position 91 conjugate, position 103 χ). Their contour counts are exact integers with phase increments of 0.10–0.13, but each passed on a single step (0.02), so stability across steps is untested. Cause not diagnosed.
- Position 44 additionally fails the phase criterion: conjugate max phase 0.5211 ≥ 0.5 at the minimum step 0.005.

## 4. Lowest-zero distribution

| Lowest zero (t) | Classes | NOT VERIFIED |
|---|---:|---:|
| (0, 0.1] | 10 | 10 |
| (0.1, 0.15] | 8 | 0 |
| (0.15, 0.2] | 9 | 0 |
| (0.2, 0.5] | 54 | 1 |
| (0.5, 1.0] | 83 | 1 |
| (1.0, ∞] | 83 | 0 |

Classes with the lowest zero between 0.1 and 0.2 (closest to the contour floor, all above it):

| Lowest zero | Class | Status |
|---:|---|---|
| 0.111507 | `1155|1.1.3.5` | VERIFIED |
| 0.115507 | `385|1.5.7` | VERIFIED |
| 0.118493 | `1155|1.2.2.2` | VERIFIED |
| 0.123966 | `385|2.1.6` | VERIFIED |
| 0.132047 | `55|1.6` | VERIFIED |
| 0.14097 | `105|1.2.2` | VERIFIED |
| 0.143046 | `385|2.2.2` | VERIFIED |
| 0.146636 | `1155|1.2.2.7` | VERIFIED |
| 0.153895 | `1155|1.1.5.2` | VERIFIED |
| 0.154331 | `385|2.3.4` | VERIFIED |
| 0.158794 | `1155|1.1.3.2` | VERIFIED |
| 0.166522 | `1155|1.2.2.6` | VERIFIED |
| 0.172311 | `77|1.2` | VERIFIED |
| 0.181855 | `1155|1.1.3.8` | VERIFIED |
| 0.183674 | `1155|1.1.5.8` | VERIFIED |
| 0.196122 | `1155|1.1.1.4` | VERIFIED |
| 0.19961 | `231|1.2.4` | VERIFIED |

The two classes that could not finish within a 300 s call, positions 31 and 44, both have their lowest zero within 0.012 of the floor (0.1115 and 0.0913) and both needed the finest step (0.005) on the conjugate side. This is an observation, not a tested explanation. More generally, all four sides that needed the finest step (0.005) belong to classes whose lowest zero lies within 0.016 of the floor: `385|1.5.6` (0.0842), `1155|1.1.4.9` (0.0913), `1155|1.1.3.5` (0.1115) and `385|1.5.7` (0.1155). Among the 17 classes with a lowest zero between 0.1 and 0.2, none failed. Proximity of a zero to the contour's bottom edge is therefore associated with finer steps and with failure, but no test has isolated it as the cause.

## 5. Contour step used on the final attempt (per side)

| Final step | VERIFIED sides | NOT VERIFIED sides |
|---:|---:|---:|
| 0.02 | 423 | 17 |
| 0.01 | 45 | 5 |
| 0.005 | 2 | 2 |

## 6. Readiness arithmetic for calibration (conditional)

The calibration script's stated rules (≥198 of 247 eligible; every conductor represented; ≥1 eligible real; ≥1 eligible non-real) are checked here under the assumption that "eligible" means VERIFIED. I did not confirm the script's own definition of eligibility, so this is arithmetic only: VERIFIED classes = 235 (≥198: yes); conductors with at least one VERIFIED class = 15 of 15; VERIFIED real = 15; VERIFIED non-real = 220.

## 7. Limitations and open items

- Matching an argument-principle count is necessary but not sufficient for zero completeness. The region 0 < t < 0.1 lies outside the contour, so zeros there cannot be certified by this construction, and every class with a zero below 0.1 is NOT VERIFIED by rule.
- Three classes have an unexplained count excess on one side (section 3). Resolving this needs new computation (e.g. finer-step recounts or an independent zero search), which I have not run and which needs your authorisation.
- Records 20–29 were regenerated in the sandbox and have not been diffed against your originals. Records from position 32 on, including positions 31 and 44, were produced through `dev_parallel.work` (and positions 31 and 44 through the validated staged driver; see `STAGED_RUN_PROVENANCE.json`), so they lack `elapsed_s`. 30 of 247 records carry `elapsed_s`.
- The v3 authorisation scope still has a blank signature line in the repo copy. The 11 preliminary records decision, normalisation convention, route selection, D3 threshold and the calibration addendum remain open.
- Descriptive tallies describe this population only. They are not a rate estimate for any other population.

