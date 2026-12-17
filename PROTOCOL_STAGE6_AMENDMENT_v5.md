# Stage 6 protocol amendment v5 (applies to v4; still DRAFT, NOT FROZEN for held-out work)

## A. Height convention (Option A adopted)
The prediction height is per character and is the same height used for the completeness count.
For a nominal cutoff H in {100, 150}, zeros are computed to H + 0.06 with stage6/zeros_v2.py.
The effective height H_eff(chi) is the first value in H, H+0.01, ..., H+0.05 whose distance from every computed zero is at least 0.02.
Predictor definitions then use zeros with |gamma| <= H_eff(chi), and the tail integrals I0, I1 start at H_eff(chi) (not at H).
The same rule applies at H = 100 and H = 150. A character whose H_eff is not reachable within 0.05 is NOT VERIFIED.
Reason: a count over one region must not certify a different region. This is the Option A convention.
The effect of the H_eff choice on predictions is bounded by the zeros lying between H and H + 0.05, whose weights are of order 1/gamma^2.

## B. Completeness count (numerical, not a certificate)
- Method: argument principle on the rectangle sigma in [-0.1, 1.1], t in [0.1, H_eff]; the change of arg of the completed L-function is summed along the boundary, using np.unwrap on the concatenated samples.
- Sampling: step 0.02 on all four edges; the four corners are shared samples, counted once.
- Convergence evidence: at height 30 for conductor 1365, step 0.02 gives 37.0003 and step 0.005 gives 37.0003. At height 150, step 0.02 gives 224.0003 for conductor 1365.
- Numerical tolerance: the count must be within 0.05 of an integer.
- Phase check: the largest phase change between consecutive samples must be below 0.5 rad (the top edge is moved as in section A if not).
- Status: "numerical argument-principle count". It is not a rigorous certificate: no interval arithmetic or proved bound on the integration error is used.

## C. Development pool (approved after audit)
Development pool: primitive characters with squarefree odd conductor d | 1155, d > 1.
Audit (stage6/development_pool.py, no prime data): 479 primitive records, 247 canonical classes, 15 real records (one per conductor), 232 conjugate pairs.
Records by conductor and parity are listed in stage6/audit/pool_counts.json. The 479 records are in stage6/audit/development_records.csv; canonical representatives are marked there.
Conjugate pairs have identical O, so the regression uses one row per canonical class.

## D. Development observations and frozen conductor-only model
Observations: stage6/development_observed.py, primitive convention (primes not dividing d, all prime powers up to 10^8, count normalisation). Stored in stage6/audit/dev_obs.json.
Cross-check: 20 Stage 5 primitive-convention values agree with the independent computation to 9e-13.
Frozen model: log O = a + b log d, a = -1.620759, b = 0.465232, unweighted OLS on 247 classes, R^2 = 0.754 on the log scale (stage6/C_model_frozen.json).
Note for H3: this is a strong baseline. Conductor alone explains most of the variation in log O across development classes, so H3 is a demanding test of whether the zero model adds information.

## E. H1 operational definition
Delta_chi = e_D^2 - e_F^2, where e_M = log(O / P_M). Delta > 0 favours F.
Weighting: each VERIFIED canonical class has equal weight; conjugate pairs are counted once.
Consistency rule (exploratory, not a significance test): H1 holds at this scale if (i) mean Delta > 0, (ii) median Delta > 0, and (iii) at least 6 of the 8 conductor strata have a stratum mean Delta strictly greater than 0. A stratum mean of exactly zero does not count as positive.
Reporting: all 8 stratum means are reported, including negative ones, with the number of verified classes in each stratum. The cluster bootstrap and the sign-flip test are reported as approximate and secondary, as in v4.

## F. Verification coverage (reported regardless of outcome)
Report: the number of the 268 held-out classes that are VERIFIED, by conductor and by parity; the NOT VERIFIED classes with reasons; and whether verification depends on conductor or parity. The primary analysis uses VERIFIED classes only. Preference: verify all 268.

## G. Still to do before freezing the held-out part
1. Compute held-out zeros to H + 0.06 with zeros_v2, for each class (or for each VERIFIED candidate), and apply section A.
2. Run the counts (section B) and record statuses and hashes.
3. Compute and hash P_F, P_D and P_C for VERIFIED classes (P_C from stage6/C_model_frozen.json).
4. Only then compute held-out prime observations, once, with a frozen script and its hash.
5. Blinding: a second analyst is preferred; otherwise commitment-based partial blinding, stated as such.
