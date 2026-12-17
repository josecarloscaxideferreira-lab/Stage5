# Normalisation decision: independent verification note (v1)

Scope: checks of the factual claims in NORMALISATION_DECISION_ITEM_v1.md. This note does not adopt, sign or record any decision.

## Status of the decision (from the repo)
DIRECTOR_STATEMENT_NORMALISATION_v1.md records, from a message signed "José Ferreira, JC 13-12-2026": "I agree with the recommendation: Option 1 - use actual prime-count normalisation, cnt_d(x)." It is explicitly a statement, not a signed entry in DIRECTOR_DECISION_RECORD, not a route selection, not a D3 rule and not a G2 authorisation. The formal signed entry is what remains.

## Checks run (scratch copy of stage5_reproducible_package.zip; primes regenerated with data/generate_primes.py)
1. SHA-256 of predict_stage5.py = 9af29bca...9937bc and of predict_stage6_cnt_v1.py = 643421c8...f891f3: both match the decision item.
2. `diff predict_stage5.py predict_stage6_cnt_v1.py`: the count predictor adds a prime-count array cnt_arr(d) over primes <= 1e8 and replaces `den` by `den_c` in four places (M, T, W_block, W_dens). No other change.
3. Running predict_stage6_cnt_v1.py on the 20 Stage 5 characters reproduces the stored count-normalised P100/P150 in diag_denominator.json: max relative difference 2.58e-16 over 40 values. The frozen li predictor reproduces the stored li values to 4.29e-16.
4. Effect of the convention on predictions: max relative difference between P_cnt150 and P_li150 across the 20 characters is 3.6e-4.
5. Denominators: computed directly from the primes, max |cnt_d(x)/(Ei(log 10x) - Ei(log x)) - 1| over x in logspace(1e5, 1e7, 600) is 0.139% for each of the 10 Stage 5 moduli (5, 11, 21, 35, 55, 77, 105, 165, 385, 1155). The stored summary reports 0.1393%; the small difference in the fourth digit is consistent with a different relative-difference definition and was not pursued. cnt_d(x) is identical across these moduli because every prime dividing d is below 1155, far under x.
6. diag_denominator_summary.json: S1 and S2 true and S3 agreement 8 under both conventions.

## What these checks do and do not show
They validate the implementation of the count normalisation and the immateriality of the choice on Stage 5 data. As the decision item says, they do not validate the choice itself. Stage 5 is a pilot on modulus 1155 only; the same immateriality is not established for the Stage 6 conductors or for x ranges outside the Stage 5 grid.

## Not available in the repo, needed before Stage 6 development predictions can be specified
PROTOCOL_STAGE6_DRAFT_v4 (and any v5), OBSERVATION_SPEC_CANDIDATE_v1, held_out_observed_v1.py, DIVISOR_RECORD_v1, DECISION_LOGIC_ROUTES_v2, DIRECTOR_DECISION_RECORD, TRACK2_VALIDATION_v2_RESULTS.json. No development predictions have been generated.
