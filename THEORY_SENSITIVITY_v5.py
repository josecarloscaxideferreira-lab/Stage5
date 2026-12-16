#!/usr/bin/env python3
# THEORY_SENSITIVITY_v5.py (supersedes v4; verifies every consumed input against a pinned manifest before use): sensitivity analyses for the pilot audit, each labelled by its definition.
# Indicative only. Inputs pinned by SHA-256. Residuals: e_M = log(O / P_M) = log(1 + stored error).
# Slope b = through-origin slope of e_F on u; phase coefficient beta = 1 + b (F-correct: 1; D-correct: 0).
import hashlib, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.abspath(__file__))
PILOT = os.path.join(ROOT, 'inputs', 'pilot_cross_terms_1155_development.json')
PILOT_SHA = '73a0ca97cce3192b8668abd5dc8a26c3f11c087bc33198f557e974d8a0c17dfd'
ZDIR = os.path.join(ROOT, 'inputs', 'zeros5')
MANIFEST = os.path.join(ROOT, 'INPUT_MANIFEST_SENSITIVITY_v5.sha256')
MANIFEST_SHA = 'ae5414303592b11d0414791961c002ca71143fe781f76cd21120807f231d0493'
SEED = 20261213; NBOOT = 10000
def sha(p):
    with open(p, 'rb') as h: return hashlib.sha256(h.read()).hexdigest()
def same(a, b): return len(a) == len(b) and all(abs(x - y) <= 1e-12 for x, y in zip(a, b))
def zl(i): return json.load(open(os.path.join(ZDIR, f'char_{i:02d}.json')))
def through_origin(x, y):
    b = float(np.sum(x * y) / np.sum(x * x)); res = y - b * x; n = len(y)
    s2 = float(np.sum(res**2) / (n - 1)); h = x * x / np.sum(x * x)
    return {'b': b, 'beta': 1 + b, 'se_classical': math.sqrt(s2 / np.sum(x * x)),
            'se_HC1': math.sqrt(np.sum(x * x * res * res) / np.sum(x * x)**2) * math.sqrt(n / (n - 1)),
            'leverage': h.tolist(), 'residual': res.tolist(),
            'studentised': (res / np.sqrt(s2 * np.maximum(1 - h, 1e-12))).tolist(),
            'cooks': (res**2 / (s2 * (1 - h)**2) * h).tolist()}
def leave_one_out(x, y):
    out = []
    for i in range(len(y)):
        m = np.ones(len(y), bool); m[i] = False
        out.append(float(np.sum(x[m] * y[m]) / np.sum(x[m] * x[m])))
    return np.array(out)
def bootstrap(x, y, seed):
    rng = np.random.default_rng(seed); vals = []; skipped = 0
    for _ in range(NBOOT):
        ix = rng.integers(0, len(y), len(y)); den = np.sum(x[ix] * x[ix])
        if den > 0: vals.append(float(np.sum(x[ix] * y[ix]) / den))
        else: skipped += 1
    v = np.array(vals)
    return {'resampling_unit': None, 'replicates': NBOOT, 'skipped_degenerate': skipped,
            'beta_percentile_2p5': float(1 + np.percentile(v, 2.5)), 'beta_percentile_97p5': float(1 + np.percentile(v, 97.5))}
def verify_inputs():
    """Refuse to run unless the manifest is the pinned one and every listed input matches its hash."""
    if sha(MANIFEST) != MANIFEST_SHA:
        raise SystemExit('FAIL: input manifest hash differs from the pinned value')
    entries = []
    for line in open(MANIFEST, encoding='utf-8'):
        if not line.strip(): continue
        digest, rel = line.split(None, 1); rel = rel.strip()
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path): raise SystemExit('FAIL: missing input ' + rel)
        if sha(path) != digest: raise SystemExit('FAIL: hash mismatch for ' + rel)
        entries.append(rel)
    if len(entries) != 21: raise SystemExit('FAIL: expected 21 inputs (1 pilot output and 20 zero files), found %d' % len(entries))
    return {'manifest_sha256': MANIFEST_SHA, 'verified_inputs': len(entries)}
def main():
    verified = verify_inputs()
    if sha(PILOT) != PILOT_SHA: raise SystemExit('FAIL: pilot hash mismatch')
    recs = json.load(open(PILOT)); byd = {}
    for r in recs: byd.setdefault(r['d'], []).append(r['id'])
    conj_drop = set(); conj_q = set()
    for q, (ia, ib) in sorted(byd.items()):
        a, b = zl(ia), zl(ib)
        if same(a['chi']['zeros'], b['conj']['zeros']) and same(a['conj']['zeros'], b['chi']['zeros']):
            conj_drop.add(max(ia, ib)); conj_q.add(q)
    canon = [r for r in recs if r['id'] not in conj_drop]
    eD = np.array([math.log1p(r['diag_error']) for r in canon]); eF = np.array([math.log1p(r['full_error']) for r in canon])
    ids = [r['id'] for r in canon]; cond = [r['d'] for r in canon]; u = eD - eF
    out = {'pilot_sha256': sha(PILOT), 'conjugate_conductors_removed': sorted(conj_q), 'canonical_classes': len(canon), 'input_verification': verified}
    # ---- POOLED: 18 canonical classes, through origin
    P = through_origin(u, eF); P['se_jackknife'] = None
    loo = leave_one_out(u, eF); n = len(eF)
    P['se_jackknife'] = float(math.sqrt((n - 1) / n * np.sum((loo - loo.mean())**2)))
    P['leave_one_class_out_beta'] = {str(ids[i]): float(1 + loo[i]) for i in range(n)}
    P['leave_one_class_out_beta_range'] = [float(1 + loo.min()), float(1 + loo.max())]
    P['bootstrap'] = bootstrap(u, eF, SEED); P['bootstrap']['resampling_unit'] = 'canonical class (18), with replacement'
    P['r_numerator_sum_eF2'] = float(np.sum(eF**2)); P['r_denominator_sum_eD2'] = float(np.sum(eD**2))
    P['r'] = 1 - P['r_numerator_sum_eF2'] / P['r_denominator_sum_eD2']
    contrib = eD**2 / np.sum(eD**2)
    P['denominator_contribution_by_class'] = {str(ids[i]): float(contrib[i]) for i in range(n)}
    P['largest_denominator_share'] = {'class_id': ids[int(np.argmax(contrib))], 'share': float(contrib.max())}
    rl = np.array([1 - (np.sum(eF**2) - eF[i]**2) / (np.sum(eD**2) - eD[i]**2) for i in range(n)])
    P['r_leave_one_class_out_range'] = [float(rl.min()), float(rl.max())]
    # equal-conductor weighting: each conductor's classes share total weight 1
    per = {q: cond.count(q) for q in set(cond)}; w = np.array([1.0 / per[c] for c in cond])
    P['r_equal_conductor_weighted'] = float(1 - np.sum(w * eF**2) / np.sum(w * eD**2))
    out['pooled'] = P
    # ---- WITHIN: pairs of distinct, non-conjugate characters sharing a conductor
    pairs = []
    for q, ii in sorted(byd.items()):
        if q in conj_q: continue
        ra = next(r for r in recs if r['id'] == ii[0]); rb = next(r for r in recs if r['id'] == ii[1])
        ua = math.log1p(ra['diag_error']) - math.log1p(ra['full_error']); ub = math.log1p(rb['diag_error']) - math.log1p(rb['full_error'])
        pairs.append({'conductor': q, 'ids': ii, 'd_u': ua - ub, 'd_eF': math.log1p(ra['full_error']) - math.log1p(rb['full_error'])})
    dx = np.array([p['d_u'] for p in pairs]); dy = np.array([p['d_eF'] for p in pairs])
    W = through_origin(dx, dy); lo = leave_one_out(dx, dy); m = len(dy)
    W['se_jackknife'] = float(math.sqrt((m - 1) / m * np.sum((lo - lo.mean())**2)))
    W['pair_table'] = [{'conductor': pairs[i]['conductor'], 'ids': pairs[i]['ids'], 'd_u': float(dx[i]), 'd_eF': float(dy[i]),
                        'leverage': W['leverage'][i], 'studentised': W['studentised'][i], 'cooks': W['cooks'][i],
                        'leave_one_pair_out_beta': float(1 + lo[i])} for i in range(m)]
    W['leave_one_pair_out_beta_range'] = [float(1 + lo.min()), float(1 + lo.max())]
    drops = {'drop_conductor_105': [105], 'drop_conductor_385': [385], 'drop_conductors_105_and_385': [105, 385]}
    W['named_drops_beta'] = {}
    for label, qs in drops.items():
        sel = np.array([p['conductor'] not in qs for p in pairs])
        W['named_drops_beta'][label] = float(1 + np.sum(dx[sel] * dy[sel]) / np.sum(dx[sel]**2))
    W['bootstrap'] = bootstrap(dx, dy, SEED + 1); W['bootstrap']['resampling_unit'] = 'conductor pair (8), with replacement'
    out['within'] = W
    with open(os.path.join(ROOT, 'THEORY_SENSITIVITY_v5_OUTPUT.json'), 'w', encoding='utf-8') as h:
        h.write(json.dumps(out, indent=1, sort_keys=True) + '\n')
    print('POOLED (18 canonical classes, through origin): beta', round(P['beta'], 4), '| classical', round(P['se_classical'], 4), 'HC1', round(P['se_HC1'], 4), 'jackknife', round(P['se_jackknife'], 4))
    print('  leave-one-class-out beta range', [round(v, 4) for v in P['leave_one_class_out_beta_range']], '| bootstrap 95%', [round(v, 4) for v in [P['bootstrap']['beta_percentile_2p5'], P['bootstrap']['beta_percentile_97p5']]], 'skipped', P['bootstrap']['skipped_degenerate'])
    print('  r', round(P['r'], 5), 'numerator', round(P['r_numerator_sum_eF2'], 7), 'denominator', round(P['r_denominator_sum_eD2'], 6), '| largest denominator share', round(P['largest_denominator_share']['share'], 3), 'class', P['largest_denominator_share']['class_id'], '| r leave-one-class-out', [round(v, 5) for v in P['r_leave_one_class_out_range']], '| equal-conductor-weighted r', round(P['r_equal_conductor_weighted'], 5))
    print('WITHIN (8 conductor pairs): beta', round(W['beta'], 4), '| classical', round(W['se_classical'], 4), 'HC1', round(W['se_HC1'], 4), 'jackknife', round(W['se_jackknife'], 4))
    print('  leave-one-pair-out beta range', [round(v, 4) for v in W['leave_one_pair_out_beta_range']], '| bootstrap 95%', [round(v, 4) for v in [W['bootstrap']['beta_percentile_2p5'], W['bootstrap']['beta_percentile_97p5']]], 'skipped', W['bootstrap']['skipped_degenerate'])
    print('  named drops (not leave-one-out):', {k: round(v, 4) for k, v in W['named_drops_beta'].items()})
    for row in W['pair_table']: print('   pair', row['conductor'], row['ids'], 'd_u', round(row['d_u'], 4), 'd_eF', round(row['d_eF'], 4), 'lev', round(row['leverage'], 3), 'stud', round(row['studentised'], 2), 'Cook', round(row['cooks'], 3), 'LOO beta', round(row['leave_one_pair_out_beta'], 4))
if __name__ == '__main__':
    main()
