# Pre-registered before running (Stage 1: individual characters, modulus 630)

For each of the 143 nonprincipal characters chi mod 630: A_chi(I) = |sum over p in I, p not dividing 630, of chi(p)|^2 / pi_I
on the disjoint intervals I1 = (1e5, 1e6], I2 = (1e6, 1e7], I3 = (1e7, 1e8].

I-A (individual-level association): Spearman(A_chi(I2), log d) over the 143 characters is positive.
    Basis: the group-level association; this checks it at the character level.
I-B (conductor explains a minority of variance): R^2 of log A_chi(I2) on log d across the 143 characters is below 0.5.
    Basis: the within-conductor spread should be large if character-specific effects matter.
I-C (reality): real characters (values +/-1, 7 nonprincipal) are reported separately. No direction predicted.
I-D (replication across intervals): Spearman(A_chi(I2), log d) and Spearman(A_chi(I3), log d) are both positive.
written 2026-12-06T21:52:04Z
