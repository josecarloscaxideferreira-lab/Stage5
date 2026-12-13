# DECISION NOTE: D3 SEQUENCING, D4 AND D5 (decision support only; no decision is made here)

Status: analysis for the director. No threshold, sequencing choice, or outcome category is selected in this note. No predictions, zeros, held-out values or Delta values were computed. G2 is not authorised.

## 1. Established facts
- The frozen class list (DEVELOPMENT_CALIBRATION_CLASS_LIST.csv) holds 247 observations (O_full_development, all non-empty) and no predictions (no P_D or P_F column).
- The distribution of Delta requires P_D and P_F for the development classes. Those predictions are produced only under G2, from zero computations. No dispersion of Delta is therefore available now, and no absolute threshold can be anchored to it before G2.
- The frozen conductor-only model (log O = a + b log d, a = -1.620759, b = 0.465232) reproduces from the class-list observations: a refit gives the same coefficients and R² = 0.754.
- Under the frozen model, the baseline mean squared log error on the 247 development classes is 0.1339 (residual SD 0.3667). It is computed from frozen inputs only.
- The sampling standard error of the standardised effect d = M/s is approximately 0.065 to 0.068 at n = 245 (approximation for approximately normal Delta). A value of d_min of 0.2 is about 3 standard errors from zero; 0.5 is about 7.

## 2. Redundancy of the two thresholds
- If delta_abs were defined as k times the sample standard deviation s of Delta over the same classes, then M >= delta_abs is equivalent to M/s >= k, and the two criteria collapse into one. An absolute threshold must therefore be anchored to a scale that is not the sample standard deviation of Delta.
- An anchor to the frozen baseline error (delta_abs = c x MSE_C) is not proportional to s. The two constraints then remain different, because one is measured against a fixed baseline error and the other against the spread of Delta.

## 3. D4 (d_min)
- d_min is a standardised threshold. Its definition does not depend on the scale of Delta, so it can be decided now without the development dispersion.
- The choice is a substantive judgement about how large a standardised improvement would matter scientifically. Values from 0.2 to 0.5 are all distinguishable at n = 245 (section 1). The choice is the director's.

## 4. D5 (joint or single requirement)
- Requiring both thresholds is coherent when the two anchors are different (section 2). A single absolute threshold would allow success to be declared on one scale only.
- If the absolute threshold were anchored to the sample standard deviation of Delta, requiring both would be redundant (section 2).

## 5. D3 options
- Option 1, anchored to the frozen baseline error: delta_abs = c x MSE_C, with MSE_C = 0.1339 from frozen inputs and c chosen now. This needs no predictions and no sequencing change, so it keeps the G1-before-G2 order, provided the anchor and c are frozen in G1 with hashes. Limitations: the anchor is a development observation statistic. Its transfer to the held-out population is an assumption, not a finding. For illustration only, c = 0.01, 0.02, 0.05 and 0.10 correspond to delta_abs = 0.00134, 0.00268, 0.00670 and 0.01339. These are not selections.
- Option 2, anchored to observed development dispersion of Delta: requires development predictions, which require G2, and requires a written sequencing amendment (SEQUENCING_AMENDMENT_DRAFT_v1.md). The threshold would then be fixed before any held-out prediction. The amendment must also address the risk of choosing the threshold after seeing development Delta values.
- Option 3, absolute threshold from an external practical standard: a value justified from the programme's scientific aims, fixed in G1, with the justification recorded. It does not depend on any data in this project. The director must supply the justification.

## 6. What each option requires
- Option 1: freezing c and the anchor definition in G1, with the baseline MSE recorded as a hash-bound value computed from the frozen class list.
- Option 2: a signed sequencing amendment, an explicit written G2 authorisation, and development-only prediction generation with no held-out access.
- Option 3: a recorded practical justification, signed by the director.
- In every option: the value of delta_abs must be fixed before any held-out prediction is generated, and it must not be changed afterwards.

## 7. Status of the source review
- Source inspection of calibration script v1.5, verifier v1.9 and the G1 v7 tools is not independent execution of the reported test suites. Formal acceptance is the director's decision.
