#!/usr/bin/env python3
# held_out_observed_v1.py: CANDIDATE observation implementation (Track 2) and its independent tests.
# Computes O = mean over the 600-point grid of |J(10x)-J(x)|^2 log x / cnt_d(x) for any primitive conductor d.
# This script computes NO held-out observation. Tests use development conductors (stored values) and conductor 143,
# which is not in the held-out pool. Nothing here authorises computation.
import hashlib, json, math, os, sys
import numpy as np
PRIME = '/home/claude/Stage5/data/primes_1p8e8.npy'
DEVOBS = '/home/claude/Stage5/stage6/audit/dev_obs.json'
FROZEN = '/home/claude/Stage5/frozen'
OUT = '/home/claude/handoff/TRACK2/TRACK2_TEST_RESULTS_v1.json'
HELD_OUT_CONDUCTORS = {13, 39, 65, 91, 195, 273, 455, 1365}
K = 26
sys.path.insert(0, FROZEN)
import stage5_code as S
dl13 = np.zeros(13, int); [dl13.__setitem__(pow(2, k, 13), k) for k in range(12)]
DL = {3: S.dl3, 5: S.dl5, 7: S.dl7, 11: S.dl11, 13: dl13}
ORD = {3: 2, 5: 4, 7: 6, 11: 10, 13: 12}
XS = np.logspace(5, 7, 600)
def sha(p):
    with open(p, 'rb') as h: return hashlib.sha256(h.read()).hexdigest()
def primes_of(n):
    out = []; p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    if n > 1: out.append(n)
    return out
def load_P():
    P = np.load(PRIME).astype(np.int64); P = P[P <= 10**8]
    assert len(P) == 5761455, len(P)
    return P
def prime_part(P, d):
    dp = primes_of(d); mask = np.ones(len(P), bool)
    for p in dp: mask &= (P % p != 0)
    return dp, P[mask]
def chi_on(Pd, dp, exps):
    phase = np.zeros(len(Pd))
    for p, e in zip(dp, exps): phase += e * DL[p][Pd % p] / ORD[p]
    return np.exp(2j * np.pi * phase)
def fast_builder(Pd, chi):
    cum = {}
    for k in range(1, K + 1):
        m = int(np.sum(Pd <= 1e8 ** (1 / k)))
        if m > 0: cum[k] = np.cumsum(chi[:m] ** k / k)
    def J(x):
        out = np.zeros(len(x), complex)
        for k, c in cum.items():
            n = np.searchsorted(Pd, x ** (1 / k), side='right')
            out += np.where(n > 0, c[np.maximum(n - 1, 0)], 0)
        return out
    def cnt(x):
        y = 10 * x
        return (np.searchsorted(Pd, y, side='right') - np.searchsorted(Pd, x, side='right')).astype(float)
    return J, cnt
def fast_terms(Pd, chi, xs):
    J, cnt = fast_builder(Pd, chi)
    ys = 10 * xs
    return np.abs(J(ys) - J(xs)) ** 2 * np.log(xs) / cnt(xs)
def brute_J_scalar(Pd, chi, x):
    total = 0j
    for k in range(1, K + 1):
        if k == 1:
            idx = np.nonzero(Pd <= x)[0]
        else:
            cand = np.nonzero(Pd <= x ** (1 / k) + 2)[0]
            idx = np.array([i for i in cand if int(Pd[i]) ** k <= x], dtype=int)
        if len(idx): total += np.sum(chi[idx] ** k / k)
    return total
def brute_terms(Pd, chi, xs):
    out = []
    for x in xs:
        y = 10 * x
        dJ = brute_J_scalar(Pd, chi, y) - brute_J_scalar(Pd, chi, x)
        c = np.count_nonzero((Pd > x) & (Pd <= y))
        out.append(abs(dJ) ** 2 * math.log(x) / c)
    return np.array(out)
def main():
    P = load_P(); results = {'script_sha256': sha(os.path.abspath(__file__)), 'prime_table_sha256': sha(PRIME),
                             'primes_up_to_1e8': len(P), 'tests': {}}
    # T1: agreement with stored development values (shared code path, development conductors only)
    dev = json.load(open(DEVOBS)); keys = sorted(dev)
    pick = [k for k in keys if dev[k]['conductor'] in (3, 5, 15, 35, 105, 1155)][:8]
    rel = []
    for key in pick:
        d = dev[key]['conductor']; exps = [int(x) for x in dev[key]['exponents'].split('.')]
        dp, Pd = prime_part(P, d); chi = chi_on(Pd, dp, exps)
        O = float(np.mean(fast_terms(Pd, chi, XS)))
        rel.append(abs(O - dev[key]['O_full']) / abs(dev[key]['O_full']))
    results['tests']['T1_development_agreement'] = {'classes': pick, 'max_relative_difference': max(rel),
                                                    'pass': max(rel) < 1e-10}
    # T2: fast versus independent brute force, conductor 143 (not held-out), grid subset
    assert 143 not in HELD_OUT_CONDUCTORS
    sub = np.linspace(0, 599, 12).astype(int); worst = {}
    for exps in [(1, 1), (5, 6), (3, 8)]:
        dp, Pd = prime_part(P, 143); chi = chi_on(Pd, dp, list(exps))
        f = fast_terms(Pd, chi, XS[sub]); b = brute_terms(Pd, chi, XS[sub])
        worst[str(exps)] = float(np.max(np.abs(f - b) / np.abs(b)))
    results['tests']['T2_fast_vs_brute_conductor_143'] = {'max_relative_difference_by_character': worst,
                                                          'pass': max(worst.values()) < 1e-9}
    # T3: endpoint convention at a prime x (prime is in J(x) and excluded from cnt(x))
    dp, Pd = prime_part(P, 143); chi = chi_on(Pd, dp, [1, 1])
    x0 = 99991.0; J, cnt = fast_builder(Pd, chi)
    fJ = J(np.array([x0]))[0]; bJ = brute_J_scalar(Pd, chi, x0)
    fc = cnt(np.array([x0]))[0]; bc = np.count_nonzero((Pd > x0) & (Pd <= 10 * x0))
    results['tests']['T3_prime_endpoint'] = {'x': x0, 'J_abs_difference': float(abs(fJ - bJ)),
                                             'cnt_fast': int(fc), 'cnt_brute': int(bc),
                                             'pass': abs(fJ - bJ) < 1e-9 and int(fc) == int(bc)}
    # T4: exact prime-power boundaries (float root versus exact integer test)
    rows = {}
    for label, x in [('2^26', 2.0 ** 26), ('2^26 minus 1', 2.0 ** 26 - 1), ('3^16', 3.0 ** 16), ('3^16 minus 1', 3.0 ** 16 - 1)]:
        fJ = J(np.array([x]))[0]; bJ = brute_J_scalar(Pd, chi, x)
        rows[label] = {'J_abs_difference': float(abs(fJ - bJ)), 'agree': bool(abs(fJ - bJ) < 1e-9)}
    results['tests']['T4_exact_power_boundaries'] = {'cases': rows, 'pass': all(v['agree'] for v in rows.values())}
    results['tests']['T5_prime_table_coverage'] = {'primes_up_to_1e8': len(P), 'pi_1e8': 5761455, 'pass': len(P) == 5761455}
    results['overall_pass'] = all(t['pass'] for t in results['tests'].values())
    with open(OUT, 'w', encoding='utf-8') as h: h.write(json.dumps(results, indent=1, sort_keys=True) + '\n')
    for name, t in results['tests'].items(): print(name, 'PASS' if t['pass'] else 'FAIL')
    print(json.dumps({k: v for k, v in results['tests']['T4_exact_power_boundaries'].items()}, indent=1)[:700])
    print('overall pass:', results['overall_pass'])
if __name__ == '__main__':
    main()
