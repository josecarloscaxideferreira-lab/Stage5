# DECISION LOGIC: ROUTE CHOICE FOR G2 (prepared for the director; NOT A DECISION)

Question for the director. Does the director keep the original G1-before-G2 sequence (Option A), or explicitly approve the conditional sequencing amendment (Option B)?

## What each route permits
| Step | Option A | Option B |
|---|---|---|
| Criteria v1.3 | After D3 to D5 are decided | Amendment defines the sequencing |
| Candidate v8 and G1 freeze | Required before G2 | Waived or modified by the amendment |
| Observation specification frozen | Before G2 | Before G2 |
| G2 authorisation | After G1 freeze | Before D3 is fixed |
| Development predictions | After G2 authorisation | After G2 authorisation |
| D3 fixed from | Prospective justification (anchor on frozen C baseline, or external standard) | Development-only dispersion of the relevant statistic |
| Held-out predictions | After every applicable freeze | After D3 and all held-out rules are frozen |

## Scientific consideration the director should weigh
Under Option A, D3 is fixed before the scale of the squared-error difference is known. The theory note shows that E[Delta] is at most E[e_D^2], and that E[Delta] equals E[u^2] under F-correct. The conductor-only baseline sets the anchor on a different scale. The scale that matters can only be measured from development predictions, which exist only after G2. Under Option B, D3 is fixed from that scale, which makes the threshold scientifically meaningful, but the sequencing is changed.

## Conditions any Option B amendment must state
1. Which development data may be inspected: the stored development observations and development predictions, and no held-out data of any kind.
2. How dispersion is computed: the statistic, the weighting, and the population, all specified in advance.
3. How D3 is fixed: the rule, and the value it produces, both recorded before any held-out prediction exists.
4. A prohibition on using held-out outcomes or predictions in choosing D3.
5. Whether the director keeps a veto if the resulting threshold is judged scientifically unsuitable, and how that veto is exercised.
6. The G2 authorisation must name the frozen code, zero inputs, configuration and observation specification.

## Shared prerequisites under either route
- Observation specification: the candidate in OBSERVATION_SPEC_CANDIDATE_v0.md, to be confirmed and frozen by the research owner.
- The held-out observation path for conductors with the prime 13, identified and reviewed.
- Owner commit of the pilot package to branch 1012 and its repository check.

## Not decided here
No route is adopted. No amendment is in force. G2 is not authorised. Criteria v1.2 is unchanged. Stage 6 remains locked.
