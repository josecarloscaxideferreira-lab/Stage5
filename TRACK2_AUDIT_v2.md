# TRACK 2 AUDIT, VERSION 2 (code validation of held_out_observed_v1.py; NOT FROZEN; NOT ACCEPTED)

Scope. Code-validation checks only. No held-out observation, zero, verification status or prediction was computed or read. The only held-out information used is the list of eight held-out conductors, which is needed to check the supported inputs. Route not selected. G2 not granted. Stage 6 locked.

Artefacts: held_out_observed_v1.py (SHA-256 1c502858f82eddddf020e5f2ebf8e225ba14e5d64b6e11fd2f791cafe1e32f46); TRACK2_VALIDATION_v2.py; TRACK2_VALIDATION_v2_RESULTS.json; TRACK2_TEST_RESULTS_v1.json (version 1 tests T1 to T5).

## 1. Results
Version 1 tests: T1 development agreement (exact, maximum relative difference 0.0); T2 brute-force agreement at conductor 143; T3 prime endpoint; T4 exact prime-power boundary, with the change in J across 2^26 equal to chi(2)^26/26; T5 prime-table coverage (5,761,455 primes at most 1e8, equal to pi(1e8)).

Version 2 checks (all pass):
C1. The candidate's dl11 and dl13 tables equal independently enumerated index tables (generator 2 in both).
C2. All 99 primitive characters modulo 143 are multiplicative on every pair of units.
C3. Orthogonality sums are below 1.3e-13, and each of the 99 characters is nontrivial on the kernel of reduction modulo 11 and modulo 13 (primitivity).
C4. Conjugation negates the exponent vector (checked for all 99 characters and units).
C5. The candidate's character values equal the independent values at all 667 primes up to 5000 not dividing 143 (maximum difference 0.0).
M1. For held-out conductors, the counts from conductors and exponent vectors alone are 528 primitive characters, 8 real and 268 canonical classes, matching the protocol.
M2. For development conductors (every divisor of 1155 greater than 1), the counts are 479 primitive characters, 15 real and 247 canonical classes, matching the frozen list.
M3. The primes used by held-out conductors (3, 5, 7, 13) are all supported by the candidate's tables.

## 2. What changed from version 1
Version 1 test T2 used the candidate's own character values as its oracle, so it did not test the character convention. Version 2 builds the characters independently from enumerated residues (C1 to C5). For conductor 143, the character convention is therefore no longer shared between candidate and oracle.

## 3. Convention provenance
By source inspection, the candidate uses the same discrete-log tables and the same generator-2 convention for 13 as the held-out zero pipeline (stage6/heldout_pipeline.py, lines 9 to 16). The independent check confirms that the tables are correct for generator 2. It does not confirm that generator 2 is the frozen convention. That confirmation is the research owner's, against the frozen character definition. A different generator would relabel the classes, so the convention has to be pinned in the observation specification.

## 4. Shared assumptions that remain
The prime table (verified for count only, not for primality of each entry); the prime factorisation of conductors (a short trial-division routine used by both candidate and checks); the floating-point summation in the fast path (T1 and T2 show agreement but not a bound on rounding error at the full grid).

## 5. What these checks do not establish
- That the candidate is correct for held-out conductors. Conductor 143 is a test case, and the held-out conductors were checked only for prime support and counts.
- That the frozen character convention is the one implemented. That is an owner review item.
- That the held-out implementation is accepted, frozen or hashed into any manifest.
- Any held-out observation, zero, verification status or prediction.

## 6. Status
Candidate passes all version 1 and version 2 checks on permitted inputs. Not frozen. Not accepted. Remaining owner items: confirm the frozen character convention; review the implementation and oracle; confirm the observation specification. Option A/B not selected. G2 not granted. Stage 6 locked.
