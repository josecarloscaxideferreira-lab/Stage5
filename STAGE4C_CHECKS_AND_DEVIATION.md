# Stage 4c: checks C1 and C2, and a proposed formula correction (deviation report)
# Status: Stage 4c halted after C2. No predictions, no S0, no observed statistics computed.

Frozen files: v2 sha256 a32a32ca...f678; v3 sha256 1d272ef2...7716 (see FROZEN_HASH_4C_v3.txt).

C1 (reproduce stored zeros through height 100): PASS.
   All 40 L-functions (20 characters and their conjugates) reproduce the stored zeros exactly (max difference 0).
   Caveat: this shows the computation is deterministic and matches itself. It is not an independent check.

C2 (zero counts at heights 100 and 150 against N_chi(T), frozen v3 formula N = theta/pi + 1, tolerance |S| <= 2):
   FAIL for 1 of 80 checks: character 18, chi, T = 150, S = -2.10.
   Mean S over the 80 checks = -1.03.

Diagnosis (after the fact): the "+1" in the frozen formula is the contribution of the pole of zeta(s) at s = 1 (Riemann-Siegel form).
   Nonprincipal primitive Dirichlet L-functions have no pole, so the correct count is N_chi(T) = theta_chi(T)/pi + S(T,chi), with no +1.
   Under that corrected formula (post hoc diagnostic, computed from the same stored zero counts):
     mean S = -0.03; all 80 checks within |S| <= 2 (range -1.10 to 1.67).

Deviation. The correction was identified after the C2 result was seen. It does not change any threshold, but it changes the formula used
   to judge C2. Under the frozen rules this must be reported as a deviation, and it should not be applied without approval.

Options for the reviewer:
  (a) Approve a v4 that removes the +1 with the derivation above, freeze it with a new checksum, and rerun C2 as a documented amendment.
  (b) Keep v3. C2 is recorded as a failure (1 of 80), and Stage 4c is halted under the frozen rule.
  (c) Other.
Zeros through height 150 for all 40 L-functions are saved in zeros150/ (prediction-side; no observed prime sums used).
