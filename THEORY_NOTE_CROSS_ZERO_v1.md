# THEORY NOTE: CROSS-ZERO TERMS, SCALE AND PHASE (version 1)

Status. Theoretical analysis only. This note makes no decision, freezes nothing, authorises nothing, and computes no predictions, development quantities or held-out values. Stage 6 remains locked. Conductor 35 is not used. The pilot numbers are indicative: modulus 1155, n = 20, from Stage 5 outputs. Labels: [Proved] derived; [Checked] reproduced by THEORY_CHECKS_v1.py; [Read] verified by reading code, not executed; [Indicative] pilot-scale only; [Hypothesis] to be tested.

## 1. Definitions used (PROTOCOL_STAGE6_DRAFT_v4, sections 3 and 4)
- J_chi(x) = sum over p^k <= x, p not dividing d, of chi(p)^k/k, with k up to 26. Equivalently J(x) = sum over n <= x of Lambda(n) chi(n)/log n.
- O_chi = grid mean of |J(10x) - J(x)|^2 log x / cnt(x), over 600 log-spaced x in [1e5, 1e7].
- Delta_rho(x) = li((10x)^rho) - li(x^rho); A(x) = sum over rho of Delta_rho(x).
- M_F = grid mean of |A|^2 log x / cnt; M_D = grid mean of sum of |Delta_rho|^2 log x / cnt; T is a common tail term.
- P_F = M_F + T; P_D = M_D + T; e_M = log O - log P_M; Delta_chi = e_D^2 - e_F^2.

## 2. Finite-window expression
Proposition 1 [Proved]. For primitive chi and the increment over (x, 10x],
J(10x) - J(x) = - sum over rho in Z_H(chi) of Delta_rho(x) + E_triv(x) + R_H(x),
where Z_H(chi) is the set of zeros of L(s, chi) with |gamma| <= H, E_triv collects the trivial-zero terms, and R_H is the truncation remainder.

Proof sketch. Since J has weights Lambda(n)/log n, J(y) - J(x) is the Stieltjes integral of dpsi(t, chi)/log t over (x, y]. The explicit formula gives psi(t, chi) = - sum over rho of t^rho/rho + c_chi + trivial terms + remainder. The constant c_chi has zero differential, so it drops out exactly. For each zero term, d/dt li(t^rho) = t^(rho-1)/log t, so the integral of the zero part is minus the sum of Delta_rho.

Constants. The constant in psi cancels exactly in the increment. No omitted constant term can therefore account for a discrepancy in the protocol's observable.

Trivial zeros. Their contributions are of order 1/x relative to the zero sums, which is negligible for x >= 1e5.

Convention [Proved]. Z_H(chi) is the union of {1/2 + i gamma : gamma in Gamma+(chi)} and {1/2 - i gamma : gamma in Gamma+(bar chi)}, where Gamma+(psi) is the set of positive ordinates of L(., psi). The negative-ordinate zeros of L(s, chi) are conjugates of the positive zeros of L(s, bar chi), not of L(s, chi).

Code [Read]. frozen/predict_stage5.py (line 30) builds gam = concat(chi zeros, minus conj zeros) and rho = 1/2 + i gam. That is the set above, so the frozen predictor implements the correct convention. The sums for M_F and M_D run over the zeros of L(s, chi) with |gamma| <= H, as the protocol requires.

Wording [Proved]. The protocol phrase "both conjugates" is ambiguous. Read as the union of Gamma+(chi) with its conjugates, it would insert zeros of L(s, bar chi) as zeros of L(s, chi) for nonreal chi, which is wrong. Recommended wording: "both signs of the ordinate for L(s, chi), with negative ordinates taken from the positive zeros of L(s, bar chi)."

Testable invariant [Proved]. Under the correct set, A(bar chi) = conj A(chi), so M_F(chi) = M_F(bar chi) and M_D(chi) = M_D(bar chi). Under the wrong union, A is real for every chi and the invariance fails. A numerical invariance test on a small modulus is recommended. It has not been run.

## 3. Energy weights and the window kernel
Diagonal weights [Proved]. Under RH, |Delta_rho|^2 is approximately x |10^rho - 1|^2 / (|rho|^2 log^2 x), and |10^rho - 1|^2 = 11 - 2 sqrt(10) cos(gamma log 10). Normalised by log x / cnt, each zero contributes
w(gamma) = (11 - 2 sqrt(10) cos(gamma log 10)) / (9 (1/4 + gamma^2)),
which does not depend on x. Low-lying zeros dominate: w(0.1) / w(5) is about 97.

Cross terms [Proved, to leading order in 1/log x]. Using |A|^2 minus the sum of |Delta|^2 equal to 2 Re of the sum over pairs rho < rho' of Delta_rho times conj(Delta_rho'),
M_F - M_D = (2/9) Re of the sum over pairs of c(rho, rho') K_W(gamma - gamma') exp(i (gamma - gamma') L_c),
where c = (10^rho - 1) conj(10^rho' - 1) / (rho conj(rho')), L_c is the centre of the log window, and K_W(omega) is the grid mean of exp(i omega (L - L_c)), which is approximately sinc(omega W / 2) with W = log 100 = 4.6052.

Kernel check [Checked]. The grid mean agrees with |sinc(omega W/2)| to about three decimal places. The first zero is at omega = 2 pi / W = 1.3644.

Consequence [Proved]. Pairs with |gamma - gamma'| at or above about 1.36 are suppressed by the window. The surviving pairs are close pairs. Within one window they act as a level, but they differ from character to character and vary with window location through exp(i omega L_c). M_D and T are independent of L_c to leading order, so only F depends on window location.

## 4. Scale versus phase
| Transformation | Effect on |A|^2 | Class |
|---|---|---|
| Global unimodular factor e^(i theta) A | none | trivial |
| Real scalar lambda A | multiplied by lambda^2 | scale |
| Additive constant in psi | none, exactly | trivial |
| Conductor-level constant in the log prediction | shifts the level m_q | scale (level) |
| Zero-dependent phase e^(i phi_rho) Delta_rho | changes cross terms | phase |
| Window shift L_c | changes cross terms through exp(i omega L_c) | phase across windows |

Within the protocol's single window, close-pair phases behave as a level shift. One window therefore cannot separate scale from phase. The two can be separated by character-to-character variation within a conductor, or by dependence on window location.

## 5. The key identity and its consequences
Let u = log(P_F / P_D) and m = log O - (log P_D + log P_F)/2. Both are computed from zeros and observations.

Identity [Proved; checked, maximum error 8.0e-15]. Delta = e_D^2 - e_F^2 = 2 u m exactly. So F is better than D on a character if and only if u and m have the same sign.

General response [Proved; checked, maximum error 1.0e-16]. Suppose log O = log P_D + beta u + eps, with E[eps u] = 0. Then Delta = (2 beta - 1) u^2 + 2 u eps, and E[Delta] = (2 beta - 1) E[u^2].

Consequences:
(a) Second order. If F is correct (beta = 1), E[Delta] = E[u^2] = E[(log P_F - log P_D)^2]. The statistic is second order in the phase effect. A 1 percent phase effect gives E[Delta] of order 1e-4.
(b) Exact bound. E[Delta] is at most E[e_D^2], because E[e_F^2] is nonnegative. If E[e_D^2] is below delta_abs, criterion A cannot be met, whatever F does. [Proved]
(c) Level-bias pitfall. E[Delta] = 2 Cov(u, m) + 2 E[u] E[m]. A nonzero mean level residual, combined with a systematic sign of u, can produce an apparent F advantage with no phase information. The common-shift variant removes the global level. Within-conductor centring removes conductor-level bias. [Proved]
(d) Standard deviation. When u is heavy-tailed, SD(Delta) is governed by u^2 rather than by the residual noise, so d is not simply RMS(u) / (2 SD(eps)). The pilot confirms this. [Proved, with pilot evidence]

## 6. Threshold scale
Under F-correct, meeting delta_abs = 0.0066950868 requires E[u^2] at least delta_abs, that is RMS(u) at least 0.0818, or about 8.2 percent.

Pilot evidence [Indicative, modulus 1155, n = 20]:
- RMS cross-term share 4.86 percent; median 0.94 percent; mean share squared 0.00236.
- Mean e_D^2 = 0.00261; mean e_F^2 = 0.000026; mean Delta = 0.00258, which is 0.39 times delta_abs.
- Standardised effect d = 0.56.
- diag_error against cross_share: correlation 0.993, slope 1.04, RMS residual 0.0058.
- Relative error reduction r = 1 - mean e_F^2 / mean e_D^2 = 0.990.

Interpretation. The pilot is consistent with beta close to 1: F tracks the observed values, and D's error is the phase term. Mean Delta is close to mean share squared, as the identity predicts for beta = 1. But the absolute threshold is about 2.6 times the pilot mean Delta. At pilot scale, criterion A fails while d passes. The most likely category under the criteria is B, F better but below the margin.

Why the anchor is the wrong yardstick. delta_abs = c times MSE_C, where MSE_C is the squared error of the conductor-only model (about 0.134). The scale of Delta is the squared error of D, or equivalently the cross-term energy, which is about 1e-3 at pilot scale. An anchor based on C's error measures a different quantity.

Correction to earlier advice. The records D3 support, pending decisions v11 to v14, and the decision record all carry c = 0.05 (delta_abs = 0.0066950868) as a recommendation. On this analysis that choice would make criterion A unattainable at pilot scale. The recommendation is withdrawn pending director review.

## 7. A scale-free alternative
Define r = E[Delta] / E[e_D^2] = 1 - E[e_F^2] / E[e_D^2]. This is the fraction of D's squared log error that F removes. Under F-correct, r = 1; under D-correct, r is at most 0. It needs no conductor-only anchor and no dispersion estimate, and both its numerator and denominator are the protocol's own statistics. The threshold r_min is a scientific judgement, and this note does not recommend a value. Adopting r would change the criteria, so it must be decided before predictions are computed. The director should also specify how the denominator behaves if it is small.

## 8. Discriminating prediction
Model F predicts, from zeros alone and before any prime data are used, that log O - log P_D = u + eps. Regressing (log O - log P_D) on u therefore gives slope 1. Model D, and any conductor-only rescaling, predicts slope 0 on u, because u is absent from D. Conductor-level constants shift only the intercept, so the slope is immune to tail-model error and to C-type rescaling. A within-conductor regression with conductor fixed effects isolates the phase term.

Model F also predicts a magnitude: E[e_D^2] is approximately E[u^2].

The pilot gives slope 1.04 against cross-term share. This is indicative only and is not evidence for Stage 6. The power of the slope test depends on the residual noise and on the spread of u, and must be computed before the test is run.

## 9. Conductor 35 as a quarantined diagnostic
No conductor-35 data have been used. The hypotheses have different signatures.

| Hypothesis | Predicted signature | Test (not run) |
|---|---|---|
| H1: convention error | Class invariance fails: M_F(chi) differs from M_F(bar chi); A is nearly real | Invariance check on any small modulus |
| H2a: constant or trivial term | Excluded by Proposition 1 | None needed |
| H2b: tail-energy model error T | A level residual, constant across characters of the same conductor; absorbed by C | Conductor-level level residual |
| H3: genuine phase mismatch | Slope of (log O - log P_D) on u differs from 1 within the conductor, or its sign varies within the conductor | Within-conductor slope |

H1 can be tested without conductor 35. Conductor-35 data may be used only with director authorisation, and they may not alter any criterion.

## 10. Open items
- Run the convention invariance test on a small modulus.
- Check numerically that the head-tail cross terms are small. This note estimates that they are, but does not verify it. The estimate also assumes the remainder R_H behaves as its mean-square tail energy.
- Decide whether delta_abs should be replaced by a scale-free criterion before predictions are computed. That is a criteria change for the director.
- Specify the within-conductor slope test and its power calculation before any data are examined.
- The pilot is modulus 1155 with n = 20. The Stage 6 scale is unknown until predictions exist, and predictions remain locked.
