# TRACK 2 STATUS, VERSION 1: CANDIDATE HELD-OUT OBSERVATION IMPLEMENTATION (NOT FROZEN; NOT ACCEPTED)

Route status. The route decision has NOT been made. Option B has NOT been selected. No amendment is in force. G2 is NOT authorised. No development predictions have been generated. No held-out observation has been computed.

## What exists
held_out_observed_v1.py (SHA-256 1c502858f82eddddf020e5f2ebf8e225ba14e5d64b6e11fd2f791cafe1e32f46): a candidate implementation of J, cnt and O for any primitive conductor, using the same statistic as the development code and the dl13 table (generator 2 modulo 13) used in the held-out pipeline. It has not been reviewed by the research owner.
TRACK2_TEST_RESULTS_v1.json (SHA-256 6fa41b6d0bc2351bdca160f51e2f9df3f039fd3fd8cb48db4ac6f8e563297420): the test record. Overall pass: True.

## Tests and results
T1 agreement with stored development values (eight classes, conductors 3 to 1155): PASS, maximum relative difference 0.0.
T2 agreement with an independent brute-force computation for conductor 143 (not in the held-out pool), at 12 grid points and three characters: PASS.
T3 prime endpoint (x = 99991, a prime): the prime is in J(x) and excluded from cnt(x), in both implementations: PASS.
T4 exact prime-power boundaries (2^26, 3^16, and the values just below): both implementations agree: PASS. A direct check shows that the change in J across x = 2^26 equals the single term chi(2)^26/26 in both implementations, so the boundary is handled exactly.
T5 prime-table coverage: exactly 5,761,455 primes at most 1e8: PASS.

## What these tests do not establish
- The character convention for conductors divisible by 13 (generator 2 modulo 13) is shared by the test oracle and the candidate. The oracle checks summation, cutoffs, endpoints and counts; it does not independently verify the character definition. That verification belongs to the owner's review of the frozen character convention.
- The tests use conductors outside the held-out pool. They establish the implementation on non-held-out inputs, not on held-out conductors.
- No held-out observation has been computed, and none has been compared with any value.
- The candidate is not accepted. Acceptance requires the owner's review, the freeze and hashing of the implementation, and an explicit authorisation.

## Relation to Option B
The Option B leakage conditions remain in force. Held-out verification records already exist and must not enter the choice of D3. These tests were run on development values and on a non-held-out conductor, and their results do not feed into D3.

## Status
Candidate implementation with passing tests on permitted inputs. Not frozen. Not accepted. G2 not authorised. Stage 6 locked.
