# Numerical verification of the smoothed explicit formula for the mod-30 prime race: calibration, three residue terms, and precision limits

**Author(s):** [to be completed]
**Note on provenance:** The computations were developed with assistance from an AI system, with iterative review by that system and the author's own checks. The author takes responsibility for every number and claim below. The record of predictions and outcomes is in Section 9.

## Abstract

We compare the smoothed prime race between residue classes modulo 30 with the same quantity reconstructed from the nontrivial zeros of the seven Dirichlet L-functions of conductors 3, 5 and 15 that govern it. Using a Gaussian weight of width sigma = 0.1 and a sieve to 1.8 x 10^8, we compare 500 log-spaced points in [10^5, 10^8]. With refined zeros to height 120–130 and the odd trivial-zero term included, the relative RMS residual is 1.3–3.2 x 10^-11 on every spoke, with Pearson correlation 1.000000. Three residue terms are needed for this agreement. Omitting the s = 0 residue of the even characters leaves a constant residual of about 0.089 at x = 10^4 (sigma = 0.1), which is measured. Omitting the s = -1 residue of the odd characters raises the residual by 4.5–28x. Omitting the imprimitive corrections leaves a residual of about 0.2 absolute. Pearson correlation alone is an insufficient test: a version with a 13–19% amplitude error still has correlation above 0.99. The residual at high x, about 10^-10 relative, is not attributed: its absolute size grows faster than the square root of x, and none of the tested hypotheses accounts for it. This is a verification of a known identity. It proves no new theorem and gives no method for locating individual primes.

## 1. Scope

The explicit formula for Dirichlet L-functions is a classical theorem. The mod-30 race is a classical consequence of it. The aim here is a numerical check of that consequence at stated precision, a record of which terms are needed, and an honest account of where the agreement stops. Nothing here extends a known result. The results are aggregate statements about smoothed sums; they say nothing about which individual integers are prime, and the parity problem (Section 6.3) forbids a divisibility-based method for that.

## 2. Setup

The reduced residues mod 30 are {1, 7, 11, 13, 17, 19, 23, 29}, forming (Z/30)^x ≅ C_2 x C_4. Its seven nonprincipal characters are each induced from a primitive character of conductor 3, 5 or 15. Table 1 lists them with Conrey labels [LMFDB], the conductor, and the parity, which determines the trivial-zero term.

**Table 1.** Nonprincipal characters mod 30.

| Name | Modulus q | Conrey label m | Conductor | Parity | Conjugate partner |
|---|---|---|---|---|---|
| chi3 | 3 | 2 | 3 | odd | real |
| chi5_sq | 5 | 4 | 5 | even | real |
| chi3_chi5_sq | 15 | 14 | 15 | odd | real |
| chi5 | 5 | 2 | 5 | odd | chi5_conjugate |
| chi5_conjugate | 5 | 3 | 5 | odd | chi5 |
| chi3_chi5 | 15 | 2 | 15 | even | chi3_chi5_conjugate |
| chi3_chi5_conjugate | 15 | 8 | 15 | even | chi3_chi5 |

The three real characters and two conjugate pairs make seven primitive L-functions. The mod-30 characters are imprimitive at p = 2, 3, 5 whenever p does not divide the conductor. Let E_a(x) be the smoothed difference between the arithmetic sums over residue class a and class 1:

E_a(x) = sum over n ≡ a (mod 30) of Lambda(n) w(n/x) minus the same sum for a = 1,

with w(u) = exp(-((u-1)/sigma)^2) and Lambda the von Mangoldt function, prime powers included. The spectral identity is

E_a(x) = (1/8) sum over the seven characters chi of (conj(chi(a)) - 1) psi(x, chi),

where psi(x, chi) is the smoothed sum of Lambda(n) chi(n) w(n/x).

## 3. The smoothed explicit formula and three residue terms

With w-hat(s) = integral of w(e^t) e^{st} dt, Mellin inversion gives, for each character,

psi(x, chi) = -sum over all zeros rho of L(s, chi) of x^rho w-hat(rho) + (trivial-zero residues) + (imprimitive corrections).

Three terms beyond the zero sum are needed.

**(a) Even characters, s = 0.** L(0, chi) = 0 for even chi, and the residue at s = 0 contributes -w-hat(0) to psi(x, chi). Quadrature gives w-hat(0) = 0.17815 at sigma = 0.1 and 0.08873 at sigma = 0.05. This differs from sigma*sqrt(pi) by O(sigma^2), not exponentially. Omitting this term gives a residual that is constant in x and zero on spoke 29, where the even characters equal 1. The measured residual at x = 10^4 is 0.0891, 0.0622 and 0.0444 at sigma = 0.1, 0.07 and 0.05, matching half of w-hat(0) at each width.

**(b) Odd characters, s = -1.** For odd chi, Gamma((s+1)/2) has poles at s = -1, -3, ..., and L(s, chi) has the corresponding zeros. The leading term contributes -x^{-1} w-hat(-1) to psi(x, chi), with w-hat(-1) = 0.179973 at sigma = 0.1. This term is part of the standard explicit formula. It was missing from the original specification of the reconstruction and was added after the residual was measured (Section 9, P-F4).

**(c) Imprimitive corrections.** A mod-30 character induced from chi* of conductor d subtracts, for each prime p dividing 30 but not d, the terms log(p) chi*(p)^k over prime powers p^k up to x, weighted by w(p^k/x). Omitting these leaves a residual of about 0.2 absolute at sigma = 0.1 and about 0.12–0.20 at sigma = 0.05, which is about 2 x 10^-4 relative to the signal at x = 10^8.

The conjugate-pair formula pairs chi with its conjugate. The real-character formula is used only for the three real characters. We did not test the effect of using the real-character formula on the complex pairs.

## 4. Computation

**Zeros.** For each character we scanned the completed L-function along the critical line for sign changes at step 0.04 up to height 105, and at step 0.025 from 105 to 180, then refined each sign change by bisection. For heights up to 106 a separate refinement run (Newton steps on a Hurwitz-zeta evaluation at 30 digits, documented in the supplementary file NEWTON_RESULTS.md) produced refined ordinates. The stored ordinates for heights up to 106 differ from 30-digit recomputation by up to 4.6 x 10^-9 in our sample of 21 zeros. Our own 30-digit checks of the refined low zeros agree to float64 resolution. Zeros above 106 agree with 30-digit recomputation to 2.8 x 10^-14 at 35 sampled zeros.

**Zero checks.** Counts of positive ordinates up to height 180 are 99, 113, 145, 114, 113, 145 and 145 for the seven characters. The Riemann–von Mangoldt estimates are 98.9, 113.6, 145.0, 113.6, 113.6, 145.0 and 145.0. The smallest spacing between consecutive zeros up to 180 is 0.098. A step-0.02 rescan up to height 105 reproduces every zero found at step 0.04 on all seven sequences, with no extra or missing crossings.

**Arithmetic side.** The von Mangoldt function was sieved to 1.8 x 10^8, with prime powers p^k up to that bound included. Prime counts pi(10^3) = 168, pi(10^6) = 78498, pi(10^7) = 664579 and pi(10^8) = 5761455 match the known values. Prime squares for all primes up to sqrt(1.8 x 10^8) = 13416 are included. Earlier versions with a cutoff at 4500 would be correct only up to x = 10^7; the current code is not affected. Summation uses np.bincount in the main runs. A comparison with math.fsum at x up to 10^8 gives a difference of 2.3 x 10^-10 from pairwise summation.

**Mellin transform.** Gauss–Legendre quadrature with 6000 nodes on t in [-1.2, 0.8]. Convergence was checked against 3000 nodes: the difference is about 10^-15 at gamma = 60 and 150 for sigma = 0.05. Agreement with mpmath quadrature is 6 x 10^-14 at gamma = 2.7.

**Statistics.** For 500 log-spaced points x in [10^5, 10^8], we report the Pearson correlation rho_a between E_a^arith and E_a^spec, and the relative RMS, defined as rms(E^arith - E^spec) divided by the standard deviation of E^arith.

## 5. Results

**Table 2 (primary).** sigma = 0.1, refined zeros to height 120 or 130, odd term included, 500 points.

| Spoke a | rho | relative RMS |
|---|---|---|
| 7 | 1.000000 | 3.2 x 10^-11 |
| 11 | 1.000000 | 1.8 x 10^-11 |
| 13 | 1.000000 | 1.3 x 10^-11 |
| 17 | 1.000000 | 1.5 x 10^-11 |
| 19 | 1.000000 | 2.3 x 10^-11 |
| 23 | 1.000000 | 2.2 x 10^-11 |
| 29 | 1.000000 | 1.5 x 10^-11 |

Heights 120 and 130 give the same values to within 2%, so the sums are converged in height.

**Table 3 (sensitivity to the inputs).** Relative RMS in each setting, sigma = 0.1 unless stated. Superseded values are listed so the history is visible.

| Setting | Relative RMS |
|---|---|
| Stored zeros to height 100, no refinement | 3 x 10^-8 to 8 x 10^-8 (ordinate-limited) |
| Refined zeros to height 100 | 6 x 10^-10 to 2 x 10^-9 (truncation-affected) |
| Refined zeros to height 110, odd term omitted | 2.0 x 10^-10 to 4.9 x 10^-10 |
| Refined zeros to height 110, odd term included | 2 x 10^-11 to 6 x 10^-11 (truncation-affected; superseded by Table 2) |
| Refined zeros to height 120–130, odd term included | 1.3 x 10^-11 to 3.2 x 10^-11 (Table 2) |
| sigma = 0.05, zeros to height 150 (unrefined) | 2.6 x 10^-7 to 7.2 x 10^-7 (truncation-limited) |
| sigma = 0.05, zeros to height 180, refined low zeros, odd term included | 2.1 x 10^-9 to 2.7 x 10^-9 |

**Residual scaling.** At sigma = 0.1, height 130, the absolute residual is 1.4 x 10^-8 to 2.9 x 10^-8 rms over the grid. Its log-log slope against x is 1.2–1.4. Truncation would give a slope of 0.5, since the tail scales like the square root of x. The residual is therefore not a truncation tail. Its source is not identified (Section 6).

**Odd-term effect.** At sigma = 0.1, height 110, refined zeros, the rms residual without the odd term is 2.5 x 10^-7 on spokes 7–23 and 4.9 x 10^-7 on spoke 29. With it, the values are 1.7 x 10^-8 to 5.6 x 10^-8. The size of the term is a grid rms, not its value at one point. Its contribution to E_a is (1/8) times the sum over the odd characters of Re(conj(chi(a)) - 1) times (-w-hat(-1)/x). On spokes 7–23 the total weight is -1/2; on spoke 29 it is -1. The grid rms over 500 points in [10^5, 10^8] is 2.44 x 10^-7 and 4.87 x 10^-7 respectively, matching the residual without the term. At x = 10^8 the term is only 9 x 10^-10 and 1.8 x 10^-9, because the rms is dominated by x near 10^5, where 1/x is largest. The reduction is 4.5x on spoke 7, 5.4–7.6x on spokes 11–23, and 28x on spoke 29. The term was added after the residual was measured (P-F4).

**Correlation test.** The Pearson correlation alone is not informative. A version of the reconstruction with prime powers and the imprimitive term omitted gives rho between 0.9919 and 0.9999 on all seven spokes, while its relative RMS ranges from 0.13 to 0.19 on six of them. The corrected version gives rho = 1.000000 and relative RMS of order 10^-8 or smaller on the same grid. Relative RMS is the informative statistic.

## 6. What was ruled out, and what was not explained

**6.1 Ruled out or bounded.**
- *Phase argument reduction.* Recomputing exp((1/2 + i gamma) log x) in 30-digit arithmetic changes the spectral side by 1.1 x 10^-12 at x = 10^5 and 8.3 x 10^-11 at x = 10^8. This is about 1000 times smaller than the residual.
- *Mellin quadrature.* Agreement with mpmath is within 6 x 10^-14 at the sampled gamma.
- *Summation round-off.* Pairwise summation and fsum differ by 2.3 x 10^-10 at x = 10^8. The sequential np.bincount sum differs from pairwise by about 2 x 10^-8 at x = 10^8, which accounts for at most 20–30% of the residual at high x.
- *Zero ordinates.* Refined low zeros agree with 30-digit recomputation to float64 resolution. Zeros above 106 agree to 3 x 10^-14.
- *Truncation.* Going from height 110 to 120 reduces the residual by 1.2–2.4x, so truncation explains roughly half the residual at height 110. Heights 120 and 130 agree to within 2%, so truncation is not the source of the floor at those heights.
- *Prime-square omission.* The current code includes all prime squares up to 1.8 x 10^8. Omitting squares of primes in (4500, 13416] would shift residues 1 and 19 mod 30 by about 480 and 410 at x = 10^8. This does not occur in the current code.

**6.2 Not explained.** The floor at heights 120–130 is about 1.4–2.9 x 10^-8 absolute, with log-log slope 1.2–1.4 in x. This is steeper than the square-root scaling of truncation and of the signal. Relative to the signal, which grows like the square root of x, the relative error grows roughly like x^0.8. The worst relative error is therefore at high x. We have not identified the mechanism. It is a precision statement, not a claim about the formula.

**6.3 The parity barrier.** Selberg's parity problem [Sel49] limits what divisibility sieves can prove about individual primes. The explicit formula gives an aggregate identity, which the computation verifies. It does not give a method for locating a prime. The verification is compatible with, and does not bypass, that limit.

## 7. Limitations

- **Single implementation.** The zero computation, refinement, character table, Mellin transform, sieve and reconstruction were all implemented in Python with mpmath and numpy. The refinement and the Mellin evaluation share Hurwitz-zeta evaluation. No independent implementation was run. A PARI/GP cross-check of the zeros is prepared (compare_pari.py) but was not run.
- **Completeness.** Zero counts match the Riemann–von Mangoldt estimates to within 0.6, and a step-0.02 rescan confirms the crossings up to height 105. This is not a certified count. An argument-principle count of zeros has not been carried out.
- **Odd term added after the residual was measured.** It is in the standard explicit formula, but its addition was not specified before the residual was observed. Table 3 reports results with and without it.
- **Pre-registration misses.** Some predictions failed as written; Section 9 lists them.
- **Scope.** Only the modulus 30 and sigma in {0.1, 0.07, 0.05} were tested, and only at sigma = 0.07 in the four-point check. Other moduli and widths were not tested.
- **Unattributed floor.** See Section 6.2.

## 8. What the verification establishes

At sigma = 0.1 over four decades of x, with the zeros of the seven primitive L-functions and the three residue terms of Section 3, the smoothed mod-30 race agrees with the arithmetic side to relative RMS of about 10^-11 on 500 points, within the limitations of Section 7. Each residue term has a measured signature: a constant residual for the even s = 0 term, a term of order 1/x for the odd s = -1 term, and a residual of about 2 x 10^-4 relative when the imprimitive corrections are omitted. The verification is a calibration of the explicit formula at this modulus and width. It does not establish anything about individual primes.

## 9. Record of predictions

Predictions were written before the corresponding computation. Outcomes are reported as they were. Where a prediction was misstated, the misstatement is noted.

| ID | Prediction | Outcome |
|---|---|---|
| P1 | li(x) > pi(x) at all checkpoints; relative error < 0.2% at 10^8 | Pass (0.013%) |
| P2 | Twin primes within 2% of Hardy–Littlewood for x >= 10^6 | Pass (0.990, 1.004, 1.000 at 10^6, 10^7, 10^8) |
| P3 | First mod-4 reversal at 26861; ≡3 leads at >90% of checkpoints | Pass (26861 computed, and reported in the literature by Leech (1957) as cited in [RS94]; 99.96% of checkpoints) |
| C1 | Pearson rho > 0.9 on all spokes | Pass (corrected code); passes also for buggy code, showing C1 is weak |
| C2 | Relative RMS < 0.1 on all spokes | Pass (corrected); fail for buggy code (0.13–0.19) |
| C3 | sigma = 0.05, zeros to 150: relRMS < 0.1 and rho > 0.9 | Pass (relRMS ≤ 7 x 10^-7) |
| C4 | sigma = 0.05 relRMS within factor 2 of sigma = 0.1 | Fail (ratio 5–13). Diagnosed as truncation at height 150. Factor-2 criterion was fragile. |
| C5 | Omitting the imprimitive term at sigma = 0.05 gives relRMS ≥ 10^-3 | Fail (1.6–2.5 x 10^-4). Stated scaling argument was wrong. |
| C6 | sigma = 0.05, height 180: relRMS drops ≥ 50x from height 150 | Fail (5–13x). Floor from stored-zero ordinates masked the drop. |
| P-R1 | Refined low zeros reduce the height-180 rms by ≥ 3x | Pass (about 20–30x) |
| P-R2 | Refined low zeros bring relRMS below 10^-8 | Pass (2.1–2.7 x 10^-9) |
| P-F1 | fsum vs pairwise arithmetic differ < 10^-9 at x up to 10^8 | Pass (2.3 x 10^-10) |
| P-F2 | Truncation at sigma = 0.1: rms at height 90 ≥ 2x rms at height 100 | Pass (about 30x) |
| P-F3 | Height 110: floor drops ≥ 10x to ≤ 10^-7 | Fail (2.5 x 10^-7, flat from 110 to 120) |
| P-F4 | Odd term: rms ≤ 5 x 10^-8 on every spoke at height 110 | Near miss (5.6 x 10^-8 on spoke 7; others 1.7–4.6 x 10^-8). Added post hoc. |
| P-F5 | Refined low zeros agree with 30-digit values to < 10^-10 | Pass |
| P-P1 | Float64 vs mpmath phase differ < 10^-9 at x = 10^8 | Pass (8 x 10^-11) |
| P-P2 | Float64 vs mpmath Mellin differ < 10^-12 at sampled gamma | Pass (≤ 6 x 10^-14) |
| P-S1 | Pairwise summation reduces high-x residual ≥ 3x | Fail (1.06–1.42x) |
| P-T1 | Heights 120 and 130 within 20% of height 110, or a drop of ≥ 2x | Ambiguous as written (internally inconsistent). Observed drop 1.2–2.4x; flat 120→130 within 2%. |
| P-T2 | Log-log slope about 0.5 if truncation, above 0.8 if linear in x | Ambiguous as written. Rejects truncation (slope 1.2–1.4, not 0.5). Satisfies the written 'above 0.8' branch, which did not separate linear growth from faster growth. |
| P-C1 | Current code includes prime squares for p up to 13416 | Pass (verified; the earlier cutoff at 4500 belongs to an older script) |

A separate refinement run recorded its own predictions in the supplementary files NEWTON_RESULTS.md and PREDICTION_NEWTON.md; these were checked where possible. Its σ = 0.1 refined-zero result (relRMS 6 x 10^-10 to 2 x 10^-9) reproduces. Its statement that zero error matters less at σ = 0.05 is incorrect: the weight |w-hat(gamma)| is about 54 times larger at σ = 0.05 than at σ = 0.1 for gamma = 50.

## 10. Corrections to earlier drafts

- The claim that the LMFDB was checked was false; no LMFDB comparison was made.
- The claim of an "earlier deficit of about 1.2" in the conductor-15 counts was not measured by this computation; it is removed.
- The claimed relative RMS of about 10^-3 at sigma = 0.05 was not a measured quantity. The measured value is 2.6 x 10^-7 to 7.2 x 10^-7 at height 150 and 2 x 10^-9 at height 180.
- The ratio of |w-hat| at sigma = 0.05 versus 0.1 was given as 27. It is about 54 at gamma = 50 and about 400 at gamma = 60.
- The phase estimate of 10^-7 omitted the Mellin weight and the coefficients; the corrected estimate is about 10^-10.
- Some references and venue assessments in earlier drafts were speculative and are removed. The parity problem is attributed to Selberg's 1949 Trondheim lecture [Sel49]. An earlier draft cited the 1947 sieve paper [Sel47] for it, which was incorrect.
- The paper refers to seven primitive L-functions, not five.

## References

[Dav80] H. Davenport, *Multiplicative Number Theory*, 2nd ed., Graduate Texts in Mathematics 74, Springer, 1980. The explicit formula for psi(x) is in Chapter 17 and for psi(x, chi) in Chapter 19 (chapter titles confirmed against the publisher's listing).
[IK04] H. Iwaniec and E. Kowalski, *Analytic Number Theory*, American Mathematical Society Colloquium Publications 53, 2004, doi:10.1090/coll/053.
[RS94] M. Rubinstein and P. Sarnak, "Chebyshev's bias," *Experimental Mathematics* 3 (1994), no. 3, 173–197, doi:10.1080/10586458.1994.10504289. The first mod-4 reversal at x = 26861 is credited there to Leech (1957).
[Sel47] A. Selberg, "On an elementary method in the theory of primes," *Norske Vid. Selsk. Forh.* (Trondheim) 19 (1947), 64–67. The sieve paper; bibliographic data from the Selberg sieve article's reference list, to be checked against the journal.
[Sel49] A. Selberg, "On elementary problems in prime number-theory and their limitations," *C. R. Onzième Congrès Math. Scandinaves*, Trondheim (1949), 13–22. The source of the parity problem; bibliographic data from a reference list in a 2020 Springer chapter, to be checked against the proceedings.
[Bom74] E. Bombieri, *Le grand crible dans la théorie analytique des nombres*, Astérisque 18, Société Mathématique de France, 1974 (second revised edition, 1987). Verified against the Numdam record.
[LMFDB] LMFDB, Dirichlet character labels (Conrey labelling), https://www.lmfdb.org/Character/Dirichlet/Labels, accessed [date to be added]. See also arXiv:2002.04717, Section 3.2.
[PARI] PARI/GP, lfunzeros, for the planned cross-check.
