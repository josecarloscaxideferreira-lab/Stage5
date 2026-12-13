#!/usr/bin/env python3
# TRACK2_NUMERICS_v1.py: (A) entry-by-entry prime-table integrity against an independent sieve; (B) numerical error bound.
# Development classes and conductor 143 only. No held-out observation, zero, verification status or prediction.
import hashlib, json, importlib.util
import numpy as np
PRIME = '/home/claude/Stage5/data/primes_1p8e8.npy'
DEVOBS = '/home/claude/Stage5/stage6/audit/dev_obs.json'
CAND = '/home/claude/handoff/TRACK2/held_out_observed_v1.py'
OUT = '/home/claude/handoff/TRACK2/TRACK2_NUMERICS_v1_RESULTS.json'
spec = importlib.util.spec_from_file_location('h', CAND); h = importlib.util.module_from_spec(spec); spec.loader.exec_module(h)
def sha(p):
    with open(p, 'rb') as f: return hashlib.sha256(f.read()).hexdigest()
res = {'prime_table_sha256': sha(PRIME), 'candidate_sha256': sha(CAND)}
N = 10**8
sieve = np.ones(N + 1, dtype=bool); sieve[:2] = False
for i in range(2, int(N**0.5) + 1):
    if sieve[i]: sieve[i*i::i] = False
sieve_primes = np.flatnonzero(sieve).astype(np.int64); del sieve
P_all = np.load(PRIME).astype(np.int64); P = P_all[P_all <= N]
ident = (len(P) == len(sieve_primes)) and bool(np.array_equal(P, sieve_primes))
res['A_prime_table'] = {'entries_at_most_1e8': int(len(P)), 'sieve_primes_at_most_1e8': int(len(sieve_primes)),
                        'strictly_increasing': bool(np.all(np.diff(P) > 0)), 'identical_entry_by_entry_to_sieve': ident,
                        'largest_entry_used': int(P[-1]), 'pass': ident}
u = 2.0**-53; n_terms = len(P); gamma = 2 * n_terms * u / (1 - 2 * n_terms * u)
xs = h.XS; ys = 10 * xs
def S_abs(t):
    return sum(np.searchsorted(P, t ** (1 / k), side='right') / k for k in range(1, h.K + 1))
bound = gamma * (S_abs(ys) + S_abs(xs))
res['B_worst_case'] = {'unit_roundoff': u, 'summation_length': n_terms, 'gamma_n': gamma,
                       'max_absolute_bound_on_DeltaJ': float(np.max(bound))}
dev = json.load(open(DEVOBS)); chosen = [('3|1', 3, [1])]
for want in (1155, 35):
    k = sorted(q for q in dev if dev[q]['conductor'] == want)[0]
    chosen.append((k, want, [int(x) for x in dev[k]['exponents'].split('.')]))
emp = {}
for key, d, exps in chosen:
    dp, Pd = h.prime_part(P, d); chi = h.chi_on(Pd, dp, exps)
    def build_J(dtype):
        cum = {}
        for k in range(1, h.K + 1):
            m = int(np.searchsorted(Pd, 1e8 ** (1 / k), side='right'))
            if m > 0: cum[k] = np.cumsum((chi[:m] ** k / k).astype(dtype))
        def J(x):
            out = np.zeros(len(x), dtype)
            for k, c in cum.items():
                n = np.searchsorted(Pd, x ** (1 / k), side='right')
                out += np.where(n > 0, c[np.maximum(n - 1, 0)], 0)
            return out
        return J
    J64 = build_J(np.complex128); JLD = build_J(np.clongdouble)
    dJ64 = (J64(ys) - J64(xs)).astype(np.complex128); dJLD = (JLD(ys) - JLD(xs)).astype(np.complex128)
    cnt = (np.searchsorted(Pd, ys, side='right') - np.searchsorted(Pd, xs, side='right')).astype(float)
    err = np.abs(dJ64 - dJLD)
    O64 = float(np.mean(np.abs(dJ64)**2 * np.log(xs) / cnt)); OLD = float(np.mean(np.abs(dJLD)**2 * np.log(xs) / cnt))
    rel_term_bound = 2 * bound / np.maximum(np.abs(dJLD), 1e-300)
    emp[key] = {'max_abs_difference_DeltaJ_float64_vs_extended': float(np.max(err)),
                'within_worst_case_bound_at_all_600_points': bool(np.all(err <= bound)),
                'min_abs_DeltaJ_on_grid': float(np.min(np.abs(dJLD))),
                'max_relative_bound_per_term_on_O': float(np.max(rel_term_bound)),
                'O_float64': O64, 'O_extended': OLD, 'O_relative_difference': abs(O64 / OLD - 1)}
res['B_empirical'] = emp
res['pass'] = bool(res['A_prime_table']['pass'] and all(v['within_worst_case_bound_at_all_600_points'] for v in emp.values()))
with open(OUT, 'w', encoding='utf-8') as f: f.write(json.dumps(res, indent=1, sort_keys=True) + '\n')
print(json.dumps(res, indent=1, sort_keys=True))
