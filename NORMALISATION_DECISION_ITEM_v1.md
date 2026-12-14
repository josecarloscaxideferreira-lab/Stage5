# NORMALISATION DECISION ITEM, VERSION 1 (recommendation only; NOT ADOPTED)

## The conflict
The protocol (PROTOCOL_STAGE6_DRAFT_v4, section 3) defines O, M_F, M_D and T with the denominator cnt_d(x), the number of primes in (x, 10x] not dividing d.
The frozen Stage 5 predictor (frozen/predict_stage5.py, SHA-256 9af29bcabeb12a4c0a378e059886cc7709b01285cbd334361d0a20a64e9937bc) normalises with the logarithmic-integral difference Ei(log 10x) - Ei(log x).
The two conventions were compared on Stage 5 data (outputs/diag_denominator_summary.json). The maximum relative difference between the denominators is 0.14%. The S1, S2 and S3 verdicts are identical under both. The stored Stage 5 conclusions are not changed by the choice.

## Validation of the count-normalised predictor
predict_stage6_cnt_v1.py (SHA-256 643421c8de7a0d5274624375b8dc73421a6af9ee1af0cc29f978c97beff891f3) changes only the denominator. Its P100 and P150 values agree with the stored count-normalised predictions in outputs/diag_denominator.json for all 20 Stage 5 characters, to a maximum relative difference of 2.6e-16. This validates the implementation of the count normalisation. It does not validate the choice of normalisation.

## The options
Option 1: freeze the protocol's cnt_d(x) normalisation. The observation O already uses it. Development and held-out predictions use predict_stage6_cnt_v1.py. The protocol text stands as written. Stage 5 records remain as computed under the li convention, with the diagnostic showing immateriality.
Option 2: freeze the li normalisation as implemented. The protocol text is amended to say so, and O must then be recomputed or re-normalised under li. This changes a frozen definition.

## Recommendation (for owner and director; not adopted)
Option 1. It keeps the frozen protocol text, it matches the observation O, and it needs no recomputation of the observed values. The decision must be recorded before any development prediction is generated. Changing it afterwards would be a protocol change.

## Status
No normalisation is adopted. Development zero runs remain paused pending explicit scoped authorisation. No development predictions have been generated. Stage 6 remains locked.
