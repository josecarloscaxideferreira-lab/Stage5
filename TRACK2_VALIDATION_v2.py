#!/usr/bin/env python3
# TRACK2_VALIDATION_v2.py: code-validation checks for held_out_observed_v1.py. No observations, no zeros,
# no verification statuses and no predictions are computed. Characters are built from enumerated residues,
# not from the discrete-log tables the candidate uses. Held-out information used: the conductor list only.
import cmath, hashlib, importlib.util, itertools, json, math, os
import numpy as np
CAND = '/home/claude/handoff/TRACK2/held_out_observed_v1.py'
spec = importlib.util.spec_from_file_location('h', CAND); h = importlib.util.module_from_spec(spec); spec.loader.exec_module(h)
OUT = '/home/claude/handoff/TRACK2/TRACK2_VALIDATION_v2_RESULTS.json'
def sha(p):
    with open(p, 'rb') as f: return hashlib.sha256(f.read()).hexdigest()
def index_table(q, g):
    """Independent discrete logarithm by enumeration: powers of g, checked to be a full cycle."""
    tab, x = {}, 1
    for k in range(q - 1):
        tab[x] = k; x = (x * g) % q
    assert len(tab) == q - 1 and x == 1, (q, g)
    return tab
IND = {11: index_table(11, 2), 13: index_table(13, 2)}
ORDS = {11: 10, 13: 12}
def chi_indep(e, a, N=143):
    """Character mod 143 with exponents e = (e11, e13), built from the residues of a."""
    if math.gcd(a, N) != 1: return 0j
    ph = e[0] * IND[11][a % 11] / ORDS[11] + e[1] * IND[13][a % 13] / ORDS[13]
    return cmath.exp(2j * math.pi * ph)
results = {'candidate_sha256': sha(CAND), 'checks': {}}
units = [a for a in range(1, 143) if math.gcd(a, 143) == 1]
prim = [(e11, e13) for e11 in range(1, 10) for e13 in range(1, 12)]  # all primitive characters mod 143
# C1: the independent table equals the candidate's dl11 and dl13 (both generator 2)
c1 = all(int(h.S.dl11[r]) == IND[11][r] for r in range(1, 11)) and all(int(h.dl13[r]) == IND[13][r] for r in range(1, 13))
results['checks']['C1_candidate_tables_equal_independent_tables'] = c1
# C2: each of the 99 primitive characters mod 143 is a character (multiplicative on all unit pairs)
bad_mult = 0
for e in prim:
    for a, b in itertools.product(units, repeat=2):
        if abs(chi_indep(e, a * b % 143) - chi_indep(e, a) * chi_indep(e, b)) > 1e-12: bad_mult += 1
results['checks']['C2_multiplicative_all_99_primitive_characters'] = {'failures': bad_mult, 'pass': bad_mult == 0}
# C3: nontrivial characters are orthogonal to the trivial one; primitivity (nontrivial on each kernel)
orth = max(abs(sum(chi_indep(e, a) for a in units)) for e in prim)
prim_ok = all(any(abs(chi_indep(e, a) - 1) > 1e-9 for a in units if a % 13 == 1) and
              any(abs(chi_indep(e, a) - 1) > 1e-9 for a in units if a % 11 == 1) for e in prim)
results['checks']['C3_orthogonality_and_primitivity'] = {'max_abs_orthogonality_sum': float(orth), 'primitive_all_99': prim_ok,
                                                        'pass': orth < 1e-9 and prim_ok}
# C4: conjugation: conjugate character has exponents (-e mod ord)
conj_ok = all(abs(np.conj(chi_indep(e, a)) - chi_indep(((-e[0]) % 10, (-e[1]) % 12), a)) < 1e-12 for e in prim for a in units)
results['checks']['C4_conjugation_exponents_negate'] = {'pass': conj_ok}
# C5: candidate's chi equals the independent character at every prime p not dividing 143 up to 5000
primes = [p for p in range(2, 5001) if all(p % d for d in range(2, int(p**0.5) + 1)) and 143 % p]
worst = 0.0
for e in prim:
    Pd = np.array(primes, dtype=np.int64)
    cand = h.chi_on(Pd, [11, 13], list(e))
    indep = np.array([chi_indep(e, p) for p in primes])
    worst = max(worst, float(np.max(np.abs(cand - indep))))
results['checks']['C5_candidate_equals_independent_at_primes_to_5000'] = {'max_abs_difference': worst, 'primes_checked': len(primes),
                                                                         'pass': worst < 1e-10}
# M1: manifest counts from conductors and exponent vectors alone (no observation or verification data)
ORD_ALL = {3: 2, 5: 4, 7: 6, 11: 10, 13: 12}
def count_conductor(d_primes):
    vecs = list(itertools.product(*[range(1, ORD_ALL[p]) for p in d_primes]))
    real = sum(1 for v in vecs if all((-e) % ORD_ALL[p] == e for e, p in zip(v, d_primes)))
    return len(vecs), real
def counts(conductors):
    tot = real = 0
    for d, dp in conductors:
        t, r = count_conductor(dp); tot += t; real += r
    return {'primitive_characters': tot, 'real_characters': real, 'canonical_classes': (tot + real) // 2}
HELD = [(13, [13]), (39, [3, 13]), (65, [5, 13]), (91, [7, 13]), (195, [3, 5, 13]), (273, [3, 7, 13]), (455, [5, 7, 13]), (1365, [3, 5, 7, 13])]
DEV = [(d, [p for p in (3, 5, 7, 11) if d % p == 0]) for d in [3, 5, 7, 11, 15, 21, 33, 35, 55, 77, 105, 165, 231, 385, 1155]]
ho = counts(HELD); dv = counts(DEV)
results['checks']['M1_held_out_counts'] = {'counts': ho, 'protocol_values': {'primitive_characters': 528, 'canonical_classes': 268, 'real': 8}, 'pass': ho['primitive_characters'] == 528 and ho['canonical_classes'] == 268 and ho['real_characters'] == 8}
results['checks']['M2_development_counts'] = {'counts': dv, 'frozen_list_size': 247, 'real': 15, 'pass': dv['canonical_classes'] == 247 and dv['real_characters'] == 15}
results['checks']['M3_held_out_primes_supported'] = {'primes_used': sorted({p for _, dp in HELD for p in dp}), 'supported_by_candidate': sorted(h.DL), 'pass': {p for _, dp in HELD for p in dp} <= set(h.DL)}
passed = lambda v: bool(v) if isinstance(v, bool) else bool(v['pass'])
results['all_pass'] = all(passed(v) for v in results['checks'].values())
with open(OUT, 'w', encoding='utf-8') as f: f.write(json.dumps(results, indent=1, sort_keys=True, default=str) + '\n')
for k, v in results['checks'].items(): print(k, 'PASS' if passed(v) else 'FAIL', '' if isinstance(v, bool) else {kk: vv for kk, vv in v.items() if kk != 'pass'})
print('all pass:', results['all_pass'])
