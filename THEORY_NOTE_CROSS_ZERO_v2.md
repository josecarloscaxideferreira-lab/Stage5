# THEORY NOTE: CROSS-ZERO TERMS, SCALE AND PHASE (version 2; supersedes version 1)

Status. Theoretical analysis and audit of indicative pilot evidence. No decision, freeze, authorisation or Stage 6 computation. Predictions remain locked. Conductor 35 is not used. Labels: [Proved] derived; [Checked] reproduced by THEORY_AUDIT_v2.py or THEORY_CHECKS_v1.py; [Read] verified by reading code, not executed; [Indicative] pilot only; [Hypothesis] to be tested.

## What changed from version 1
1. The identity E[Delta] = E[u^2] was stated under a condition written as E[u eps] = 0 in a beta-model. The exact general identity is now Delta = u^2 + 2 u e_F, so E[Delta] = E[u^2] holds if and only if E[u e_F] = 0. Unbiasedness of F is not sufficient; orthogonality of u and e_F is required. Observation-by-observation e_F = 0 is sufficient.
2. The discriminator is now stated in terms of the F residual: regress e_F on u. F-correct predicts slope 0; D-correct predicts slope -1. Regressing e_D on u gives slope 1 plus the same F slope, so it carries no independent information.
3. The conductor-only invariance claim is now proved and stated precisely. Within-conductor centred slopes are invariant to conductor-level constants. Pooled regressions require conductor fixed effects.
4. The pilot correlation of 0.993 and slope of 1.04 from version 1 were computed on relative diagonal error against cross share. They are superseded. The protocol-consistent figures are in the audit record.
5. The reported r = 0.990 is reproduced on frozen-style weighting. The scale-free criterion still requires full prospective specification.
6. Claims about how Stage 6 would fare are now explicitly conditional on Stage 6 values that are not yet known.

## 1. Definitions (PROTOCOL_STAGE6_DRAFT_v4, sections 3 and 4)
J_chi(x) = sum over p^k <= x, p not dividing d, of chi(p)^k/k; O_chi = grid mean of |J(10x) - J(x)|^2 log x / cnt(x) over 600 log-spaced x in [1e5, 1e7]. Delta_rho(x) = li((10x)^rho) - li(x^rho); A(x) = sum over rho of Delta_rho(x). M_F = grid mean of |A|^2 log x / cnt; M_D = grid mean of sum of |Delta_rho|^2 log x / cnt; T is a common tail term. P_F = M_F + T; P_D = M_D + T; e_M = log(O / P_M); Delta = e_D^2 - e_F^2.

## 2. Finite-window expression and convention [Proved; Read]
Unchanged from version 1. J(10x) - J(x) equals minus the sum over zeros of Delta_rho(x), plus trivial-zero and remainder terms. Constants in psi cancel exactly in the increment. The zero set is Z_H(chi) = {1/2 + i gamma : gamma in Gamma+(chi)} union {1/2 - i gamma : gamma in Gamma+(bar chi)}. The frozen predictor (frozen/predict_stage5.py, line 30) implements this set. The phrase "both conjugates" in the protocol draft is ambiguous and should be reworded. A numerical invariance test M_F(chi) = M_F(bar chi) on a small modulus is still to be run.

## 3. Energy weights and the window kernel [Proved; Checked]
Unchanged from version 1. Each zero contributes w(gamma) = (11 - 2 sqrt(10) cos(gamma log 10)) / (9 (1/4 + gamma^2)) to the normalised diagonal, so low-lying zeros dominate. Cross terms carry the window kernel K_W(omega), approximately sinc(omega W / 2) with W = log 100. The kernel was checked numerically against the protocol's grid, and its first zero is at 2 pi / W, about 1.36.

## 4. Scale versus phase [Proved]
Unchanged from version 1. A global unimodular factor and an additive constant leave |A|^2 unchanged, a real scalar multiplies it by lambda^2, and zero-dependent phases change the cross terms. Within one window, close-pair phases act as a level. Scale and phase are separated by within-conductor variation or by dependence on window location.

## 5. Exact identities and their conditions [Proved; Checked to 1e-19 on the pilot]
Let u = log(P_F / P_D). Since e_D - e_F = u, we have e_D = u + e_F, and therefore
Delta = u^2 + 2 u e_F exactly.
Taking expectations, E[Delta] = E[u^2] + 2 E[u e_F].
Let b = E[u e_F] / E[u^2] be the through-origin slope of e_F on u. Then E[Delta] = E[u^2] (1 + 2 b) exactly.

Consequences:
(a) If e_F is orthogonal to u, that is E[u e_F] = 0, then E[Delta] = E[u^2]. This holds if e_F = 0 observation by observation. Unbiasedness of F is not sufficient.
(b) If D is exact, e_F = -u + eps, so b = -1 and E[Delta] = -E[u^2].
(c) Pointwise, Delta is at most e_D^2, so E[Delta] <= E[e_D^2] exactly.
(d) Level pitfall. E[u e_F] = Cov(u, e_F) + E[u] E[e_F]. A nonzero mean level residual of F, combined with a systematic sign of u, shifts E[Delta] with no phase information. The common-shift variant removes the global level of e_F. Within-conductor centring removes conductor-level bias.

## 6. Discriminating prediction, corrected [Proved; Indicative]
Regress e_F on u. Under F-correct, b = 0. Under D-correct, b = -1. Regressing e_D on u gives slope 1 + b, so it carries the same information and is not an independent test.

Invariance [Proved]. Suppose a conductor-level constant kappa_q is added to log P_D within conductor q. Then u shifts by kappa_q, and e_D shifts by minus kappa_q, while e_F is unchanged. Within-conductor centred variables are therefore unchanged, and the within-conductor slope is invariant to such constants. Pooled regressions require conductor fixed effects.

Pilot values (Section 7) give pooled slope -0.029 with standard error 0.023 on 18 classes, and within-conductor slope -0.017 with standard error 0.041 on 8 distinct pairs. Both lie near 0 and far from -1. These are indicative, not a test.

## 7. Pilot audit (indicative; modulus 1155; Stage 5 inputs)
The pilot output reproduces exactly from the unchanged script (AUDIT_RECORD_PILOT_v1.md, section A). The pilot contains 20 records but 18 distinct classes, because conductors 5 and 35 each carry two identical records. Under the frozen weighting, with log residuals and equal class weight:
- r = 0.9897 on 18 classes (0.9892 on 20 records; 0.9905 on relative errors over 18 classes).
- Mean Delta = 0.002612 on 18 classes, which is 0.390 times delta_abs = 0.0066950868. On 20 records it is 0.354 times.
- E[u^2] = 0.002774, and the identity E[Delta] = E[u^2](1 + 2b) holds with b = -0.0291.
- All 10 conductors have positive mean Delta on the deduplicated classes. The pilot conductors are not the frozen eight strata, so this is descriptive.

## 8. Threshold scale, corrected
Under F-correct (b = 0), meeting delta_abs = 0.0066950868 requires E[u^2] at least delta_abs, that is RMS(u) at least 0.0818. On the pilot, E[u^2] is about 0.0028, so the absolute threshold is about 2.4 times that.

Whether criterion A fails in Stage 6 is not established. It depends on the Stage 6 values of E[e_D^2] and E[u^2], which will be known only after predictions exist. The bound E[Delta] <= E[e_D^2] shows that criterion A cannot be met in Stage 6 if E[e_D^2] is below delta_abs. That is a conditional statement, and whether the condition holds in Stage 6 is open.

Withdrawal. The recommendation c = 0.05 (delta_abs = 0.0066950868) recorded in the D3 support record, pending decisions v11 to v14, and the director decision record remains withdrawn pending director review. Its scale is not matched to E[Delta] or E[u^2].

## 9. The scale-free criterion, specified
r = E[Delta] / E[e_D^2] = 1 - E[e_F^2] / E[e_D^2], with E over the classes that enter the frozen comparison. It is the fraction of D's squared log error that F removes. Under F-correct r approaches 1; under D-correct r is at most 0. Its numerator and denominator are the protocol's own statistics, so it needs no conductor-only anchor. Its prospective specification must fix:
- class weighting: equal weight per VERIFIED canonical class (D1), as in the frozen comparison;
- error definition: log residuals e_M = log(O / P_M);
- denominator: E[e_D^2] over the same classes, with a rule for a zero or near-zero denominator (undefined r);
- stratum aggregation: equal stratum votes, with the six-of-eight H1 condition handled explicitly;
- threshold r_min: a scientific judgement, which this note does not recommend;
- reporting: the absolute mean Delta and its standard error must be reported alongside r.
Adopting r changes the criteria and must be decided before predictions are computed.

## 10. Conductor 35 [Hypothesis; no data used]
Unchanged from version 1. H1 (convention) is tested by class invariance on a small modulus, without conductor 35. H2a (constant terms) is excluded by Section 2. H2b (tail-energy model error) appears as a conductor-level level residual, absorbed by conductor fixed effects. H3 (genuine phase mismatch) appears as a within-conductor slope of e_F on u different from 0. Conductor-35 data may be used only with director authorisation and may not alter any criterion.

## 11. Open items
- Run the class-invariance test for the convention on a small modulus.
- Verify numerically that head-tail cross terms are small (estimated, not verified).
- Compute the within-conductor slope on the frozen Stage 6 population only after predictions exist and under a pre-specified design.
- Specify the scale-free criterion prospectively, as in Section 9, if the director wishes to consider it.
- Decide whether the protocol wording "both conjugates" is corrected.
