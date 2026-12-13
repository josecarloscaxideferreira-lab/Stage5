# TRACK 2 NUMERICS AUDIT, VERSION 1 (prime-table integrity and numerical error bound; NOT FROZEN)

Scope. Technical checks on permitted inputs only: stored development classes and conductor 143 (not held-out). No held-out observation, zero, verification status or prediction was computed. Route not selected. G2 not granted. Stage 6 locked.

Artefacts: TRACK2_NUMERICS_v1.py (SHA-256 603d6d58127d31cfa7a94be14117f1079a857bde644007bb3f10ad8701b4da53); TRACK2_NUMERICS_v1_RESULTS.json (SHA-256 1861c4bde129d4dc94f71bf0c657f5bff8d1be1f1530195b2bf7dc8ff8f4099f); prime table SHA-256 453996101ad083bfdf5f0e14f428710950b303d9ff9516c6b942d99c622b309b; candidate SHA-256 1c502858f82eddddf020e5f2ebf8e225ba14e5d64b6e11fd2f791cafe1e32f46.

## 1. Prime-table integrity: PASS
Every entry at most 1e8 was compared with an independent sieve of Eratosthenes. The table holds 5,761,455 entries, identical entry by entry to the sieve output, and strictly increasing. The largest entry used is 99,999,989. The file also contains entries above 1e8; they are not used by any computation here.

## 2. Numerical error bound: worst-case bound and empirical check
Summation is a sequential cumulative sum in complex128. The worst-case unit roundoff is u = 2^-53. The largest summation length is 5,761,455, so gamma_n = 2 n u / (1 - 2 n u) = 1.2793e-09, with a factor 2 covering complex arithmetic.
Rigorous bound: |J_fast - J_exact| at any grid point is at most gamma_n times the sum of absolute term sizes for prime powers up to the endpoint. The maximum over the grid of the bound on Delta J is 8.2220e-03.

Empirical check: the same terms were summed in extended precision (complex256) and compared with the float64 result.

| Class | Max abs. difference in Delta J | Min abs. Delta J on grid | Relative difference in O | Rigorous per-term relative bound on O |
|---|---|---|---|---|
| 3|1 | 1.14e-13 | 0.0484 | 2.2e-16 | 7.13e-02 |
| 35|1.1 | 1.18e-10 | 9.7284 | 3.4e-14 | 6.20e-04 |
| 1155|1.1.1.1 | 8.56e-11 | 29.5165 | 2.1e-14 | 3.04e-05 |

Every empirical difference lies within the rigorous bound at all 600 grid points.

## 3. What the bound does and does not say
- The rigorous bound is an upper bound. It is conservative, because worst-case rounding does not occur in practice.
- The per-term relative bound on O is loose where |Delta J| is small. For class 3|1 it is 7 percent, while the measured relative difference in O is 2e-16. The measured figure is the operative one for that class.
- The empirical statement covers three classes only. It is not a numerical guarantee for all 247 development classes or for held-out conductors. A full extended-precision sweep over the development pool would be the next step, if the research owner wants one.
- The stored development values in stage6/audit/dev_obs.json were computed with the same float64 summation. The three classes above indicate that they are accurate to better than 1e-13 relative. That is an empirical statement, not a bound.

## 4. Status
Prime-table integrity: complete. Numerical error bound: complete, with the caveats above. Character convention confirmation: owner item. Observation specification and implementation freeze: owner item. Route selection, amendment and G2 authorisation record: director items. Stage 6 locked.
