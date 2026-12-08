# Stage 4b: frozen protocol run (PREDICTION_STAGE4B_FROZEN.md, sha256 ffd8ec6b...4d4b)

## Frozen criteria (tail excluded from all criteria)
S1 (scale, 0.85 to 1.15): 20 of 20 pass. ratio_60 median 1.045, mean 1.067, range 1.006 to 1.137.
S2 (convergence, subset 2, 8, 12, 16, 20; |ratio_100 - ratio_60| < 0.05): FAIL. Changes 0.058 (id 2), 0.034 (id 8), 0.007, 0.006, 0.005.
S3 (ordering, 10 Stage 1 pairs; at least 8 needed): 10 of 10 pass.
Descriptive: correlation of log(ratio_60) with log(conductor) = -0.889. Ratios fall with conductor: about 1.12 to 1.14 for conductors 5 to 9,
   about 1.01 for conductor 315.
Secondary normalisation x/log x (not a criterion): median 0.977, range 0.938 to 1.062.

Overall under the frozen rules: S1 and S3 pass, S2 fails. The interpretation grid does not cover this combination, so no unqualified pass is claimed.

## Post hoc observation (not a frozen criterion; reported for transparency)
Adding the diagonal tail T_60 (with the endpoint-interference term; the integrals were rechecked with finer quadrature and agree to 0.1%):
   ratio_60 with tail: median 1.000, range 0.987 to 1.013, correlation with log conductor -0.45.
The conductor trend in the primary ratios disappears when the tail is included. This is a post hoc result. The tail model is heuristic (H3),
   and the protocol excluded it from the criteria. It needs a new pre-registration, and independent verification.
Tail-inclusive H=100 check: see stage4b_tail_check.json (values reported in the chat).

## Interpretation and limits
- Primary scale agreement holds for all 20 characters, but the agreement depends on conductor (descriptive trend).
- The tail is a density-model heuristic beyond the computed zeros; under RH up to height 100 it is not a verified quantity.
- The 20 are a selected diagnostic sample, not a random sample of 143.
- This tests the averaged mechanism for one interval family. It does not predict individual intervals.
