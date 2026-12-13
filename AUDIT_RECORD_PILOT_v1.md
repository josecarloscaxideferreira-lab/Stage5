# AUDIT RECORD: PILOT EVIDENCE AND THE CROSS-ZERO DERIVATION (version 1)

Status. Audit of indicative pilot evidence (modulus 1155, Stage 5 frozen inputs). Not Stage 6 evidence, not a criterion, not a decision. Predictions for Stage 6 remain locked. Conductor 35 not used.

## A. Reproduction of the pilot output (requirement 1)
The unchanged script diagnostics/pilot_cross_terms_1155.py was rerun in a scratch copy with its inputs (frozen predictions, observed values, zero files, prime table) and with the stored output deleted beforehand, so that a result could only count if written. Exit status 0. A fresh output was written. All 20 records match the stored file with maximum absolute difference 0.0 in cross_share, diag_error and full_error. SHA-256 of the regenerated output equals that of the stored file, 73a0ca97cce3192b8668abd5dc8a26c3f11c087bc33198f557e974d8a0c17dfd. The script's own summary (median cross share +0.94 percent; diagonal error median +1.20 percent; full error range -1.211 to +1.366 percent) matches the protocol draft.

Disclosure. An earlier attempt reported zero difference, but that comparison was invalid: the script had failed on a missing data directory before writing, so the scratch copy still held the stored file. That attempt is withdrawn and is not counted as reproduction. The result above is the valid one.

Input hashes: PILOT_INPUT_MANIFEST.sha256 (predictions, observed values, primes, script, 20 zero files, pinned output). The prime table is 39 MB and is referenced by hash only.

## B. Identities (requirement 1)
- Delta = e_D^2 - e_F^2 = 2 u m holds on the pilot to maximum error 2.2e-19.
- With e_D = u + e_F, the exact identity is Delta = u^2 + 2 u e_F. Hence E[Delta] = E[u^2] + 2 E[u e_F] = E[u^2] (1 + 2 b), where b = E[u e_F] / E[u^2] is the through-origin slope of e_F on u. On the deduplicated pilot the two sides agree to nine decimal places.
- The exact cross term u = log(P_F / P_D) is computed from the pilot as log(1 + diag_error) - log(1 + full_error). The share is a close proxy: correlation 0.9996, RMS difference 0.00196.

## C. Regression: intercept and conjugate-pair weighting (requirement 2)
- Intercept. Pooled slopes with and without an intercept agree to within the standard error. The earlier reported slope of 1.04 used relative diagonal error regressed on cross share. That is not the protocol test and is superseded.
- Conjugate pairs. Conductors 5 and 35 each carry two records that are identical in every quantity, consistent with a conjugate pair under the correct convention. The pilot therefore has 18 distinct classes, as the Stage 5 summary states. The raw 20-record analysis double-counts those two classes. The deduplicated analysis is the one comparable to the frozen equal-class-weight rule.

## D. Pooled and within-conductor slopes (requirement 3)
Protocol-consistent test: regress e_F on u. F-correct predicts slope 0; D-correct predicts slope -1, because e_F = -u + eps when D is exact.

| Analysis | Slope of e_F on u (through origin) | Standard error | Slope with intercept | Standard error |
|---|---|---|---|---|
| Raw 20 records | -0.0276 | 0.0224 | -0.0280 | 0.0258 |
| Deduplicated 18 classes | -0.0291 | 0.0230 | -0.0305 | 0.0269 |
| Within conductor (8 distinct pairs, two-point centring) | -0.0173 | 0.0412 | not applicable | not applicable |

The deduplicated pooled and within-conductor slopes lie near 0 and far from -1, which is the pattern of F-correct rather than D-correct. Standard errors are computed from residuals under homoscedasticity and are rough at this sample size. These are indicative results on 18 classes and are not a test.

Conductor sign votes. On the deduplicated classes, all 10 conductors have positive mean Delta. Conductors in the pilot are not the frozen eight strata, so this is descriptive only.

Within-conductor invariance [Proved]. A conductor-level constant added to P_D changes u by a constant within the conductor, and changes e_D by the same constant with the opposite sign. e_F is unchanged. Centred variables are therefore invariant. Pooled regressions need conductor fixed effects.

## E. Scalar r and frozen definitions (requirement 4)
The frozen comparison weights each VERIFIED canonical class equally (D1), uses log residuals e_M = log(O / P_M), and forms Delta = e_D^2 - e_F^2. Under those definitions the pilot gives:
- r on deduplicated classes with log residuals: 0.9897;
- r on deduplicated classes with relative errors: 0.9905;
- r on raw 20 records with log residuals: 0.9892.

The earlier figure of 0.990 was computed on relative errors over 20 records. It agrees with the frozen-style value to three decimal places, so the difference does not matter here. It was not computed on the frozen weighting, and the note now states the reconciled value.

Mean Delta relative to delta_abs: raw 0.354; deduplicated 0.390 (log residuals). Both are below 1.

## F. What these results do not establish
- They do not transfer to Stage 6. The pilot is modulus 1155, with 18 classes and a Stage 5 observed file.
- A pilot mean Delta below delta_abs does not establish that criterion A will fail in Stage 6. That requires the Stage 6 value of E[e_D^2], which is unknown until predictions exist.
- They do not select any threshold, divisor, multiplier, d_min, D5 or sequencing route.
- The observed values come from the Stage 5 observed file, which was produced under the blinded-release caveat recorded in the Stage 5 record. The pilot is therefore not an independent sample.

## G. Status
Withdrawal of the c = 0.05 recommendation stands pending director review. Criteria v1.2 is unchanged. G2 is not authorised.
