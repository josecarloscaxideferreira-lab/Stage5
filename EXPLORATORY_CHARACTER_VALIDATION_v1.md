# Exploratory character-level validation — not frozen, not mod-1155 verification

**Status:** exploratory. Not part of the canonical Phase 1 verification record. Not used in eligibility counts. Does not satisfy any formal experimental gate. Does not test D versus F.

**Date:** 2026-12-20

## 1. Environment

- Python 3.12.3, numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0
- Linux 6.18.44-fc-v3140, single core, 3 GB RAM
- mpmath precision: `mp.dps = 15` (character zeros), `20` (zeta zeros)

Script SHA-256 (scripts in `exploratory_scripts/`):

| File | SHA-256 |
|---|---|
| sanity.py | cc97239f591f56b87b552e90972bfc21d62adb78de57f343de9dc100e550a6e4 |
| explicit.py | e727198f26c4e6ba9f45ca96167f0baf1558231ff99127b79ff254332bec8e9f |
| charzeros.py | 29059a1cd0e7d8c6de0616a52e4a2bcf8abae8d64135057dff638c802d5e0d90 |
| trunc.py | bffdc450caac7eda1273779a0267d2dd541f06455b7ccec2fb261df7b6179776 |
| primes_1e8.npy (uint32, all primes ≤ 1e8) | 89e11e67491031c0ada5c9af20cd34442238b5c8ebe816b01fb8e1c3ef159488 |

Notes: `trunc.py` executes the setup portion of `explicit.py`. The primes were generated in this session by a numpy sieve, not by the package's `data/generate_primes.py`, and only to 1e8, not 1.8e8.

## 2. Observed results

### 2.1 Prime counts (sanity.py)

| x | π(x) obtained | Expected | Match |
|---|---|---|---|
| 10^3 | 168 | 168 | yes |
| 10^6 | 78498 | 78498 | yes |
| 10^7 | 664579 | 664579 | yes |
| 10^8 | 5761455 | 5761455 | yes |

### 2.2 Prime-race checks (sanity.py)

- Mod 4: first x with π(x;4,3) < π(x;4,1) is 26861. Final lead at 1e8 is 446; minimum lead is −24. Fraction of primes ≤ 1e8 with lead ≥ 0 is 0.9997 (natural density over primes, not logarithmic density).
- Mod 3: no reversal (2 vs 1) below 1e8.

### 2.3 Equidistribution mod 1155 (sanity.py)

480 reduced residue classes, primes 11 < p ≤ 1e8: mean count 12003.0, χ² = 86.6 on 479 df. No prime p > 11 fell in a non-unit residue class. The p-value (1.000) is not interpretable as a significance test because primes are not independent draws.

### 2.4 Zeta explicit formula, T = 150 (explicit.py)

52 zeros with 0 < γ ≤ 150. Comparison of ψ(x) − x with the truncated zero sum, 2000 grid points x = base + 0.5 + k·(0.002·base), k = 0..1999:

| x range | corr | rms(ψ−x) | rms residual |
|---|---|---|---|
| 1000–4998 | 0.888 | 11.8 | 5.4 |
| 10000–49980 | 0.912 | 38.1 | 15.6 |
| 100000–499800 | 0.906 | 126.9 | 53.7 |
| 1000000–4998000 | 0.891 | 375.8 | 170.5 |

### 2.5 Real characters (charzeros.py)

Zeros found as sign changes of Re Λ(1/2+it) on a grid t = 0.5 to 150, step 0.05, refined by mpmath `findroot` (Anderson). Λ(s,χ) = (q/π)^((s+a)/2) Γ((s+a)/2) L(s,χ), a = 0 even, 1 odd.

| Character | Parity | Zeros (0<γ≤150) | First zero | Imag/abs of Λ at t=10 |
|---|---|---|---|---|
| χ₋₄ (mod 4) | odd | 85 | 6.0209 | 3.2e-16 |
| χ₅ (mod 5, quadratic) | even | 90 | 6.6485 | 6.0e-16 |

Explicit-formula comparison, ψ(x,χ) = Σ χ(n)Λ(n) against −2 Re Σ x^ρ/ρ over zeros with γ > 0, 1000 grid points, spacing 0.004·base:

| Character | x range | corr | rms ψ(x,χ) | rms residual |
|---|---|---|---|---|
| χ₋₄ | 1000–4996 | 0.937 | 16.1 | 5.9 |
| χ₋₄ | 10000–49960 | 0.952 | 64.7 | 19.9 |
| χ₋₄ | 100000–499600 | 0.945 | 178.4 | 58.1 |
| χ₅ | 1000–4996 | 0.966 | 23.6 | 9.9 |
| χ₅ | 10000–49960 | 0.940 | 56.6 | 21.9 |
| χ₅ | 100000–499600 | 0.952 | 187.4 | 58.6 |

The constant correction terms of the explicit formula are omitted for the characters; correlation and rms residual are therefore not identical in meaning to the zeta table, which includes −log 2π − ½ log(1 − x⁻²).

### 2.6 Zeta cutoff sweep (trunc.py), x range 100000–499800

| T | Zeros | corr | rms residual |
|---|---|---|---|
| 25 | 2 | 0.517 | 108.8 |
| 50 | 10 | 0.708 | 89.6 |
| 75 | 18 | 0.831 | 70.6 |
| 100 | 29 | 0.861 | 64.6 |
| 150 | 52 | 0.906 | 53.7 |

## 3. Interpretation (kept separate from observations)

- The checks are consistent with working zero-search and explicit-formula machinery for the trivial character and two real nontrivial characters of both parities.
- The residual decline in 2.6 is consistent with finite zero truncation contributing substantially to the discrepancy. It does not show that truncation explains all residual error, convergence to zero, a convergence rate or an asymptotic bound.
- The truncation sweep was run for zeta only, not for χ₋₄ or χ₅.

## 4. What has not been validated

1. The mod-1155 implementation. The `zeros5/` files, `predict_reproduced.py` and `observed_reproduced.py` were not available.
2. Complex-character handling, including separate zero sets for χ and its conjugate, and the degenerate conjugate pairs (ids 1–2 and 7–8).
3. Reproduction of any frozen value at the 1e-10 tolerance.
4. The central hypothesis. Only diagonal zero sums were examined; no cross-terms and no D versus F comparison.
5. Anything about positions 31 and 44 or the canonical development records.

## 5. Open dependencies

- Upload `zeros5/`, `reproduce/predict_reproduced.py`, `reproduce/observed_reproduced.py` for the mod-1155 reproduction check.
- Run `compare_records.py` on positions 31 and 44 and retain its JSON report.
