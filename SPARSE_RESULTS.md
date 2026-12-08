# Sparse-group sensitivity, moduli 630 and 2310 (see PREDICTION_SPARSE.md)

S1 (beta > 0 in every version, modulus and interval): PASS. All 24 estimates are positive.
S2 (preferred form in V4 agrees with V1 in at least four of six fits): FAIL. Agreement in 3 of 6.
   Changes: 630 I2 (V1 power, V4 log-power); 630 I3 (V1 log-power, V4 semi-log); 2310 I3 (V1 log-power, V4 power).

Exponent beta by version (power law, log Y on log d); no standard errors computed for the sensitivity versions:
  630  I1: V1 0.88, V2 0.69, V3 0.84, V4 0.85
  630  I2: V1 0.53, V2 0.66, V3 0.76, V4 0.72
  630  I3: V1 0.73, V2 0.74, V3 0.47, V4 0.36
  2310 I1: V1 0.75, V2 0.60, V3 0.66, V4 0.59
  2310 I2: V1 0.49, V2 0.54, V3 0.56, V4 0.50
  2310 I3: V1 0.64, V2 0.62, V3 0.44, V4 0.39

Group counts: 630 has 11, 10, 9 and 7 groups under V1 to V4; 2310 has 15, 14, 13 and 12.

Reading:
- The sign is robust to every group exclusion tested.
- The magnitude is not. On (1e7, 1e8] the modulus-630 exponent falls from 0.73 to 0.36 when the small groups are removed.
- The best-fitting form depends on which groups are kept. Dropping the small groups weakens the log-power preference on the largest interval.
- Under V4, the remaining seven groups for modulus 630 are conductors 7, 21, 35, 45, 63, 105 and 315. That subset still shows a positive slope, so the association is not carried by the single conductor-3 group.
