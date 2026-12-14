# WITHDRAWAL NOTICE: c = 0.05 AND delta_abs = 0.0066950868 (applies to all readers, including branch 1014)

## What is withdrawn
The recommendation of c = 0.05 and the absolute threshold delta_abs = 0.0066950868 as a basis for D3. It is NOT an adopted threshold, and it must not appear in any runbook, decision note or criteria document as a current value.

## Why
The theory note (THEORY_NOTE_CROSS_ZERO_v2, sections 6 and 8) shows that Delta = u^2 + 2 u e_F, so E[Delta] = E[u^2] when e_F is orthogonal to u, and E[Delta] is at most E[e_D^2] exactly. A threshold of 0.0067 needs an RMS cross-term effect of about 8.2 percent under F-correct. On the modulus-1155 pilot, the mean Delta is about 0.39 of this threshold. The threshold is anchored to the conductor-only model's error (0.1339), which measures a different quantity.

## What remains valid
The anchor calculation is a reproducible descriptive number: the mean squared log residual of the frozen conductor-only model over the 247 development classes is 0.1339017351 (ANCHOR_CALCULATION_v1.py, output SHA-256 f02254c125d0921f...). Its use as a threshold basis is withdrawn. The divisor sensitivity (n, n-1, n-2) is unchanged as a description.

## Status
The withdrawal stands pending director review. No threshold is adopted. No G1 freeze is implied. G2 is not authorised.

## Documents that present c = 0.05 without a visible withdrawal (superseded by this notice)
| Document | SHA-256 (first 16) |
|---|---|
| GOVERNANCE/ANCHOR_EXTERNAL_CHECKLIST_v1.md | `77f229a84fb342c9` |
| GOVERNANCE/ANCHOR_REPRODUCIBILITY_v1.md | `48a336a8e277d2ee` |
| GOVERNANCE/DIRECTOR_DECISION_RECORD_v1.md | `1ae6e5cbb8860b89` |
| GOVERNANCE/DIVISOR_RECORD_v1.md | `b5d945ffd88ccbff` |
| GOVERNANCE/PENDING_DIRECTOR_DECISIONS_v11.md | `d40383af4997fddd` |
| GOVERNANCE/PENDING_DIRECTOR_DECISIONS_v12.md | `e519ebbf3bb377ff` |
