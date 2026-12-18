# Project reset: goal, state, critical path (v1)

Prepared as a working synthesis for the director. It adopts, signs and authorises nothing. Every recommendation is mine and is labelled as such. Facts are taken from the repository at origin/main 666d888 (2026-12-17) and from the runs described in the transcript.

## 1. The goal

Produce one pre-registered, auditable, reproducible answer to a single question: on the 268 held-out classes (conductors dividing 1365 and divisible by 13), does the phase-resolved zero model F predict character-level prime-sum fluctuations better than the diagonal model D (H1), is F accurate (H2), does F beat the conductor-only model C (H3), and are these stable between H = 100 and H = 150 (H4)?

"Positive result" here means a finished, defensible experiment with an honest outcome category under rules frozen before the held-out numbers exist. It does not mean F wins. Your own goal statement says the same: a negative or null result is also a result. The pilot gives no promise of a win: the modulus-1155 cross-term share had median +0.94 percent (range -4.26 to +12.00), so a "comparable" outcome (D and F similar) is a live and perhaps likely possibility.

## 2. What is solid

- Stage 5 pilot: frozen files, hashes, reproduction, and the count-normalised predictor all verified (2.58e-16 agreement with stored values).
- Development zero verification: 247 of 247 processed, 235 VERIFIED, 12 NOT VERIFIED, every record preserved; nine of the twelve failures are fully explained by zeros below the 0.1 contour floor, three have an unexplained one-zero excess.
- Normalisation: protocol v4 already uses cnt_d(x); your 13-12-2026 statement prefers Option 1.
- Held-out zero verification: records exist (245 VERIFIED, 23 NOT VERIFIED per DECISION_LOGIC_ROUTES_v2; not re-checked by me).
- Observation: candidate statistic, a candidate held-out implementation, and Track 2 validation (reported all pass; not re-run by me).
- The science does not look like the problem. Compute is not the bottleneck either: predictions run in seconds, and verification is done.

## 3. What is actually wrong, ranked

1. **The success threshold is contradictory, and it is the one scientific decision that matters.** WITHDRAWAL_NOTICE_C005_v1 (14 Dec) withdraws c = 0.05 and delta_abs = 0.0066950868 because they are anchored to the conductor-only error (0.1339), which is a different quantity from the D-versus-F gap. The live DIRECTOR_DECISION_RECORD_v1 (16 Dec) is byte-identical to the document the notice flags, still recommends those values, and never mentions the withdrawal. Signing it as written would adopt a threshold that needs an RMS cross-term effect of about 8.2 percent, against a pilot median share near 1 percent. Category A would be nearly unreachable even if F were exactly right. PENDING_DIRECTOR_DECISIONS_v15 confirms the withdrawal stands, that no threshold is adopted, and that the scale-free score r is to be a secondary descriptive measure only.
2. **Authorisation.** By v15 item 3, the 247-class development verification and any development D/F prediction need your written G2 authorisation; none is entered. DEV_ZERO_AUTHORISATION_SCOPE_v3 has a blank signature line in the repo. Phase 1 was run on your instruction in conversation. In addition, EXECUTION_ENVIRONMENT_SPEC_v1.1 (inside G1_PACKAGE_REVIEW_v7.tar) requires a fingerprint, environment record, 13|6 self-test, settings_sha256 per record and a specific runner; Phase 1 used DEV_RUNNER_PACKAGE_v1 and meets none of those items, and the spec's runner code is not in the repo.
3. **No Stage 6 predictor exists.** predict_stage6_cnt_v1.py handles only the 20 Stage 5 characters at modulus 1155.
4. **Nothing is signed.** Six scientific decisions, five acceptances, G1, G2 and the normalisation entry are all blank.
5. **Record sprawl.** Fifteen pending-decision versions, nine freeze templates, eight addendum revisions, and the development records exist only in exported checkpoints, not in the repo. Records 20-29 were regenerated and have not been diffed against your originals.

## 4. Why D3 and the route are one decision

D3 must be on the scale of D's own error, not C's. Under Option A (fix before G2) there is no valid anchor, because the C-based one is withdrawn and the template forbids justifying D3 from development or held-out Delta. Under Option B, D3 is fixed from development-only information before any held-out prediction, and DECISION_LOGIC_ROUTES_v2 already lists the statistic choices and the seven leak paths to close. The coherent resolution is therefore Option B with the statistic "a fixed fraction c of the mean squared log error of D over eligible development classes" (v2 option (ii)). The held-out requirement then reads: mean Delta at least c times D's own development error, which is a relative-improvement criterion on the right scale. This needs a signed amendment and written G2 authorisation. It also puts development predictions on the critical path of the primary result, not only of the secondary calibration.

## 5. Critical path

| Step | What | Who | Gate | State |
|---|---|---|---|---|
| 1 | Decide route and D3 statistic; withdraw c = 0.05 in a corrected decision record | Director | G1 prerequisite | open |
| 2 | Rule on Phase 1: ratify under scope v3 with recorded deviations, or require spec v1.1 compliance (needs the missing runner) | Director | G2 | open |
| 3 | Write, review and hash a general Stage 6 predictor candidate | Claude, then reviewer | none to write; G2 to run on development classes | not started |
| 4 | Sign normalisation Option 1 | Director | none | open |
| 5 | Issue criteria v1.3 from the entries; build and verify candidate v8 | Claude drafts, director signs | G1 | blocked on 1 |
| 6 | G2: development predictions, readiness, calibration constants, D3 value (Option B) | Claude runs, director authorises | G2 | blocked on 1-5 |
| 7 | Held-out predictions, then held-out observations, then the decision script, in the frozen order | Claude runs | gate 6 | blocked |
| 8 | Report every outcome category with limitations | Claude drafts | none | blocked |

## 6. Recommended entries (mine; none adopted)

| Item | Recommendation | Reason |
|---|---|---|
| Route / D3 | Option B, statistic (ii): delta_abs = c x MSE_D over eligible development classes; you choose c as the smallest improvement you would call meaningful | Puts D3 on D's error scale; leak paths are already specified |
| Divisor | n, descriptive only | Anchor no longer drives the threshold |
| d_min | 0.2, sampling reference only | As recorded; avoid the collapse with D3 noted in routes v2 |
| Joint rule | Both thresholds required | As recorded |
| Zero variance | U, descriptive | As recorded |
| Normalisation | Sign Option 1 | Matches protocol text; Stage 5 effect 3.6e-4 |
| Phase 1 | Ratify under scope v3, with a run record listing hashes, deviations (regenerated 20-29, dev_parallel path, staged driver for positions 31 and 44), and the unmet spec v1.1 items stated openly | Re-running under a runner that is not in the repo is not possible |
| Governance | Freeze the document layer: no new template or addendum versions unless a defect threatens population identity or numerical correctness | Your own record already says this for the test suites |

## 7. What I can do now without crossing a gate

- Write the general Stage 6 predictor candidate and its tests: Stage 5 equivalence on Stage 5 inputs, conjugate-pair invariance, tail start at H_eff, real-character handling, and an independent mpmath cross-check. I will not run it on development classes before G2.
- Draft the corrected decision record (row 2 replaced), criteria v1.3 and the Option B amendment text, all for your entry and signature.
- Draft the Phase 1 run record for ratification.
- Assemble a commit-ready package of the 247 records with a manifest for the owner to commit.

## 8. Limits of this synthesis

I have not re-run Track 2 validation, the calibration harness or the G1 verifier tests. I could not compute the 8ed588c2 fingerprint. Recommendations in section 6 are advice; the entries are yours.
