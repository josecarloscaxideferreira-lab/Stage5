# 630-cycle experiment: verification of the document and results to 100,000

## Verification of the document's claims
- Block-by-block tens-digit table (16 blocks, 1 to 10,000): all entries match the computed counts exactly.
- Total primes > 7 to 10,000: 1,225 (pi(630) = 114, so block 1 has 110). Confirmed.
- Six-digit total {0,2,3,5,6,7}: 742 of 1,225 = 60.6%. Confirmed. Uniform expectation 735.
- Tens-digit chi-square over 10 digits (1,225 primes): 1.16 with 9 df. Tens digits are uniform.
- 630 = 2 * 3^2 * 5 * 7 and 630 mod 100 = 30, so adding 630 shifts the tens digit by 3 mod 10.
  Tens-digit sequence from 151 is 5, 8, 1, 4, 7, 0, 3, 6, 9, 2, 5. Confirmed.
- Units mod 630: 144. Confirmed.
- Errors in the document: 100,000 / 630 gives 158 complete blocks plus a partial block of 460 numbers,
  not 159 complete blocks. The proposed table has 100 columns, which does not match 159 blocks.

## Pre-registered predictions and outcomes (PREDICTION_630.md)
Q1 (chi-square over 144 residue classes mod 630, 143 df; predicted 143 +/- 51): observed 27.2. FAIL.
   Classes are more uniform than the Poisson-type spread the prediction assumed. Class counts range from 57 to 76.
Q2 (block heterogeneity of the six-digit share, 158 df; predicted 158 +/- 53): observed 86.2. FAIL.
   Again more uniform than the prediction assumed. Overall six-digit share at 1e5 is 0.6004.
Q3 (tens-digit chi-square, 9 df; predicted below 21.7): observed 1.94. PASS.

## Reading
- No residue class mod 630 is more productive than another beyond a small fluctuation.
- The six-digit share is 60.0% at 1e5, the uniform value, and it does not vary across blocks more than
  noise would allow. The six-digit selection is not supported.
- Both failed predictions rested on a Poisson-type variance assumption. Prime counts in residue classes
  are more regular than that. Deviations of class counts from equality come from the zeros of the
  L-functions for characters mod 630, and at x = 1e5 those are small. I have not checked the literature on
  the variance of prime counts across classes, so this is an interpretation, not a cited result.
- None of this predicts individual primes. The sieve filters composites only up to the square root of x,
  and the parity barrier limits what divisibility rules can achieve.
