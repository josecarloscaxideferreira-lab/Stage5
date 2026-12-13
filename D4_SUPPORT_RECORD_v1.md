# D4 SUPPORT RECORD, VERSION 1 (decision support only; no threshold selected)

Purpose: a sampling-scale reference for the standardised effect d = mean(Delta) / s(Delta). It is not a significance threshold, not a power analysis, and not evidence that a given d_min is reliably detectable.

## Definition of the figure used
- Approximate standard error of d under independence of classes and approximate normality of class-level Delta: SE(d) ~ sqrt((1 + d^2/2) / n).
- n = 245, the number of VERIFIED classes in the primary held-out population. The figure 268 is the canonical count and includes 23 NOT VERIFIED classes; it is not the primary sample size.
- Values: d = 0.2 gives SE ~ 0.0645; d = 0.3 gives SE ~ 0.0653; d = 0.5 gives SE ~ 0.0678.
- Reference scales for comparison (not the quantity above): 1/sqrt(245) = 0.0639; 1/sqrt(268) = 0.0611.
- An earlier figure of approximately 0.065 in the decision note of version 1 used the same formula at n = 245, which gives values of about 0.0645 to 0.0677 for d between 0.2 and 0.5. This record supersedes that figure's description.

## Assumptions and why they are optimistic
- Independence of class-level Delta. The 245 classes are not independent: they cluster in eight conductor strata, and conjugate pairs share information. The effective sample size is smaller than 245 by an unknown design effect.
- Approximate normality of Delta. The distribution of class-level Delta is not known until G2 produces development predictions, and it may be heavy-tailed.
- Between-class variation in the true effect is not modelled. The formula describes sampling variation of an estimate, not the distribution of effects across classes.

## What this does and does not show
- The formula gives a rough sampling scale at the held-out size. At d = 0.2, the ratio of d to its approximate standard error is about 3.1. That ratio is not a significance test, and it does not establish that a d of 0.2 would be detected.
- Power depends on the class-level distribution of Delta, its between-class variation and the stratum dependence. None of these is available before G2. A power analysis requires them.

## Threshold status
No numerical threshold is selected in this record. The recommendation received for d_min is recorded in PENDING_DIRECTOR_DECISIONS_v11.md and is not adopted here.
