# OWNER AND DIRECTOR ACTIONS BEFORE A COMPUTATION READINESS CALL (checklist; nothing here is recorded as done)

Readiness is a technical condition plus a governance condition. The technical items below are the owner's. The governance items are the director's. Conditional permission stated in conversation is not an entry in any record; it becomes one only when the director enters it in writing.

## Technical items
T1. Confirm the frozen character convention. The candidate uses generator 2 modulo 11 and modulo 13, matching stage5_code.py dl11 and heldout_pipeline.py dl13. Confirm this is the frozen convention, or state the correct one. Evidence: TRACK2_VALIDATION_v2_RESULTS.json (C1 to C5). Result: ______________________
T2. Prime-table integrity. Complete (TRACK2_NUMERICS_AUDIT_v1.md, section 1). Owner acknowledgment: ______________________
T3. Numerical error bound. Complete with caveats (section 2 and 3). Owner acceptance of the caveats, including the empirical scope: ______________________
T4. Review and freeze the observation specification and implementation. Owner review of OBSERVATION_SPEC_CANDIDATE_v1.md and held_out_observed_v1.py. Freeze and hash both, with the test record and the audit reports: ______________________

## Governance items (director)
G-1. Record the route: Option A (G1 before G2) or Option B (conditional amendment, in force before G2). Decision: ______________________
G-2. If Option B: sign the amendment. The draft is SEQUENCING_AMENDMENT_DRAFT_v1.md and must be revised to state the development-only statistic, its aggregation and whether the threshold is absolute or relative, and the leakage prohibitions in DECISION_LOGIC_ROUTES_v2.md. Signature: ______________________
G-3. If Option A: decide D3 to D5, issue criteria v1.3, build candidate v8, and freeze G1 before G2. Status: ______________________
G-4. Written G2 authorisation naming: the route; the frozen observation specification (hash); the frozen implementation (hash); the test record (hash); the development class list (hash f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1); the calibration script v1.5 and verifier v1.9 (hashes); the zero inputs; the settings fingerprint; and the exclusion of all held-out inputs. Director entry: ______________________   Date (UTC): __________

## Readiness call
Ready to compute only when T1 to T4 and G-1 to G-4 are all entered. Until then the accurate status is: technical items T2 and T3 complete; T1 and T4 open; governance items open.
