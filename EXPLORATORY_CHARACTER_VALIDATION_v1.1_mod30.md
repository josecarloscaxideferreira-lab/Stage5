# Exploratory character-level validation, addendum v1.1 — modulus 30 — not frozen, not mod-1155 verification

**Status:** exploratory. Not part of the canonical Phase 1 record, not part of the frozen mod-1155 package, no formal gate satisfied. Diagonal explicit formula only: no cross-terms, no D-versus-F comparison. These sums are sanity checks, not calibration.

**Environment:** Python 3.12.3, numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0; primes ≤ 1e8 from a numpy sieve (see v1 record for its hash). mpmath precision 15–18 digits; zero heights below are rounded to 4 decimals, computed to T = 40 with grid step 0.05 (real) / 0.03 (complex).

## 1. Setup

Characters mod 30 are those mod 15 (φ(30) = 8): trivial, χ₃ (odd, real), χ₅² (even, real, quadratic mod 5), χ₃χ₅² (odd, real, mod 15), χ₅ and χ̄₅ (odd, complex, χ₅(2) = i), χ₃χ₅ and its conjugate (even, complex, mod 15). Spokes: a ∈ {1,7,11,13,17,19,23,29}.

Target: Δ_a(x) = ψ(x;30,a) − x/8. Reconstruction:

S_a(x) = −(1/8) Σ_χ χ̄(a) Σ_(ρ ∈ Z_χ) x^ρ/ρ  −  (1/8)(log 2π + M₂₃₅(x))

where Z_χ is the set of ALL zeros of L(s,χ) on Re s = ½ with |γ| ≤ T, and M₂₃₅(x) is the exact mass of prime powers of 2, 3, 5 up to x. Per-character constants and the finite 2-3-5 corrections were OMITTED in sections 3-4; section 8 adds them (they turned out to matter little). Zeros on Re s = 0 are still omitted.

**Complex characters.** The zero set of χ is not symmetric about 0, and Z_χ̄ = conj(Z_χ). Therefore the negative-height zeros of χ are the NEGATIVES OF THE POSITIVE-HEIGHT ZEROS OF χ̄, which are different numbers from χ's own positive zeros. For a pair χ, χ̄ the contribution is

−(1/8) · 2 Re[ χ̄(a) · ( Σ_(γ>0, zeros of χ) x^(½+iγ)/(½+iγ) + Σ_(γ>0, zeros of χ̄) x^(½−iγ)/(½−iγ) ) ].

## 2. Zeros found (0 < γ ≤ 40)

Zero counts agree with (T/π)·log(qT/2πe): conductor 5 expects ≈31.3 (found 15 + 16 = 31); conductor 15 expects ≈45.3 (found 23 + 22 = 45).

- ζ (6): 14.1347, 21.0220, 25.0109, 30.4249, 32.9351, 37.5862
- χ₃ (13): 8.0397, 11.2492, 15.7046, 18.2620, 20.4558, 24.0594, 26.5779, 28.2182, 30.7450, 33.8974, 35.6084, 37.5518, 39.4852
- χ₅² (16): 6.6485, 9.8314, 11.9588, 16.0338, 17.5670, 19.5407, 22.2274, 24.5885, 26.7761, 28.4610, 29.7079, 33.0005, 34.7288, 35.8686, 38.1292, 39.5606
- χ₃χ₅² (23): 3.0570, 5.3432, 7.2676, 10.1337, 12.1597, 13.4894, 15.2404, 16.6336, 19.1035, 20.6624, 22.1764, 23.3680, 24.9035, 26.3198, 28.6570, 29.6923, 31.3647, 32.3234, 33.7812, 35.0971, 36.9958, 38.7573, 39.4409
- χ₅ (15): 6.1836, 8.4572, 12.6749, 14.8250, 17.3378, 18.9986, 22.4876, 24.3653, 25.5312, 27.9828, 30.4636, 32.1952, 34.4572, 35.4909, 37.2720
- χ̄₅ (16): 4.1329, 9.4429, 11.2829, 14.1155, 16.9959, 19.7291, 21.2830, 22.9656, 26.4728, 27.8125, 29.7028, 31.7140, 33.3077, 36.0965, 37.8476, 39.0916
- χ₃χ₅ (23): 2.7346, 5.2430, 8.4147, 10.1876, 11.9074, 13.3374, 15.3661, 17.7724, 18.9770, 20.6276, 21.8840, 23.3385, 25.3880, 27.1947, 28.3990, 29.6654, 31.1924, 32.1585, 34.2598, 35.8199, 37.2230, 38.2797, 39.6172
- conj(χ₃χ₅) (22): 4.4067, 6.5908, 8.2645, 10.3262, 13.0290, 14.4645, 16.1719, 17.4448, 19.1378, 21.2846, 23.1489, 24.0719, 25.8926, 26.7962, 28.5527, 30.5193, 31.9977, 33.2970, 34.3795, 35.9912, 36.8530, 39.0299

First-zero checks: χ₋₃ 8.039737156; χ₅ (complex) 6.1836; χ₅² 6.6485 (all agree with published values). ψ(1000) = 996.68; spokes sum to 977.41, powers of 2,3,5 add 19.27.

## 3. Residual versus cutoff T (1,500 points x ∈ [10⁴, 3×10⁴], all 8 spokes)

rms of Δ_arith over all points and spokes: 26.75.

| T | zeros | rms residual, correct zero sets | rms residual, shortcut (χ's positive zeros only, mirrored) |
|---|---|---|---|
| 10 | 32 | 16.45 | 23.16 |
| 20 | 100 | 13.45 | 23.25 |
| 30 | 180 | 11.70 | 22.43 |
| 40 | 268 | 10.28 | 21.98 |

Correlation of Δ_1 with S_1 at T = 40: 0.889. Observation: with the correct zero sets the residual falls steadily with T; with the shortcut it barely moves. This is consistent with truncation being a main contributor to the residual; it does not show that truncation is the only one (constants omitted, no error bound).

## 4. Single-x tables are not informative

At x = 10⁴ with eight spokes the residual is not monotone in T (rms 9.26, 6.23, 8.05, 8.10 for T = 10, 20, 30, 40) and cannot separate the correct reconstruction from the shortcut.

## 5. Check of externally supplied reconstruction claims

Another session supplied tables of S_full at x = 10⁴ (T ≈ 20, 30, 40). Findings, all from this session's recomputation:
- The Δ_arith column and all zero lists matched.
- The supplied S_full columns are reproduced to rms 1.27 (T = 20), 0.71 (T = 30) and 0.40 (T = 40, with their unequal list cutoffs) by the shortcut reading without the ζ term. The correct reconstruction differs from them by about 6 rms. The tables therefore appear to omit the zeros of χ̄ and the principal-character term.
- The supplied "T = 40" lists ended at heights 44.12, 39.56, 33.78, 24.37 and 21.88, so no single T applied, and four real zeros of χ₃χ₅² below 40 (35.10, 37.00, 38.76, 39.44) were missing.
- Root numbers do not enter the explicit formula; trivial-zero terms are of order 10⁻⁴ at x = 10⁴.
These tables should not be cited as validation of the complex-character handling.

## 6. Not validated

Everything in the v1 record's section 4 still applies: the mod-1155 implementation, complex-character handling in the package code, frozen-value reproduction at 1e-10, positions 31 and 44, and the D-versus-F question. The omitted per-character constants and Re s = 0 zeros mean the residuals above are not a clean measure of truncation error. No truncation sweep was run for the individual non-trivial characters.

## 7. Scripts (exploratory_scripts_v1.1/)

| File | SHA-256 |
|---|---|
| recheck.py | ab22d884c2e5dd39c1c03f8aa67f8f82579e70023836d2399aa9b8fd108924a4 |
| recon.py | 8e4863c07e824fec209e9e482f9b95c0e500187247b4fa236d54258f9c0fa246 |
| recon2.py | b28eb33f80c02077c92001c05cbf135627d76d863bb3b95f15e04a46aafde936 |
| recon3.py | 8b8fbebb3f8f4a8d08e1ce766fa9e2d0544f0c3b3f97541da092fef4b90e2cb5 |
| recon4.py | 85da3a36993cc5797faf111a0540370d5b2da21128179ea2d140b7fbe53732ee |
| recon5.py | 35e43eda116739dfb1b4779bf0496f473b693da52d5e6a5f6d15fd71749c6560 |
| z_cplx.py | a3cb8edb3240f430a9cdc110cfd4d6274573c23e71e39165e8766ed6da50c67c |
| z_real.py | dab9749d5e213604cb514d2bef761d5a568c721b3ca0a48459b80f45f9c859bc |
| full_formula.py | 1064af20e8b28a8e6de27cb0c0738965cf6cf04b1c017e46ef61fa42456e2953 |

## 8. Full explicit formula (added after review)

For a primitive character χ* mod f: ψ(x,χ*) = −Σ_ρ x^ρ/ρ − [even: log x] − b(χ*) + (trivial-zero terms, ~1e-4 at x = 10⁴), with b(χ*) = L'/L(0,χ*) (odd) or lim_(s→0)(L'/L(s,χ*) − 1/s) (even). The mod-30 character induced from χ* has ψ(x,χ) = ψ(x,χ*) − Σ_(p|30, p∤f) Σ_k χ*(p^k) log p. The principal character uses the exact 2-3-5 mass and −log 2π − ½log(1−x⁻²).

b(χ*) computed with mpmath: χ₃ 0.9482; χ₅² −0.0220; χ₅ 0.6478−0.0883i (conjugate: +0.0883i); χ₃χ₅² −0.0296; χ₃χ₅ −0.6968+0.2003i (conjugate: −0.2003i).

Per primitive character, rms |ψ_arith − formula| over 1,500 x in [10⁴, 3×10⁴], T = 40 (zeros only → with −log x → with b): χ₃ 25.89 → 25.89 → 25.90; χ₅² 26.22 → 23.97 → 23.97; χ₅ 29.52 → 29.52 → 29.50; χ₃χ₅² 29.16 → 29.16 → 29.16; χ₃χ₅ 33.61 → 32.09 → 32.11 (signal rms 51–109).

Spoke level (8 spokes × 1,500 x; Δ rms 26.75), rms residual, earlier reconstruction vs full formula: T = 10: 16.45 vs 16.29; T = 20: 13.45 vs 13.25; T = 30: 11.70 vs 11.44; T = 40: 10.28 vs 9.99.

Interpretation (kept separate): the added terms improve the fit only slightly (≈3% at spoke level). The remaining residual is consistent with truncation of the zero sum, which converges slowly for a sharp (unsmoothed) ψ. This section does not show that truncation is the only remaining error; a smoothed explicit formula or much larger T would be the cleaner test.
