# OBSERVATION SPECIFICATION: CANDIDATE, VERSION 0 (derived from code by inspection; NOT FROZEN)

Status. This candidate describes what the development observation code computes, by reading the source. It is not a frozen specification and is not hashed into any manifest until the research owner confirms it against the protocol. Nothing here authorises any computation.

## 1. Statistic (protocol v4, section 3; implemented in stage6/development_observed.py, SHA-256 f1c98d8f20c9f28435d76022fdb8edbf57b68b49b9a057e07005e282cd880e36)
J_chi(x) = sum over primes p not dividing d, and over k from 1 to 26 with p^k at most x, of chi(p)^k / k.
For each canonical class, with y = 10x, cnt_d(x) = number of primes p in (x, y] not dividing d:
O_chi = mean over the 600-point grid of |J_chi(y) - J_chi(x)|^2 * log(x) / cnt_d(x), with natural logarithm.

## 2. Grid
x_j = logspace(5, 7, 600), so y_j = 10 x_j. Float64 arithmetic.

## 3. Prime inputs
Prime table data/primes_1p8e8.npy (SHA-256 453996101ad083bfdf5f0e14f428710950b303d9ff9516c6b942d99c622b309b), truncated to primes at most 1e8. The truncation covers y at most 1e8.

## 4. Prime-power completeness
K = 26 is complete for x at most 1e8: 2^26 is at most 1e8 and 2^27 exceeds it, so no prime power at most 1e8 is omitted.

## 5. Character
Each class is given by its conductor d and exponent vector. chi(p) is the product over prime factors q of d of exp(2 pi i e_q ind_q(p) / ord_q), using the discrete-log tables dl3, dl5, dl7 and dl11 in frozen/stage5_code.py (SHA-256 9d4bb7eb7d657b10e34658dd7a42f14a40ddf02c3d130ed1c82de578363619b3).

## 6. Class set and provenance
- The 247 canonical keys in stage6/audit/development_records.csv are identical to the keys of DEVELOPMENT_CALIBRATION_CLASS_LIST.csv (SHA-256 f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1). The frozen list is the authority; the records file is a derived source that has been checked equal.
- Stored development values: stage6/audit/dev_obs.json (SHA-256 63642417f92b5bbd244ff84996967f625cb5b30cbeb61c38b1eaec54ef170caf). They are identical to the O_full_development column of the frozen list (verified by paired comparison, maximum difference 0.0).
- The development values were computed earlier and have already been used to fit the frozen conductor-only model C. They are therefore not blind to the calibration. The C-based anchor (MSE_C) is computed from them.

## 7. Scope limit
development_observed.py supports only conductors whose prime factors lie in {3, 5, 7, 11}. That covers the development pool, which is every divisor of 1155 greater than 1. The held-out pool includes conductors with the prime 13, which this script cannot process. The held-out observation code path must be identified and reviewed separately before any held-out observation is used.

## 8. Items the research owner must confirm before freezing
(a) That the statistic in section 1 is the one the protocol intends, including the log(x) normalisation and the cnt definition.
(b) That the stored development values are to be treated as fixed (not recomputed), given that they already fed model C.
(c) That the held-out observation path with prime 13 is supplied, identified by hash, and reviewed.
(d) That the exponent-vector and discrete-log conventions are the frozen ones.

## 9. Numerical boundary
Grid points are non-integer, so the comparison x^(1/k) against prime bounds has no ties in practice. Float rounding in x^(1/k) is not expected to change any prime bound.
