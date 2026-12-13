#!/usr/bin/env python3
# THEORY_AUDIT_v2.py (supersedes v1; pair selection now uses rounded keys; standard errors added): audit of the modulus-1155 pilot (indicative only; not Stage 6 evidence).
# Reads only the pinned pilot output. Uses log residuals exactly as the protocol defines them,
# with e_M = log(O / P_M), where the pilot stores O/P_M - 1 and so e_M = log(1 + stored value).
import hashlib, json, math, collections
import numpy as np
PILOT = 'inputs/pilot_cross_terms_1155_development.json'
PINNED = '73a0ca97cce3192b8668abd5dc8a26c3f11c087bc33198f557e974d8a0c17dfd'
DELTA_ABS = 0.0066950868
def sha(path):
    with open(path, 'rb') as handle:
        return hashlib.sha256(handle.read()).hexdigest()
def main():
    if sha(PILOT) != PINNED:
        raise SystemExit('FAIL: pilot file hash differs from the pinned value')
    recs = json.load(open(PILOT))
    cond = np.array([r['d'] for r in recs]); share = np.array([r['cross_share'] for r in recs])
    dg = np.array([r['diag_error'] for r in recs]); fu = np.array([r['full_error'] for r in recs])
    eD = np.log1p(dg); eF = np.log1p(fu)            # protocol log residuals
    u = eD - eF                                      # = log(P_F / P_D) exactly
    m = (eD + eF) / 2
    out = {'pilot_sha256': sha(PILOT), 'n_records': len(recs)}
    out['identity_Delta_minus_2um_max_error'] = float(np.max(np.abs((eD**2 - eF**2) - 2 * u * m)))
    out['u_vs_share_correlation'] = float(np.corrcoef(u, share)[0, 1])
    out['u_vs_share_rms_difference'] = float(np.sqrt(np.mean((u - share)**2)))
    # canonical classes: records identical in conductor and all three quantities are one class
    seen = {}; keep = []
    for i, r in enumerate(recs):
        key = (r['d'], round(r['cross_share'], 12), round(r['diag_error'], 12), round(r['full_error'], 12))
        if key not in seen:
            seen[key] = i; keep.append(i)
    keep = np.array(keep)
    def block(ix, label):
        a_eD, a_eF, a_u = eD[ix], eF[ix], u[ix]
        D = a_eD**2 - a_eF**2
        sl = np.polyfit(a_u, a_eF, 1); r_i = a_eF - (sl[0]*a_u + sl[1]); n_i = len(ix)
        se_i = float(math.sqrt(np.sum(r_i**2)/(n_i-2)) / math.sqrt(np.sum((a_u-a_u.mean())**2)))
        b0 = float(np.sum(a_eF*a_u)/np.sum(a_u**2)); r0 = a_eF - b0*a_u
        se0 = float(math.sqrt(np.sum(r0**2)/(n_i-1)) / math.sqrt(np.sum(a_u**2)))
        res = {'classes': int(len(ix)), 'se_slope_eF_on_u_with_intercept': se_i, 'se_slope_eF_on_u_through_origin': se0, 'mean_e_D2': float(np.mean(a_eD**2)), 'mean_e_F2': float(np.mean(a_eF**2)),
               'mean_Delta': float(np.mean(D)), 'mean_Delta_over_delta_abs': float(np.mean(D) / DELTA_ABS),
               'sd_Delta': float(np.std(D, ddof=1)), 'd_standardised': float(np.mean(D) / np.std(D, ddof=1)),
               'r_log': float(1 - np.mean(a_eF**2) / np.mean(a_eD**2)),
               'r_relative_errors': float(1 - np.mean(fu[ix]**2) / np.mean(dg[ix]**2)),
               'mean_u_squared': float(np.mean(a_u**2)),
               'slope_eF_on_u_with_intercept': float(np.polyfit(a_u, a_eF, 1)[0]),
               'slope_eF_on_u_through_origin': float(np.sum(a_eF * a_u) / np.sum(a_u**2)),
               'slope_eD_on_u_with_intercept': float(np.polyfit(a_u, a_eD, 1)[0]),
               'slope_eD_on_u_through_origin': float(np.sum(a_eD * a_u) / np.sum(a_u**2))}
        out[label] = res
    block(np.arange(len(recs)), 'raw_20_records')
    block(keep, 'deduplicated_classes')
    # within-conductor: two records per conductor; use the within-pair differences (2-point centring)
    by = collections.defaultdict(list)
    for i, r in enumerate(recs): by[r['d']].append(i)
    rk = lambda i: (recs[i]['d'], round(recs[i]['cross_share'], 12), round(recs[i]['diag_error'], 12), round(recs[i]['full_error'], 12))
    pairs = [(v[0], v[1]) for k, v in sorted(by.items()) if len(v) == 2 and rk(v[0]) != rk(v[1])]
    dF = np.array([eF[a] - eF[b] for a, b in pairs]); du = np.array([u[a] - u[b] for a, b in pairs])
    out['within_conductor_pairs_used'] = len(pairs)
    b_w = float(np.sum(dF * du) / np.sum(du**2)); res_w = dF - b_w * du
    out['within_slope_eF_on_u'] = b_w
    out['within_slope_standard_error'] = float(math.sqrt(np.sum(res_w**2) / (len(dF) - 1)) / math.sqrt(np.sum(du**2)))
    out['within_correlation_eF_u'] = float(np.corrcoef(dF, du)[0, 1])
    # conductor votes, equal weight per conductor, on deduplicated classes (criteria-style stratum sign count)
    dedup_by = collections.defaultdict(list)
    for i in keep: dedup_by[recs[i]['d']].append(i)
    votes = {}
    for q, ix in dedup_by.items():
        D = eD[ix]**2 - eF[ix]**2
        votes[int(q)] = float(np.mean(D))
    out['conductor_mean_Delta_deduplicated'] = votes
    out['conductors_with_positive_mean_Delta'] = int(sum(1 for v in votes.values() if v > 0))
    out['conductors'] = len(votes)
    with open('THEORY_AUDIT_v2_OUTPUT.json', 'w', encoding='utf-8') as handle:
        handle.write(json.dumps(out, indent=1, sort_keys=True) + '\n')
    print(json.dumps(out, indent=1, sort_keys=True))
if __name__ == '__main__':
    main()
