# Stage 6 protocol amendment v6 (applies to v4 and v5; DRAFT pending approval)

## 1. Zero-search range (corrected per review)
For each nominal height H in {100, 150}, compute zeros of both L(s, chi) and L(s, conj chi) with stage6/zeros_v2.py to H + 0.09.
Use only zeros with 0 < t <= H + 0.07 for the selection and matching rules below. The extra 0.02 is a margin, so that the boundary behaviour of the search cannot affect the distance check for zeros near H + 0.07.
Reason: the candidate heights reach H + 0.05, and the distance condition needs zeros up to 0.02 beyond that.

## 2. Height selection (H_eff), with both zero lists
H_eff(chi) is the first value in H, H+0.01, H+0.02, ..., H+0.05 whose distance from every zero of the chi list and of the conj-chi list, in (0, H + 0.07], is at least 0.02.
One H_eff serves both lists. The predictor uses chi-zeros and conj-chi-zeros with t <= H_eff. The tail integrals start at H_eff.
If no candidate qualifies, the class is NOT VERIFIED (reason: no admissible height).

## 3. Count matching: the contour equals the predictor region
The argument-principle contour has top edge exactly H_eff, bottom edge t = 0.1, and sides sigma = -0.1 and sigma = 1.1. It is not moved above H_eff.
So the counted region (0.1, H_eff] is the predictor region for both lists. No band beyond H_eff is counted, and none is needed.
The count is compared with the number of zeros in (0.1, H_eff] in the same list, and for both chi and conj chi.

## 4. Per-character record (required fields)
For each character and each nominal H:
- conductor, exponents, parity, is_real;
- nominal H and selected H_eff;
- nearest zero below and above H_eff, for both lists (value and distance);
- number of chi-zeros and conj-zeros included in the predictor (t <= H_eff);
- numerical argument-principle count for chi and for conj chi;
- maximum phase change between consecutive samples, for chi and for conj chi;
- lowest zero of each list (must exceed 0.1);
- status VERIFIED or NOT VERIFIED, and the reason if NOT VERIFIED.
A class is VERIFIED for a given H only if: the count is within 0.05 of an integer and equals the included zero count, for both lists; the maximum phase change is below 0.5 rad for both lists; the lowest zero exceeds 0.1 for both lists; and H_eff exists.
For real characters chi and conj chi coincide; the two lists are then identical and are recorded once, with the note.

## 5. Numerical standard (unchanged from v5, restated)
Step 0.02 on all four edges, corners counted once; np.unwrap on the concatenated samples; tolerance 0.05 of an integer; phase limit 0.5 rad. This is a numerical argument-principle count, not a rigorous certificate.

## 6. Pending before the held-out run
- C0 (evaluator against a high-precision reference) must be extended to heights up to 150.09 for the held-out conductors. The earlier C0 check covered heights up to 145 only. Until this is done, counts above 145 are not verified by C0.
- The held-out run begins only after v6 is approved.
