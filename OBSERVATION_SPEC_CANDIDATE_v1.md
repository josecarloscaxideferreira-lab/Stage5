# OBSERVATION SPECIFICATION: CANDIDATE, VERSION 1 (supersedes version 0; NOT FROZEN)

Status. A candidate for the research owner to confirm. Nothing here is frozen, hashed into a manifest, or authorises computation.

## 1. Historical use (stated explicitly; not blind)
The 247 development observations were computed earlier (stage6/audit/dev_obs.json, SHA-256 63642417f92b5bbd244ff84996967f625cb5b30cbeb61c38b1eaec54ef170caf) and have already fitted the frozen conductor-only model C. The development calibration may use them as fixed inputs, but it is not an independent or blind validation of the observation statistic. The C-based anchor is computed from them.
The held-out verification records also already exist (argument-principle counts; 245 VERIFIED, 23 NOT VERIFIED). Held-out observations and held-out predictions remain unproduced and locked.

## 2. Statistic (protocol v4, section 3)
J_chi(x) = sum over primes p not dividing the conductor d, and over k from 1 to 26 with p^k at most x, of chi(p)^k / k.
With y = 10x, cnt_d(x) = number of primes p in (x, y] not dividing d.
O_chi = mean over the 600-point grid of |J_chi(y) - J_chi(x)|^2 * log(x) / cnt_d(x), with natural logarithm.
The exclusion is by the conductor d. Stage 5 code (frozen/observed_stage5.py, line 2) excludes primes dividing 1155 instead. The two agree only when d = 1155, so the Stage 5 code is not a valid reference for other conductors.

## 3. Grid, prime table and endpoint coverage
Grid x_j = logspace(5, 7, 600), y_j = 10 x_j, float64.
Prime table data/primes_1p8e8.npy (SHA-256 453996101ad083bfdf5f0e14f428710950b303d9ff9516c6b942d99c622b309b). Verified: sorted, and exactly 5,761,455 primes at most 1e8, which equals pi(1e8). The table therefore covers every endpoint y up to 1e8.
Prime-power cutoff: K = 26 is complete for x at most 1e8, since 2^26 is at most 1e8 and 2^27 is larger.

## 4. Character convention
Each class is a conductor d and an exponent vector. chi(p) = product over prime factors q of d of exp(2 pi i e_q ind_q(p) / ord_q), with discrete-log tables dl3, dl5, dl7, dl11 (frozen/stage5_code.py, SHA-256 9d4bb7eb7d657b10e34658dd7a42f14a40ddf02c3d130ed1c82de578363619b3) and dl13 defined with generator 2 modulo 13 (stage6/heldout_pipeline.py).

## 5. Development implementation (reference for conductors dividing 1155)
stage6/development_observed.py, SHA-256 f1c98d8f20c9f28435d76022fdb8edbf57b68b49b9a057e07005e282cd880e36. Uses primes dividing d, prefix sums over primes, searchsorted with side right for both the endpoint counts and the prime bounds.

## 6. Authority chain
- Class membership: DEVELOPMENT_CALIBRATION_CLASS_LIST.csv (SHA-256 f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1) is authoritative.
- The 247 canonical keys in stage6/audit/development_records.csv are identical to that list. The records file is a derived computational input.
- Stored values: identical to the O_full_development column of the frozen list.

## 7. Held-out observation implementation: status and requirements
Status. No held-out observation implementation (J, cnt, O) was located in the Stage 6 or frozen code. The held-out pool has no conductor in common with the development pool: the protocol states that every held-out conductor is divisible by 13 and that the pools are disjoint. So the agreement test cannot use held-out conductors against development values.
Requirements before any held-out implementation is accepted:
(a) Agreement with development_observed.py on development conductors (divisors of 1155), which tests the shared code path.
(b) For at least one held-out-type conductor divisible by 13, agreement with an independent brute-force computation that sums directly over primes from the prime table, at a set of grid points, to a stated tolerance.
(c) Explicit handling of the primes dividing each conductor, including 13, with a test that a prime dividing d contributes nothing.
(d) Tests of the prime-power cutoff at the boundary: k = 26 for p = 2 at x = 1e8, and no prime power above 1e8 counted.
(e) Tests of interval endpoints: a prime equal to x is counted in J(x) and not in cnt(x) ; a prime equal to y is counted in cnt(x) and in J(y).
(f) Coverage: every prime at most 1e8 present, with the count checked against pi(1e8).
Stage 5 observed_stage5.py may not be used as a reference except for conductor 1155.

## 8. Items the research owner must confirm before freezing
(a) The statistic in section 2 is the one the protocol intends.
(b) Stored development values are fixed inputs, with the historical-use statement in section 1.
(c) The held-out implementation meets requirements (a) to (f) and is supplied, hashed and reviewed.
(d) The character conventions in section 4 are the frozen ones.
