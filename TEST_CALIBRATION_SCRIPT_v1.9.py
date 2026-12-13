#!/usr/bin/env python3
# TEST_CALIBRATION_SCRIPT_v1.9: synthetic inputs only (v1.8 cases retained; pin and exclusion-reason controls added) (v1.7 cases retained; blocking population-reconciliation controls added) (v1.6 cases retained; Decimal constants, tolerance boundaries added) (v1.5 cases retained; non-finite, ragged and NC3 cases added) (v1.4 cases retained; stage-ordering and six-column cases added), in a temporary directory removed at the end.
# The synthetic design mirrors the frozen manifest's shape: a single-class conductor whose only class is real,
# singleton conductor-parity strata inside larger conductors, and parity encoded as even and odd.
# Expected exits: 0 constants written (readiness PASS); 2 refusal, no new output; 3 usage; 4 readiness stop.
import sys, os, json, csv, random, subprocess, tempfile, shutil, hashlib, math, platform, time, copy, re
from fractions import Fraction
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, 'CALIBRATION_CONSTANTS_SCRIPT_v1.5.py')
VERIFY = os.path.join(HERE, 'CALIBRATION_VERIFY_v1.9.py')
LOG = os.path.join(HERE, 'CALIBRATION_SCRIPT_TEST_LOG_v1.9.json')
POOL_COLUMNS = ['class_key', 'conjugate_key', 'canonical', 'conductor', 'parity', 'is_real', 'status',
                'eligible_D', 'eligible_F', 'exclusion_reason', 'O_full', 'P_D', 'P_F']
FROZEN_COLUMNS = ['class_key', 'conductor', 'exponents', 'parity', 'is_real']
N = 247
UN = 'UNAVAILABLE'
REASON = 'synthetic: zero list failed verification'
TOKENS = ['abc', '1_0', 'nan', 'NaN', 'inf', '-inf', 'Infinity', '', ' 1.0', '1.0 ', 'np.float64(1.0)',
          '1e400', '0', '0.0', '-1.0', '1,0', '+-1', '1.0.0', '--1', '1e', '.',
          'unavailable', 'UNAVAILABLE ', 'NA', 'None', 'null']


def conductor_of(i):
    if i == 246:
        return '3'
    if i < 100:
        return '5'
    if i < 200:
        return '15'
    return '21'


def parity_of(i):
    return 'odd' if i in (7, 120, 230) else 'even'


REAL = {0, 50, 100, 150, 246}


def is_real_of(i):
    return 'True' if i in REAL else 'False'


EXCL = 240   # a class that is excluded in the base dataset (asserted below)


def base_eligible(i):
    return i < 200 or i == 246 or 200 <= i <= 205


def sha(path):
    with open(path, 'rb') as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def set_verified(row, verified, reason=REASON):
    row['status'] = 'VERIFIED' if verified else 'NOT VERIFIED'
    row['eligible_D'] = row['eligible_F'] = str(verified)
    row['exclusion_reason'] = '' if verified else reason
    row['P_D'] = repr(row['_pd']) if verified else UN
    row['P_F'] = repr(row['_pf']) if verified else UN


def make_base(seed=20261212):
    rng = random.Random(seed)
    frozen, pool = [], []
    for i in range(N):
        key = f"K{i + 1:03d}"
        cond, par, real = conductor_of(i), parity_of(i), is_real_of(i)
        frozen.append({'class_key': key, 'conductor': cond, 'exponents': '1', 'parity': par, 'is_real': real})
        o = rng.uniform(0.5, 2.0)
        row = {'class_key': key, 'conjugate_key': 'C' + key, 'canonical': 'True', 'conductor': cond,
               'parity': par, 'is_real': real, 'O_full': repr(o),
               '_pd': o * math.exp(rng.gauss(0.2, 0.1)), '_pf': o * math.exp(rng.gauss(-0.1, 0.1))}
        set_verified(row, base_eligible(i))
        pool.append(row)
    assert not base_eligible(EXCL) and base_eligible(246), 'harness design: EXCL must be an excluded row'
    return frozen, pool


def write_case(root, name, frozen, pool, pool_columns=None, frozen_columns=None, sha_override=None, frozen_path_override=None):
    d = os.path.join(root, name)
    os.makedirs(d)
    fpath, ppath = os.path.join(d, 'frozen.csv'), os.path.join(d, 'pool.csv')
    with open(fpath, 'w', newline='', encoding='utf-8') as handle:
        w = csv.DictWriter(handle, fieldnames=frozen_columns or FROZEN_COLUMNS, lineterminator='\n', extrasaction='ignore')
        w.writeheader(); w.writerows(frozen)
    with open(ppath, 'w', newline='', encoding='utf-8') as handle:
        w = csv.DictWriter(handle, fieldnames=pool_columns or POOL_COLUMNS, lineterminator='\n', extrasaction='ignore')
        w.writeheader(); w.writerows(pool)
    manifest = {'frozen_pool': {'path': frozen_path_override or fpath, 'sha256': sha(fpath), 'expected_count': N},
                'pool_table': {'path': ppath, 'sha256': sha(ppath)}}
    if sha_override == 'pool':
        manifest['pool_table']['sha256'] = '0' * 64
    if sha_override == 'frozen':
        manifest['frozen_pool']['sha256'] = '0' * 64
    mpath = os.path.join(d, 'manifest.json')
    with open(mpath, 'w', encoding='utf-8') as handle:
        json.dump(manifest, handle, indent=1)
    return mpath


def run(args):
    proc = subprocess.run([sys.executable, SCRIPT] + args, capture_output=True, text=True)
    return proc.returncode, proc.stderr.strip()


def run_verify(manifest, outdir):
    with open(manifest, encoding='utf-8') as handle:
        man = json.load(handle)
    pinned_sha = sha(man['frozen_pool']['path'])
    pinned_count = str(man['frozen_pool']['expected_count'])
    proc = subprocess.run([sys.executable, VERIFY, manifest, outdir, '--expected-frozen-sha256', pinned_sha,
                           '--expected-count', pinned_count], capture_output=True, text=True)
    return proc.returncode, proc.stdout, proc.stderr


results = []


def record(name, expected, code, outdir, stderr, extra_ok=True):
    partial = os.path.exists(outdir + '.partial')
    if expected == 0:
        ok = (code == 0 and os.path.exists(os.path.join(outdir, 'CALIBRATION_CONSTANTS.json'))
              and os.path.exists(os.path.join(outdir, 'READINESS_REPORT.json')) and extra_ok)
        new = os.path.isdir(outdir)
    elif expected == 4:
        ok = (code == 4 and os.path.isfile(os.path.join(outdir, 'READINESS_REPORT.json'))
              and not os.path.exists(os.path.join(outdir, 'CALIBRATION_CONSTANTS.json'))
              and not os.path.exists(os.path.join(outdir, 'CALIBRATION_RESIDUALS.csv'))
              and not partial and extra_ok)
        new = os.path.isdir(outdir)
    else:
        ok = code == expected and not os.path.exists(outdir) and not partial and extra_ok
        new = os.path.exists(outdir) or partial
    results.append({'case': name, 'expected_exit': expected, 'actual_exit': code,
                    'new_output_written': new, 'passed': ok, 'message': stderr[:160]})


def report_of(outdir):
    with open(os.path.join(outdir, 'READINESS_REPORT.json'), encoding='utf-8') as handle:
        return json.load(handle)


def mark(pool, predicate, reason=REASON):
    for idx, row in enumerate(pool):
        set_verified(row, predicate(idx, row), reason)


ARCHIVE_SHA256 = None
EXTRACTION_ID = None


def main():
    root = tempfile.mkdtemp(prefix='calib_tests_v19_')
    try:
        frozen, base_pool = make_base()

        # A. valid dataset and the readiness gate
        m_valid = write_case(root, 'valid', frozen, copy.deepcopy(base_pool))
        out_valid = os.path.join(root, 'out_valid')
        code, err = run([m_valid, out_valid]); record('valid_all_conditions_pass', 0, code, out_valid, err)
        rep = report_of(out_valid)
        expected_pairs = len({(conductor_of(i), parity_of(i)) for i in range(N)})
        record('diagnostic_table_is_complete_on_pass', 0, 0, out_valid, '',
               extra_ok=(len(rep['diagnostic_conductor_parity_table_not_a_gate']) == expected_pairs
                         and len(rep['conductor_table']) == 4 and rep['readiness_pass'] is True))

        pool = copy.deepcopy(base_pool); mark(pool, lambda i, r: i < 100 or 100 <= i < 190 or i == 246 or 200 <= i <= 206)
        m = write_case(root, 'b198', frozen, pool)
        out = os.path.join(root, 'out_b198'); code, err = run([m, out]); record('boundary_198_eligible_all_conditions_pass', 0, code, out, err)

        pool = copy.deepcopy(base_pool); mark(pool, lambda i, r: (i < 100 or 100 <= i < 190 or i == 246 or 200 <= i <= 206) and i != 205)
        m = write_case(root, 'b197', frozen, pool)
        out_197 = os.path.join(root, 'out_b197'); code, err = run([m, out_197])
        rep = report_of(out_197) if os.path.isfile(os.path.join(out_197, 'READINESS_REPORT.json')) else {}
        record('boundary_197_eligible_stops_on_condition_A', 4, code, out_197, err,
               extra_ok=(rep.get('n_eligible') == 197 and rep.get('conditions', {}).get('A_overall_eligibility') is False
                         and rep.get('conditions', {}).get('B1_conductor_coverage') is True))
        before = (sha(os.path.join(root, 'b197', 'frozen.csv')), sha(os.path.join(root, 'b197', 'pool.csv')))
        out_197b = os.path.join(root, 'out_b197_again'); run([m, out_197b])
        after = (sha(os.path.join(root, 'b197', 'frozen.csv')), sha(os.path.join(root, 'b197', 'pool.csv')))
        record('stop_leaves_inputs_unchanged_and_report_byte_identical', 4, 4, out_197b, '',
               extra_ok=(before == after and sha(os.path.join(out_197, 'READINESS_REPORT.json')) == sha(os.path.join(out_197b, 'READINESS_REPORT.json'))))

        # B1: a conductor with no eligible class stops, even with 198 or more eligible overall
        pool = copy.deepcopy(base_pool); mark(pool, lambda i, r: base_eligible(i) and i != 246)
        m = write_case(root, 'noc3', frozen, pool)
        out = os.path.join(root, 'out_noc3'); code, err = run([m, out])
        rep = report_of(out) if os.path.isfile(os.path.join(out, 'READINESS_REPORT.json')) else {}
        record('missing_conductor_stops_although_count_sufficient', 4, code, out, err,
               extra_ok=(rep.get('failing_conductors') == ['3'] and rep.get('conditions', {}).get('A_overall_eligibility') is True
                         and rep.get('conditions', {}).get('B1_conductor_coverage') is False))

        # B2: no eligible real character, although 198 or more are eligible overall
        pool = copy.deepcopy(base_pool); mark(pool, lambda i, r: is_real_of(i) == 'False')
        m = write_case(root, 'noreal', frozen, pool)
        out = os.path.join(root, 'out_noreal'); code, err = run([m, out])
        rep = report_of(out) if os.path.isfile(os.path.join(out, 'READINESS_REPORT.json')) else {}
        record('missing_real_category_stops', 4, code, out, err,
               extra_ok=(rep.get('conditions', {}).get('B2_real_character_coverage') is False
                         and 'real' in rep.get('failing_categories', [])))

        # B3: no eligible non-real class (structurally implies condition A failure with only 5 real classes)
        pool = copy.deepcopy(base_pool); mark(pool, lambda i, r: is_real_of(i) == 'True')
        m = write_case(root, 'nonreal', frozen, pool)
        out = os.path.join(root, 'out_nonreal'); code, err = run([m, out])
        rep = report_of(out) if os.path.isfile(os.path.join(out, 'READINESS_REPORT.json')) else {}
        record('missing_non_real_category_stops', 4, code, out, err,
               extra_ok=(rep.get('conditions', {}).get('B3_non_real_coverage') is False
                         and rep.get('conditions', {}).get('A_overall_eligibility') is False))

        # C. the intended distinction: a withheld singleton conductor-parity stratum whose conductor remains
        # represented by the opposite parity does NOT stop calibration; the diagnostic table still shows it
        pool = copy.deepcopy(base_pool); mark(pool, lambda i, r: base_eligible(i) and i != 7)
        m = write_case(root, 'singleton_stratum', frozen, pool)
        out = os.path.join(root, 'out_singleton'); code, err = run([m, out])
        rep = report_of(out) if os.path.isfile(os.path.join(out, 'READINESS_REPORT.json')) else {}
        diag = {(d['conductor'], d['parity']): d for d in rep.get('diagnostic_conductor_parity_table_not_a_gate', [])}
        record('withheld_singleton_stratum_with_opposite_parity_passes_gate', 0, code, out, err,
               extra_ok=(diag.get(('5', 'odd'), {}).get('eligible') == 0 and diag.get(('5', 'odd'), {}).get('excluded') == 1
                         and rep.get('conditions', {}).get('B1_conductor_coverage') is True))

        # D. all excluded
        pool = copy.deepcopy(base_pool); mark(pool, lambda i, r: False)
        m = write_case(root, 'allex', frozen, pool)
        out = os.path.join(root, 'out_allex'); code, err = run([m, out])
        rep = report_of(out) if os.path.isfile(os.path.join(out, 'READINESS_REPORT.json')) else {}
        record('no_eligible_classes_is_a_readiness_stop_not_refusal', 4, code, out, err,
               extra_ok=(rep.get('n_eligible') == 0 and sorted(rep.get('failing_conductors', [])) == ['15', '21', '3', '5']))

        # threshold formula against exact rational arithmetic
        spec = importlib.util.spec_from_file_location('calib_v14_t', SCRIPT)
        calib = importlib.util.module_from_spec(spec); spec.loader.exec_module(calib)
        formula_ok = all(calib.minimum_eligible(n) == math.ceil(Fraction(4, 5) * n) for n in range(1, 1001))
        results.append({'case': 'threshold_formula_equals_exact_ceiling_1_to_1000', 'expected_exit': 0, 'actual_exit': 0,
                        'new_output_written': False, 'passed': formula_ok and calib.minimum_eligible(247) == 198,
                        'message': f"minimum_eligible(247)={calib.minimum_eligible(247)}"})

        # E. determinism of the pass path
        out_a, out_b = os.path.join(root, 'det_a'), os.path.join(root, 'det_b')
        ca, _ = run([m_valid, out_a]); cb, _ = run([m_valid, out_b])
        same = all(sha(os.path.join(out_a, f)) == sha(os.path.join(out_b, f))
                   for f in ('CALIBRATION_CONSTANTS.json', 'CALIBRATION_RESIDUALS.csv', 'READINESS_REPORT.json'))
        results.append({'case': 'repeated_pass_runs_byte_identical', 'expected_exit': 0, 'actual_exit': ca + cb,
                        'new_output_written': True, 'passed': ca == 0 and cb == 0 and same,
                        'message': 'constants, residuals and readiness report identical; run records may differ by timestamp'})

        # F. malformed tokens by field and row type
        for field, row_index, label in [('O_full', 0, 'eligible_O'), ('P_D', 0, 'eligible_P_D'), ('P_F', 0, 'eligible_P_F'),
                                        ('O_full', EXCL, 'excluded_O'), ('P_D', EXCL, 'excluded_P_D'), ('P_F', EXCL, 'excluded_P_F')]:
            for i, tok in enumerate(TOKENS):
                pool = copy.deepcopy(base_pool); pool[row_index][field] = tok
                m = write_case(root, f'{label}_{i}', frozen, pool)
                out = os.path.join(root, f'out_{label}_{i}'); code, err = run([m, out])
                record(f'malformed_{label}[{tok!r}]', 2, code, out, err)
        for field in ('P_D', 'P_F'):
            for value in ('1.5', '0.75'):
                pool = copy.deepcopy(base_pool); pool[EXCL][field] = value
                m = write_case(root, f'exnum_{field}_{value}', frozen, pool)
                out = os.path.join(root, f'out_exnum_{field}_{value}'); code, err = run([m, out])
                record(f'excluded_row_with_numeric_{field}[{value}]', 2, code, out, err)
        pool = copy.deepcopy(base_pool); pool[EXCL]['P_D'] = repr(1.2); pool[EXCL]['P_F'] = repr(0.9)
        m = write_case(root, 'exnum_both', frozen, pool)
        out = os.path.join(root, 'out_exnum_both'); code, err = run([m, out]); record('excluded_row_with_both_predictions', 2, code, out, err)
        for field in ('P_D', 'P_F'):
            pool = copy.deepcopy(base_pool); pool[0][field] = UN
            m = write_case(root, f'elig_un_{field}', frozen, pool)
            out = os.path.join(root, f'out_elig_un_{field}'); code, err = run([m, out])
            record(f'eligible_row_marked_UNAVAILABLE_{field}', 2, code, out, err)

        # G. input integrity, identifiers and stratum consistency
        m = write_case(root, 'hash_pool', frozen, copy.deepcopy(base_pool), sha_override='pool')
        out = os.path.join(root, 'out_hp'); code, err = run([m, out]); record('input_hash_mismatch_pool', 2, code, out, err)
        m = write_case(root, 'hash_frozen', frozen, copy.deepcopy(base_pool), sha_override='frozen')
        out = os.path.join(root, 'out_hf'); code, err = run([m, out]); record('input_hash_mismatch_frozen', 2, code, out, err)
        pool = copy.deepcopy(base_pool); pool[10]['class_key'] = 'K999'
        m = write_case(root, 'unexp', frozen, pool)
        out = os.path.join(root, 'out_unexp'); code, err = run([m, out]); record('unexpected_class_identifier', 2, code, out, err)
        pool = copy.deepcopy(base_pool); del pool[100]
        m = write_case(root, 'missid', frozen, pool)
        out = os.path.join(root, 'out_missid'); code, err = run([m, out]); record('missing_class_identifier', 2, code, out, err)
        pool = copy.deepcopy(base_pool); pool[11]['class_key'] = pool[10]['class_key']
        m = write_case(root, 'dup', frozen, pool)
        out = os.path.join(root, 'out_dup'); code, err = run([m, out]); record('duplicate_class', 2, code, out, err)
        pool = copy.deepcopy(base_pool); pool[0]['parity'] = '0'
        m = write_case(root, 'pool_parity01', frozen, pool)
        out = os.path.join(root, 'out_pp01'); code, err = run([m, out]); record('pool_parity_encoded_0_1_refused_manifest_uses_even_odd', 2, code, out, err)
        bad = copy.deepcopy(frozen); bad[5]['parity'] = '0'
        m = write_case(root, 'frozen_parity01', bad, copy.deepcopy(base_pool))
        out = os.path.join(root, 'out_fp01'); code, err = run([m, out]); record('frozen_parity_encoded_0_1_refused', 2, code, out, err)
        pool = copy.deepcopy(base_pool); pool[0]['is_real'] = 'yes'
        m = write_case(root, 'realbad', frozen, pool)
        out = os.path.join(root, 'out_realbad'); code, err = run([m, out]); record('invalid_is_real_value', 2, code, out, err)
        pool = copy.deepcopy(base_pool); pool[50]['is_real'] = 'False'   # class K051 is a real character in the manifest
        m = write_case(root, 'realmis', frozen, pool)
        out = os.path.join(root, 'out_realmis'); code, err = run([m, out]); record('is_real_differs_from_frozen_manifest', 2, code, out, err)
        pool = copy.deepcopy(base_pool); pool[7]['conductor'] = '99'
        m = write_case(root, 'stratmis', frozen, pool)
        out = os.path.join(root, 'out_stratmis'); code, err = run([m, out]); record('pool_conductor_differs_from_frozen', 2, code, out, err)
        m = write_case(root, 'frozen_nois_real', frozen, copy.deepcopy(base_pool), frozen_columns=['class_key', 'conductor', 'exponents', 'parity'])
        out = os.path.join(root, 'out_fnr'); code, err = run([m, out]); record('frozen_manifest_missing_is_real', 2, code, out, err)
        m = write_case(root, 'pool_nois_real', frozen, copy.deepcopy(base_pool), pool_columns=[c for c in POOL_COLUMNS if c != 'is_real'])
        out = os.path.join(root, 'out_pnr'); code, err = run([m, out]); record('pool_table_missing_is_real', 2, code, out, err)

        # H. eligibility logic
        pool = copy.deepcopy(base_pool); pool[0]['eligible_D'] = 'yes'; pool[0]['eligible_F'] = 'yes'
        m = write_case(root, 'flagbad', frozen, pool)
        out = os.path.join(root, 'out_flagbad'); code, err = run([m, out]); record('invalid_eligibility_flag', 2, code, out, err)
        pool = copy.deepcopy(base_pool); pool[0]['eligible_F'] = 'False'
        m = write_case(root, 'flagdis', frozen, pool)
        out = os.path.join(root, 'out_flagdis'); code, err = run([m, out]); record('eligible_D_F_disagree', 2, code, out, err)
        pool = copy.deepcopy(base_pool); pool[0]['status'] = 'NOT VERIFIED'
        m = write_case(root, 'statbad', frozen, pool)
        out = os.path.join(root, 'out_statbad'); code, err = run([m, out]); record('eligible_but_not_verified', 2, code, out, err)
        pool = copy.deepcopy(base_pool); pool[EXCL]['exclusion_reason'] = ''
        m = write_case(root, 'noreason', frozen, pool)
        out = os.path.join(root, 'out_noreason'); code, err = run([m, out]); record('excluded_row_without_reason', 2, code, out, err)
        pool = copy.deepcopy(base_pool); pool[0]['exclusion_reason'] = 'present'
        m = write_case(root, 'eligreason', frozen, pool)
        out = os.path.join(root, 'out_eligreason'); code, err = run([m, out]); record('eligible_row_with_reason', 2, code, out, err)

        # I. canonical, conjugate, values, files and schema
        pool = copy.deepcopy(base_pool); pool[3]['conjugate_key'] = pool[4]['class_key']
        m = write_case(root, 'conj', frozen, pool)
        out = os.path.join(root, 'out_conj'); code, err = run([m, out]); record('conjugate_double_count', 2, code, out, err)
        pool = copy.deepcopy(base_pool); pool[0]['canonical'] = 'False'
        m = write_case(root, 'noncan', frozen, pool)
        out = os.path.join(root, 'out_noncan'); code, err = run([m, out]); record('non_canonical_flag', 2, code, out, err)
        pool = copy.deepcopy(base_pool); pool[0]['O_full'] = '-2.5'
        m = write_case(root, 'neg', frozen, pool)
        out = os.path.join(root, 'out_neg'); code, err = run([m, out]); record('negative_observed_value_eligible', 2, code, out, err)
        pool = copy.deepcopy(base_pool); pool[EXCL]['O_full'] = '0'
        m = write_case(root, 'zeroO', frozen, pool)
        out = os.path.join(root, 'out_zeroO'); code, err = run([m, out]); record('zero_observed_value_excluded', 2, code, out, err)
        m = write_case(root, 'nofile', frozen, copy.deepcopy(base_pool), frozen_path_override=os.path.join(root, 'no_such.csv'))
        out = os.path.join(root, 'out_nofile'); code, err = run([m, out]); record('nonexistent_input_file', 2, code, out, err)
        m = write_case(root, 'nocol', frozen, copy.deepcopy(base_pool), pool_columns=[c for c in POOL_COLUMNS if c != 'P_F'])
        out = os.path.join(root, 'out_nocol'); code, err = run([m, out]); record('missing_column_P_F', 2, code, out, err)
        m = write_case(root, 'extracol', frozen, copy.deepcopy(base_pool), pool_columns=POOL_COLUMNS + ['note'])
        out = os.path.join(root, 'out_extracol'); code, err = run([m, out]); record('unexpected_extra_column', 2, code, out, err)

        # J. existing output directory and usage
        m = write_case(root, 'exists', frozen, copy.deepcopy(base_pool))
        out = os.path.join(root, 'out_exists'); os.makedirs(out)
        marker = os.path.join(out, 'marker.txt')
        with open(marker, 'w') as handle:
            handle.write('keep')
        code, err = run([m, out])
        intact = os.path.isfile(marker) and open(marker).read() == 'keep'
        added = [f for f in ('CALIBRATION_CONSTANTS.json', 'CALIBRATION_RESIDUALS.csv', 'RUN_RECORD.json', 'READINESS_REPORT.json')
                 if os.path.exists(os.path.join(out, f))]
        listing = sorted(os.listdir(out))
        results.append({'case': 'existing_output_directory_refused_and_untouched', 'expected_exit': 2, 'actual_exit': code,
                        'new_output_written': bool(added) or os.path.exists(out + '.partial'),
                        'passed': code == 2 and intact and not added and listing == ['marker.txt'],
                        'message': f"marker unchanged={intact}; files added={added}; listing={listing}"})
        code, err = run([m_valid])
        results.append({'case': 'usage_error', 'expected_exit': 3, 'actual_exit': code, 'new_output_written': False,
                        'passed': code == 3, 'message': err[:160]})

        # K. verifier: three explicit results and rejection of tampered and stopped outputs
        code, stdout, _ = run_verify(m_valid, out_a)
        lines_ok = all(tag + ': PASS' in stdout for tag in ('CONSTANTS_AGREE', 'RESIDUALS_AGREE', 'ELIGIBLE_SET_AGREE'))
        results.append({'case': 'verifier_agrees_and_reports_three_results', 'expected_exit': 0, 'actual_exit': code,
                        'new_output_written': True, 'passed': code == 0 and lines_ok, 'message': stdout.strip()[:240]})
        tampered = os.path.join(root, 'tam_const'); shutil.copytree(out_a, tampered)
        cpath = os.path.join(tampered, 'CALIBRATION_CONSTANTS.json')
        with open(cpath) as handle:
            c = json.load(handle)
        c['alpha_D'] += 1e-6
        with open(cpath, 'w') as handle:
            json.dump(c, handle, indent=1, sort_keys=True)
        code, stdout, _ = run_verify(m_valid, tampered)
        results.append({'case': 'verifier_flags_tampered_constant', 'expected_exit': 2, 'actual_exit': code, 'new_output_written': True,
                        'passed': code == 2 and 'CONSTANTS_AGREE: FAIL' in stdout and 'RESIDUALS_AGREE: PASS' in stdout,
                        'message': stdout.strip()[:240]})
        tampered = os.path.join(root, 'tam_res'); shutil.copytree(out_a, tampered)
        rpath = os.path.join(tampered, 'CALIBRATION_RESIDUALS.csv')
        lines = open(rpath).read().splitlines(); cols = lines[1].split(','); cols[4] = repr(float(cols[4]) + 1e-6)
        lines[1] = ','.join(cols); open(rpath, 'w').write('\n'.join(lines) + '\n')
        code, stdout, _ = run_verify(m_valid, tampered)
        results.append({'case': 'verifier_flags_tampered_residual', 'expected_exit': 2, 'actual_exit': code, 'new_output_written': True,
                        'passed': code == 2 and 'RESIDUALS_AGREE: FAIL' in stdout, 'message': stdout.strip()[:240]})
        tampered = os.path.join(root, 'tam_set'); shutil.copytree(out_a, tampered)
        cpath = os.path.join(tampered, 'CALIBRATION_CONSTANTS.json')
        with open(cpath) as handle:
            c = json.load(handle)
        c['eligible_class_keys'] = c['eligible_class_keys'][:-1]
        with open(cpath, 'w') as handle:
            json.dump(c, handle, indent=1, sort_keys=True)
        code, stdout, _ = run_verify(m_valid, tampered)
        results.append({'case': 'verifier_flags_tampered_eligible_set', 'expected_exit': 2, 'actual_exit': code, 'new_output_written': True,
                        'passed': code == 2 and 'ELIGIBLE_SET_AGREE: FAIL' in stdout, 'message': stdout.strip()[:240]})
        code, stdout, _ = run_verify(m_valid, out_197)
        results.append({'case': 'verifier_refuses_readiness_stop_output', 'expected_exit': 2, 'actual_exit': code, 'new_output_written': True,
                        'passed': code == 2 and 'CONSTANTS_AGREE: FAIL' in stdout, 'message': stdout.strip()[:240]})

        # M. stage ordering in v1.5: readiness is decided from metadata before any numerical field is parsed
        pool = copy.deepcopy(base_pool)
        mark(pool, lambda i, r: base_eligible(i) and i != 246)     # conductor 3 excluded (stipulated failure)
        pool[0]['O_full'] = 'abc'; pool[1]['P_D'] = 'nan'; pool[EXCL]['P_D'] = 'junk'
        m = write_case(root, 'stop_bad_numerics', frozen, pool)
        out = os.path.join(root, 'out_stop_bad_numerics'); code, err = run([m, out])
        rep = report_of(out) if os.path.isfile(os.path.join(out, 'READINESS_REPORT.json')) else {}
        record('stop_with_malformed_numerics_and_conductor3_failure_exits_4', 4, code, out, err,
               extra_ok=(rep.get('failing_conductors') == ['3'] and rep.get('conditions', {}).get('B1_conductor_coverage') is False))

        pool = copy.deepcopy(base_pool); pool[0]['O_full'] = 'abc'
        m = write_case(root, 'pass_then_bad_numeric', frozen, pool)
        out = os.path.join(root, 'out_pass_then_bad'); code, err = run([m, out])
        record('readiness_pass_then_malformed_numeric_refused_no_output', 2, code, out, err)

        pool = copy.deepcopy(base_pool); mark(pool, lambda i, r: False); pool[EXCL]['P_D'] = '1.5'
        m = write_case(root, 'stop_unparsed_predictions', frozen, pool)
        out = os.path.join(root, 'out_stop_unparsed'); code, err = run([m, out])
        record('stop_path_does_not_parse_excluded_predictions', 4, code, out, err)

        pool = copy.deepcopy(base_pool); pool[0]['status'] = 'BROKEN'
        m = write_case(root, 'metadata_bad_status', frozen, pool)
        out = os.path.join(root, 'out_metadata_bad'); code, err = run([m, out])
        record('metadata_error_refused_before_readiness', 2, code, out, err)

        # N. independent threshold: the verifier's expression, the script's expression and the exact ceiling all agree
        vspec = importlib.util.spec_from_file_location('calib_verify_t', VERIFY)
        vmod = importlib.util.module_from_spec(vspec); vspec.loader.exec_module(vmod)
        thr_ok = all(vmod.required_minimum(n) == math.ceil(Fraction(4, 5) * n) == calib.minimum_eligible(n)
                     for n in range(1, 1001))
        results.append({'case': 'threshold_script_and_verifier_equal_exact_ceiling_1_to_1000', 'expected_exit': 0,
                        'actual_exit': 0, 'new_output_written': False, 'passed': thr_ok and vmod.required_minimum(247) == 198,
                        'message': f"verifier required_minimum(247)={vmod.required_minimum(247)}"})

        # O. verifier: each of the six residual columns is independently recomputed and checked
        for col_index, col_name in enumerate(['class_key', 'log_O', 'log_P_D', 'log_P_F', 'L_D', 'L_F']):
            tampered = os.path.join(root, f'tam6_{col_name}'); shutil.copytree(out_a, tampered)
            rpath = os.path.join(tampered, 'CALIBRATION_RESIDUALS.csv')
            lines = open(rpath).read().splitlines(); cols = lines[1].split(',')
            if col_name == 'class_key':
                cols[0] = 'K999'
            else:
                cols[col_index] = repr(float(cols[col_index]) + 1e-6)
            lines[1] = ','.join(cols); open(rpath, 'w').write('\n'.join(lines) + '\n')
            code, stdout, _ = run_verify(m_valid, tampered)
            named = ('identifiers differ' in stdout) if col_name == 'class_key' else (col_name in stdout)
            results.append({'case': f'verifier_flags_tampered_{col_name}', 'expected_exit': 2, 'actual_exit': code,
                            'new_output_written': True,
                            'passed': code == 2 and 'RESIDUALS_AGREE: FAIL' in stdout and named,
                            'message': stdout.strip()[:240]})

        # P. verifier v1.6: non-finite, malformed and ragged residuals fail cleanly; NC3 consistent wrong constants
        def residual_tamper(name, mutate):
            tampered = os.path.join(root, f'p_{name}'); shutil.copytree(out_a, tampered)
            rpath = os.path.join(tampered, 'CALIBRATION_RESIDUALS.csv')
            with open(rpath, newline='') as handle:
                table = list(csv.reader(handle))
            mutate(table)
            with open(rpath, 'w', newline='') as handle:
                csv.writer(handle, lineterminator='\n').writerows(table)
            code, stdout, stderr = run_verify(m_valid, tampered)
            return code, stdout + stderr
        for col_index, col_name in [(1, 'log_O'), (2, 'log_P_D'), (3, 'log_P_F'), (4, 'L_D'), (5, 'L_F')]:
            for token in ['nan', 'inf', '-inf']:
                def mut(t, ci=col_index, tok=token):
                    t[1][ci] = tok
                code, text = residual_tamper(f'{col_name}_{token}', mut)
                results.append({'case': f'verifier_v16_rejects_{token}_in_{col_name}', 'expected_exit': 2, 'actual_exit': code,
                                'new_output_written': True,
                                'passed': code == 2 and 'RESIDUALS_AGREE: FAIL' in text and col_name in text and 'Traceback' not in text,
                                'message': text.strip()[:200]})
        def mut_short(t):
            t[1] = t[1][:-1]
        code, text = residual_tamper('ragged_short', mut_short)
        results.append({'case': 'verifier_v16_rejects_ragged_short_row', 'expected_exit': 2, 'actual_exit': code, 'new_output_written': True,
                        'passed': code == 2 and 'malformed residual row' in text and 'Traceback' not in text, 'message': text.strip()[:200]})
        def mut_long(t):
            t[1].append('extra')
        code, text = residual_tamper('ragged_long', mut_long)
        results.append({'case': 'verifier_v16_rejects_ragged_long_row', 'expected_exit': 2, 'actual_exit': code, 'new_output_written': True,
                        'passed': code == 2 and 'malformed residual row' in text and 'Traceback' not in text, 'message': text.strip()[:200]})
        def mut_text(t):
            t[1][4] = 'abc'
        code, text = residual_tamper('non_numeric', mut_text)
        results.append({'case': 'verifier_v16_rejects_non_numeric_L_D', 'expected_exit': 2, 'actual_exit': code, 'new_output_written': True,
                        'passed': code == 2 and 'RESIDUALS_AGREE: FAIL' in text and 'L_D' in text and 'Traceback' not in text,
                        'message': text.strip()[:200]})
        def mut_missing_row(t):
            del t[1]
        code, text = residual_tamper('missing_row', mut_missing_row)
        results.append({'case': 'verifier_v16_rejects_missing_residual_row', 'expected_exit': 2, 'actual_exit': code, 'new_output_written': True,
                        'passed': code == 2 and 'RESIDUALS_AGREE: FAIL' in text and 'Traceback' not in text, 'message': text.strip()[:200]})
        def mut_empty(t):
            del t[:]
        code, text = residual_tamper('empty_file', mut_empty)
        results.append({'case': 'verifier_v16_rejects_empty_residual_file', 'expected_exit': 2, 'actual_exit': code, 'new_output_written': True,
                        'passed': code == 2 and 'Traceback' not in text, 'message': text.strip()[:200]})

        def consistent_shift(name, delta_d, delta_f):
            tampered = os.path.join(root, f'nc3_{name}'); shutil.copytree(out_a, tampered)
            rpath = os.path.join(tampered, 'CALIBRATION_RESIDUALS.csv')
            with open(rpath, newline='') as handle:
                table = list(csv.reader(handle))
            for row in table[1:]:
                row[4] = repr(float(row[4]) + delta_d)
                row[5] = repr(float(row[5]) + delta_f)
            cpath = os.path.join(tampered, 'CALIBRATION_CONSTANTS.json')
            with open(cpath, encoding='utf-8') as handle:
                const = json.load(handle)
            const['alpha_D'] += delta_d
            const['alpha_F'] += delta_f
            const['alpha_common'] += (delta_d + delta_f) / 2
            with open(rpath, 'w', newline='') as handle:
                csv.writer(handle, lineterminator='\n').writerows(table)
            with open(cpath, 'w', encoding='utf-8') as handle:
                json.dump(const, handle, indent=1, sort_keys=True)
            mean_d = sum(float(r[4]) for r in table[1:]) / len(table[1:])
            mean_f = sum(float(r[5]) for r in table[1:]) / len(table[1:])
            internally_consistent = abs(mean_d - const['alpha_D']) < 1e-9 and abs(mean_f - const['alpha_F']) < 1e-9
            code, stdout, _ = run_verify(m_valid, tampered)
            results.append({'case': f'NC3_consistent_wrong_constant_{name}_rejected', 'expected_exit': 2, 'actual_exit': code,
                            'new_output_written': True,
                            'passed': code == 2 and internally_consistent and 'CONSTANTS_AGREE: FAIL' in stdout
                                      and 'RESIDUALS_AGREE: FAIL' in stdout,
                            'message': f'internally consistent={internally_consistent}; ' + stdout.strip()[:180]})
        consistent_shift('D_only', 0.01, 0.0)
        consistent_shift('F_only', 0.0, -0.02)
        consistent_shift('both', 0.005, 0.005)

        # Q. verifier v1.7: Decimal throughout; each non-standard JSON constant named individually; tolerance boundaries
        const_path_base = os.path.join(out_a, 'CALIBRATION_CONSTANTS.json')
        with open(const_path_base, encoding='utf-8') as handle:
            const_text = handle.read()
        for key in ['alpha_D', 'alpha_F', 'alpha_common']:
            for token in ['NaN', 'Infinity', '-Infinity']:
                tdir = os.path.join(root, f'q_{key}_{token}'); shutil.copytree(out_a, tdir)
                text = re.sub(rf'("{key}": )[-0-9.eE+]+', rf'\g<1>{token}', const_text, count=1)
                with open(os.path.join(tdir, 'CALIBRATION_CONSTANTS.json'), 'w', encoding='utf-8') as handle:
                    handle.write(text)
                code, stdout, stderr = run_verify(m_valid, tdir)
                results.append({'case': f'verifier_v17_rejects_{token}_in_{key}', 'expected_exit': 2, 'actual_exit': code,
                                'new_output_written': True,
                                'passed': code == 2 and 'CONSTANTS_AGREE: FAIL' in stdout and 'Traceback' not in stdout + stderr,
                                'message': stdout.strip()[:200]})
        for delta, expect, label in [(1e-13, 0, 'within_tolerance'), (1e-11, 2, 'beyond_tolerance')]:
            tdir = os.path.join(root, f'q_bound_{label}'); shutil.copytree(out_a, tdir)
            cdata = json.loads(const_text)
            cdata['alpha_D'] = cdata['alpha_D'] + delta
            with open(os.path.join(tdir, 'CALIBRATION_CONSTANTS.json'), 'w', encoding='utf-8') as handle:
                json.dump(cdata, handle, indent=1, sort_keys=True)
            code, stdout, _ = run_verify(m_valid, tdir)
            results.append({'case': f'verifier_v17_alpha_D_offset_{delta:g}_{label}', 'expected_exit': expect, 'actual_exit': code,
                            'new_output_written': True, 'passed': code == expect, 'message': stdout.strip()[:160]})
        for delta, expect, label in [(1e-13, 0, 'within_tolerance'), (1e-11, 2, 'beyond_tolerance')]:
            tdir = os.path.join(root, f'q_resbound_{label}'); shutil.copytree(out_a, tdir)
            rpath = os.path.join(tdir, 'CALIBRATION_RESIDUALS.csv')
            with open(rpath, newline='') as handle:
                table = list(csv.reader(handle))
            table[1][4] = repr(float(table[1][4]) + delta)
            with open(rpath, 'w', newline='') as handle:
                csv.writer(handle, lineterminator='\n').writerows(table)
            code, stdout, _ = run_verify(m_valid, tdir)
            results.append({'case': f'verifier_v17_L_D_offset_{delta:g}_{label}', 'expected_exit': expect, 'actual_exit': code,
                            'new_output_written': True, 'passed': code == expect, 'message': stdout.strip()[:160]})
        for token in ['Infinity', 'NaN', '1_0', ' 0.5', '0x1p-3']:
            def mut_tok(t, tok=token):
                t[1][4] = tok
            code, text = residual_tamper(f'L_D_token_{token}', mut_tok)
            results.append({'case': f'verifier_v17_rejects_token_{token.strip()}_in_L_D', 'expected_exit': 2, 'actual_exit': code,
                            'new_output_written': True,
                            'passed': code == 2 and 'RESIDUALS_AGREE: FAIL' in text and 'Traceback' not in text,
                            'message': text.strip()[:160]})

        # R. verifier v1.8 blocking controls: the pool must be exactly the frozen population, with matching metadata
        def population_case(name, pool_rows=None, frozen_rows=None):
            m_case = write_case(root, f'r_{name}', frozen_rows or frozen, pool_rows if pool_rows is not None else copy.deepcopy(base_pool))
            code, stdout, stderr = run_verify(m_case, out_a)
            results.append({'case': f'verifier_v18_population_{name}_refused', 'expected_exit': 2, 'actual_exit': code,
                            'new_output_written': True,
                            'passed': code == 2 and 'could not be re-derived' in stdout and 'Traceback' not in stdout + stderr,
                            'message': stdout.strip()[:200]})
        dup_missing = copy.deepcopy(base_pool); dup_missing[11]['class_key'] = dup_missing[10]['class_key']
        population_case('duplicate_plus_missing_key', dup_missing)
        unexpected = copy.deepcopy(base_pool); unexpected[10]['class_key'] = 'K999'
        population_case('unexpected_key', unexpected)
        short = copy.deepcopy(base_pool); del short[100]
        population_case('row_count_short', short)
        parity_bad = copy.deepcopy(base_pool); parity_bad[3]['parity'] = 'odd' if parity_bad[3]['parity'] == 'even' else 'even'
        population_case('parity_mismatch', parity_bad)
        conductor_bad = copy.deepcopy(base_pool); conductor_bad[7]['conductor'] = '99'
        population_case('conductor_mismatch', conductor_bad)
        real_bad = copy.deepcopy(base_pool); real_bad[50]['is_real'] = 'False'
        population_case('is_real_mismatch', real_bad)
        noncanon = copy.deepcopy(base_pool); noncanon[4]['canonical'] = 'False'
        population_case('canonical_false', noncanon)
        conj_double = copy.deepcopy(base_pool); conj_double[3]['conjugate_key'] = conj_double[4]['class_key']
        population_case('conjugate_double_count', conj_double)
        flags_split = copy.deepcopy(base_pool); flags_split[0]['eligible_F'] = 'False'
        population_case('eligibility_flags_disagree', flags_split)
        frozen_parity = copy.deepcopy(frozen); frozen_parity[4]['parity'] = 'odd' if frozen_parity[4]['parity'] == 'even' else 'even'
        population_case('frozen_parity_differs_from_pool', None, frozen_parity)
        frozen_dup = copy.deepcopy(frozen); frozen_dup[5]['class_key'] = frozen_dup[4]['class_key']
        population_case('frozen_duplicate_identifier', None, frozen_dup)
        m_noparity = write_case(root, 'r_frozen_no_parity', frozen, copy.deepcopy(base_pool), frozen_columns=['class_key', 'conductor', 'exponents', 'is_real'])
        code, stdout, stderr = run_verify(m_noparity, out_a)
        results.append({'case': 'verifier_v18_population_frozen_missing_parity_column_refused', 'expected_exit': 2, 'actual_exit': code,
                        'new_output_written': True, 'passed': code == 2 and 'could not be re-derived' in stdout and 'Traceback' not in stdout + stderr,
                        'message': stdout.strip()[:200]})

        # S. verifier v1.9: the frozen population is pinned by the reviewed record; exclusion reasons are checked
        def run_pinned(manifest_path, outdir_path, extra):
            proc = subprocess.run([sys.executable, VERIFY, manifest_path, outdir_path] + extra, capture_output=True, text=True)
            return proc.returncode, proc.stdout + proc.stderr
        valid_frozen = os.path.join(root, 'valid', 'frozen.csv')
        code, text = run_pinned(m_valid, out_a, ['--expected-frozen-sha256', '0' * 64, '--expected-count', '247'])
        results.append({'case': 'verifier_v19_wrong_pinned_frozen_list_refused', 'expected_exit': 2, 'actual_exit': code,
                        'new_output_written': True,
                        'passed': code == 2 and 'could not be re-derived' in text and 'pinned frozen class list' in text and 'Traceback' not in text,
                        'message': text.strip()[:200]})
        code, text = run_pinned(m_valid, out_a, ['--expected-frozen-sha256', sha(valid_frozen), '--expected-count', '246'])
        results.append({'case': 'verifier_v19_wrong_pinned_count_refused', 'expected_exit': 2, 'actual_exit': code,
                        'new_output_written': True,
                        'passed': code == 2 and 'could not be re-derived' in text and 'pinned count' in text,
                        'message': text.strip()[:200]})
        proc = subprocess.run([sys.executable, VERIFY, m_valid, out_a], capture_output=True, text=True)
        results.append({'case': 'verifier_v19_missing_pins_is_usage_error', 'expected_exit': 3, 'actual_exit': proc.returncode,
                        'new_output_written': False, 'passed': proc.returncode == 3, 'message': proc.stderr.strip()[:160]})
        excl_empty = copy.deepcopy(base_pool); excl_empty[EXCL]['exclusion_reason'] = ''
        m_ee = write_case(root, 'r_excl_empty', frozen, excl_empty)
        code, text, _unused = run_verify(m_ee, out_a)
        results.append({'case': 'verifier_v19_excluded_class_without_reason_refused', 'expected_exit': 2, 'actual_exit': code,
                        'new_output_written': True,
                        'passed': code == 2 and 'lacks an exclusion reason' in text and 'could not be re-derived' in text,
                        'message': text.strip()[:200]})
        elig_reason = copy.deepcopy(base_pool); elig_reason[0]['exclusion_reason'] = 'present'
        m_er = write_case(root, 'r_elig_reason', frozen, elig_reason)
        code, text, _unused = run_verify(m_er, out_a)
        results.append({'case': 'verifier_v19_eligible_class_with_reason_refused', 'expected_exit': 2, 'actual_exit': code,
                        'new_output_written': True,
                        'passed': code == 2 and 'carries an exclusion reason' in text and 'could not be re-derived' in text,
                        'message': text.strip()[:200]})

        # L. static
        text = open(SCRIPT, encoding='utf-8').read()
        code_lines = '\n'.join(ln for ln in text.splitlines() if not ln.lstrip().startswith('#'))
        no_eval = re.search(r'\beval\s*\(', code_lines) is None
        no_numpy = 'numpy' not in code_lines
        results.append({'case': 'no_dynamic_evaluation_or_numpy_in_code', 'expected_exit': 0, 'actual_exit': 0,
                        'new_output_written': False, 'passed': no_eval and no_numpy,
                        'message': f"no eval call={no_eval}; no numpy={no_numpy}"})
    finally:
        shutil.rmtree(root, ignore_errors=True)

    passed = sum(1 for r in results if r['passed'])
    summary = {'archive_sha256': ARCHIVE_SHA256, 'extraction_id': EXTRACTION_ID, 'placeholders_used': 0,
               'run_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
               'python': platform.python_version(), 'platform': platform.platform(),
               'script_sha256': sha(SCRIPT), 'verifier_sha256': sha(VERIFY), 'harness_sha256': sha(os.path.abspath(__file__)),
               'schema': 'predictions for eligible classes only; excluded rows carry UNAVAILABLE; parity even/odd; is_real True/False; readiness gate v1.4 (conductor + real + non-real)',
               'cases': len(results), 'passed': passed, 'failed': len(results) - passed, 'results': results}
    with open(LOG, 'w', encoding='utf-8') as handle:
        json.dump(summary, handle, indent=1, sort_keys=True)
    for r in results:
        if not r['passed']:
            print(f"FAIL {r['case']}: expected {r['expected_exit']}, got {r['actual_exit']}: {r['message'][:140]}")
    print(f"{passed}/{len(results)} cases passed")
    return 0 if passed == len(results) else 1


if __name__ == '__main__':
    _args = sys.argv[1:]
    if '--archive-sha256' in _args:
        ARCHIVE_SHA256 = _args[_args.index('--archive-sha256') + 1]
    if '--extraction-id' in _args:
        EXTRACTION_ID = _args[_args.index('--extraction-id') + 1]
    sys.exit(main())
