#!/usr/bin/env python3
# THEORY_AUDIT_v3.py: pair-level audit of the modulus-1155 pilot (indicative only; not Stage 6 evidence).
# Inputs are pinned by SHA-256. Residuals are the protocol's log residuals, e_M = log(O / P_M) = log(1 + stored error).
# Slope b is the through-origin slope of e_F on u. The estimated phase coefficient is beta = 1 + b (F-correct: beta = 1).
import hashlib, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.abspath(__file__))
PILOT = os.path.join(ROOT, 'inputs', 'pilot_cross_terms_1155_development.json')
PILOT_SHA = '73a0ca97cce3192b8668abd5dc8a26c3f11c087bc33198f557e974d8a0c17dfd'
ZDIR = os.path.join(ROOT, 'inputs', 'zeros5')
DELTA_ABS = 0.0066950868
SEED = 20261213
def sha(path):
    with open(path, 'rb') as handle:
        return hashlib.sha256(handle.read()).hexdigest()
def same_list(a, b):
    return len(a) == len(b) and all(abs(x - y) <= 1e-12 for x, y in zip(a, b))
def zload(i):
    return json.load(open(os.path.join(ZDIR, f'char_{i:02d}.json')))
def ols_origin(x, y):
    b = float(np.sum(x * y) / np.sum(x * x)); res = y - b * x; n = len(y)
    s2 = float(np.sum(res**2) / (n - 1)); se = math.sqrt(s2 / np.sum(x * x))
    h = x * x / np.sum(x * x)
    t = res / np.sqrt(s2 * np.maximum(1 - h, 1e-12))
    cook = res**2 / (s2 * (1 - h)**2) * h
    hc1 = math.sqrt(np.sum(x * x * res * res) / np.sum(x * x)**2) * math.sqrt(n / (n - 1))
    jk = []
    for i in range(n):
        m = np.ones(n, bool); m[i] = False
        jk.append(float(np.sum(x[m] * y[m]) / np.sum(x[m] * x[m])))
    jk = np.array(jk); jk_se = math.sqrt((n - 1) / n * np.sum((jk - jk.mean())**2))
    rng = np.random.default_rng(SEED); boots = []
    for _ in range(10000):
        ix = rng.integers(0, n, n)
        den = np.sum(x[ix] * x[ix])
        if den > 0: boots.append(float(np.sum(x[ix] * y[ix]) / den))
    boots = np.array(boots)
    return {'b': b, 'se_classical': se, 'se_HC1': hc1, 'se_jackknife': jk_se, 'leverage': h.tolist(),
            'studentised_residual': t.tolist(), 'cooks_distance': cook.tolist(), 'leave_one_out_slope': jk.tolist(),
            'bootstrap_2p5': float(np.percentile(boots, 2.5)), 'bootstrap_97p5': float(np.percentile(boots, 97.5))}
def main():
    if sha(PILOT) != PILOT_SHA:
        raise SystemExit('FAIL: pilot file hash differs from the pinned value')
    recs = json.load(open(PILOT))
    out = {'pilot_sha256': sha(PILOT)}
    # 1. deduplication: conjugate test on the zero lists
    byd = {}
    for r in recs: byd.setdefault(r['d'], []).append(r['id'])
    conj = []
    for q, (ia, ib) in sorted(byd.items()):
        a, b = zload(ia), zload(ib)
        if same_list(a['chi']['zeros'], b['conj']['zeros']) and same_list(a['conj']['zeros'], b['chi']['zeros']):
            ra = next(r for r in recs if r['id'] == ia); rb = next(r for r in recs if r['id'] == ib)
            conj.append({'conductor': q, 'ids': [ia, ib], 'max_abs_difference_in_stored_values':
                         max(abs(ra[k] - rb[k]) for k in ['cross_share', 'diag_error', 'full_error'])})
    out['conjugate_pairs'] = conj
    dropped = {max(c['ids']) for c in conj}   # keep the lower id of each conjugate pair (canonical choice)
    canon = [r for r in recs if r['id'] not in dropped]
    out['canonical_classes'] = len(canon)
    eD = np.array([math.log1p(r['diag_error']) for r in canon]); eF = np.array([math.log1p(r['full_error']) for r in canon])
    u = eD - eF; Dl = eD**2 - eF**2
    out['r_sum_form_log'] = float(1 - np.sum(eF**2) / np.sum(eD**2))
    out['r_mean_form_log'] = float(1 - np.mean(eF**2) / np.mean(eD**2))
    dD = np.array([r['diag_error'] for r in canon]); dF = np.array([r['full_error'] for r in canon])
    out['r_relative_errors'] = float(1 - np.sum(dF**2) / np.sum(dD**2))
    out['r_raw_20_log'] = float(1 - np.sum(np.array([math.log1p(r['full_error'])**2 for r in recs])) /
                                np.sum(np.array([math.log1p(r['diag_error'])**2 for r in recs])))
    out['mean_Delta_log'] = float(np.mean(Dl)); out['mean_Delta_over_delta_abs'] = float(np.mean(Dl) / DELTA_ABS)
    out['identity_error'] = float(np.max(np.abs(Dl - (u**2 + 2 * u * eF))))
    # 2. pooled regression on the canonical classes: e_F on u through origin; beta = 1 + b
    pooled = ols_origin(u, eF)
    out['pooled'] = pooled; out['pooled']['beta'] = 1 + pooled['b']
    out['pooled']['beta_bootstrap_95'] = [1 + pooled['bootstrap_2p5'], 1 + pooled['bootstrap_97p5']]
    # 3. within-conductor pairs: distinct, non-conjugate characters sharing a conductor
    pairs = []
    for q, ids in sorted(byd.items()):
        if any(c['conductor'] == q for c in conj): continue
        ra = next(r for r in recs if r['id'] == ids[0]); rb = next(r for r in recs if r['id'] == ids[1])
        ea = (math.log1p(ra['diag_error']) - math.log1p(ra['full_error'])); eb = (math.log1p(rb['diag_error']) - math.log1p(rb['full_error']))
        fa = math.log1p(ra['full_error']); fb = math.log1p(rb['full_error'])
        pairs.append({'conductor': q, 'ids': ids, 'd_u': ea - eb, 'd_eF': fa - fb})
    dx = np.array([p['d_u'] for p in pairs]); dy = np.array([p['d_eF'] for p in pairs])
    within = ols_origin(dx, dy)
    within['pairs'] = [p['conductor'] for p in pairs]
    within['beta'] = 1 + within['b']
    within['beta_bootstrap_95'] = [1 + within['bootstrap_2p5'], 1 + within['bootstrap_97p5']]
    within['within_estimator_df'] = len(pairs) - 1
    out['within'] = within
    out['within_pair_u_values'] = dx.tolist()
    with open(os.path.join(ROOT, 'THEORY_AUDIT_v3_OUTPUT.json'), 'w', encoding='utf-8') as handle:
        handle.write(json.dumps(out, indent=1, sort_keys=True) + '\n')
    print(json.dumps({k: v for k, v in out.items() if k not in ('pooled', 'within')}, indent=1, sort_keys=True))
    for label, blk in [('pooled', out['pooled']), ('within', out['within'])]:
        print(label, 'b =', round(blk['b'], 4), 'beta =', round(blk['beta'], 4), 'SE classical', round(blk['se_classical'], 4),
              'HC1', round(blk['se_HC1'], 4), 'jackknife', round(blk['se_jackknife'], 4),
              'bootstrap beta 95%', [round(x, 3) for x in blk['beta_bootstrap_95']],
              'LOO slope range', round(min(blk['leave_one_out_slope']), 4), round(max(blk['leave_one_out_slope']), 4))
if __name__ == '__main__':
    main()
