# Pre-registered before running (sparse-group sensitivity analysis)

Versions (sensitivity analyses, not replacements for the pre-registered tests):
  V1: all groups (630: 11 groups; 2310: 15 groups).
  V2: exclude conductor 3.
  V3: exclude conductors 3 and 5.
  V4: exclude groups with fewer than five characters.
    630: removes conductors 3 (1 char), 5 (3), 9 (4), 15 (3), leaving 7, 21, 35, 45, 63, 105, 315 (7 groups).
    2310: removes conductors 3 (1), 5 (3), 15 (3), leaving 12 groups.
For each version, modulus and interval (I1, I2, I3), fit power, semi-log and log-power forms and record the
exponent beta and the preferred form (lowest RSS on the original scale).

S1 (sign): beta > 0 in every version, modulus and interval. Prediction: yes.
S2 (shape robustness): the preferred form in V4 matches V1 in at least four of the six modulus/interval fits.
    Prediction: yes.
Caveat recorded in advance: V4 for 630 leaves 7 groups, so the three-parameter-free comparisons have 5 residual
degrees of freedom, and RSS comparisons between forms are weak.
written 2026-12-06T21:46:22Z
