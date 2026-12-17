# DECISION LOGIC: ROUTES FOR G2, VERSION 2 (prepared for the director; NOT A DECISION)

Supersedes version 1. The route decision remains open.

## 1. Routes (unchanged from version 1)
Option A keeps the original G1-before-G2 sequence. Option B approves a conditional sequencing amendment, under which D3 is fixed from development-only information before any held-out prediction.

## 2. What "development-only dispersion" must specify under Option B
The amendment must name the statistic that determines D3, not refer to dispersion in general. The 0.0067 value discussed earlier was 5 percent of the conductor-only model's development mean squared log error. It is not the dispersion of the paired improvement statistic, and that quantity cannot be substituted for it.
Choices the amendment must make:
(a) Statistic. Options: (i) mean squared log error of D over eligible classes, which sets an absolute scale; (ii) a relative fraction of that quantity, which is scale-free; (iii) the sample standard deviation of Delta_chi over eligible classes.
(b) Aggregation. Equal weight per eligible canonical class, over the development pool only.
(c) Absolute or relative. An absolute value or a fraction of the chosen statistic, stated as one or the other.
(d) Uncertainty. Whether the rule uses a point value or an interval, and how that interval is calculated.
Collapse warning. If D3 is set to k times the sample standard deviation of Delta, then the condition M at least delta is equivalent to d at least k, because d is M divided by that same standard deviation. Under that rule D3 duplicates d_min. The amendment must either drop d_min or choose option (i) or (ii) for D3.

## 3. Leakage analysis of the six Option B conditions
Held-out verification records already exist. So "no held-out information" must be stated to cover them, not only held-out outcomes and predictions.
Leak paths the six conditions must close:
1. Held-out verification statuses and counts (245 VERIFIED, 23 NOT VERIFIED, and the stratum counts) must not enter the choice of D3.
2. Held-out pool composition, including which conductors and strata are present, must not enter the choice of D3.
3. Held-out zero records and character values must not be inspected in choosing D3.
4. Held-out observations and predictions must not be generated before D3 is recorded.
5. Any code change to held-out-touching files must be reviewed before D3 is recorded, so that choices are not made by running held-out code.
6. The director's veto, if retained, must be exercised before held-out predictions exist, and its exercise must be recorded. A veto used after held-out results would make the threshold depend on outcomes.
7. The G2 authorisation must name the development inputs it permits, and it must exclude held-out inputs.

## 4. Remaining items under either route
- Observation specification version 1, to be confirmed and frozen by the research owner. Historical use of development values stated.
- Held-out observation implementation meeting requirements (a) to (f) of that specification. No overlapping conductors exist, so these tests use development conductors and an independent brute-force computation.
- Owner commit of the pilot package to branch 1012, and its repository check.

## 5. Not decided here
No route is adopted. No amendment is in force. G2 is not authorised. Criteria v1.2 is unchanged. Stage 6 remains locked.
