#!/usr/bin/env python3
# CALIBRATION_VERIFY_v1.6: self-contained independent check. Supersedes v1.5 (retained unchanged).
# v1.6 adds: every residual value must be finite (NaN and infinities fail); malformed or ragged rows fail cleanly;
# any unexpected error fails closed. It shares NO code with the calibration script.
# Arithmetic: 60-digit Decimal natural logarithms (Decimal.ln, not math.log) and Decimal sums and means.
# Readiness: its own integer expression of ceil(4n/5), cross-checked against an exact Fraction in the harness.
# Parsing: its own CSV reader and numeric grammar.
# Tolerance: each Decimal result is converted to the nearest double and compared with the stored float by absolute
# difference <= 1e-12. Stored values are shortest round-trip floats. No other rounding is applied.
# Residuals: ALL SIX columns are recomputed and compared: class_key (exact), log_O, log_P_D, log_P_F, L_D, L_F.
# Output: three results on separate lines: CONSTANTS_AGREE, RESIDUALS_AGREE (six columns), ELIGIBLE_SET_AGREE.
# Exit: 0 if all three pass; 2 otherwise; 3 usage.
import sys, os, json, csv, io, re, math, hashlib
from decimal import Decimal, getcontext

getcontext().prec = 60
TOL = 1e-12
POOL_COLUMNS = ['class_key', 'conjugate_key', 'canonical', 'conductor', 'parity', 'is_real', 'status',
                'eligible_D', 'eligible_F', 'exclusion_reason', 'O_full', 'P_D', 'P_F']
FROZEN_REQUIRED = ['class_key', 'conductor', 'parity', 'is_real']
RESIDUAL_COLUMNS = ['class_key', 'log_O', 'log_P_D', 'log_P_F', 'L_D', 'L_F']
NUMERIC = re.compile(r'[+-]?(?:[0-9]+\.[0-9]*|\.[0-9]+|[0-9]+)(?:[eE][+-]?[0-9]+)?')
UNAVAILABLE = 'UNAVAILABLE'
PREDICTION_SCHEMA = ('D and F predictions are required for eligible classes only; '
                     'excluded classes carry the exact token UNAVAILABLE in both prediction fields')


def required_minimum(n_frozen):
    # ceil(4 n / 5) written as a negated floor division, deliberately different from the script's expression
    return -((-4 * n_frozen) // 5)


class Fail(Exception):
    pass


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def read_csv_checked(path, expected_sha, what):
    try:
        with open(path, 'rb') as handle:
            raw = handle.read()
    except OSError as error:
        raise Fail(f'cannot read {what}: {error}')
    if sha_bytes(raw) != expected_sha:
        raise Fail(f'input hash mismatch: {what}')
    try:
        text = raw.decode('utf-8')
    except UnicodeDecodeError as error:
        raise Fail(f'{what} is not UTF-8: {error}')
    table = list(csv.reader(io.StringIO(text, newline='')))
    return table[0], table[1:]


def parse_num(token, what):
    if NUMERIC.fullmatch(token) is None:
        raise Fail(f'malformed numeric token in {what}: {token!r}')
    value = float(token)
    if not math.isfinite(value) or value <= 0.0:
        raise Fail(f'non-positive or non-finite value in {what}: {token!r}')
    return value


def run(manifest_path, outdir):
    results = {}
    with open(manifest_path, encoding='utf-8') as handle:
        man = json.load(handle)
    n_frozen = man['frozen_pool']['expected_count']
    fh, fb = read_csv_checked(man['frozen_pool']['path'], man['frozen_pool']['sha256'], 'frozen pool manifest')
    fcol = {c: fh.index(c) for c in FROZEN_REQUIRED}
    frozen = {r[fcol['class_key']]: {'conductor': r[fcol['conductor']], 'parity': r[fcol['parity']],
                                     'is_real': r[fcol['is_real']]} for r in fb}
    if len(frozen) != n_frozen:
        raise Fail('frozen manifest row count differs from expected_count')
    ph, pb = read_csv_checked(man['pool_table']['path'], man['pool_table']['sha256'], 'pool table')
    if set(ph) != set(POOL_COLUMNS) or len(ph) != len(POOL_COLUMNS):
        raise Fail('pool table columns differ from the specification')
    pcol = {c: ph.index(c) for c in POOL_COLUMNS}
    rows = []
    for r in pb:
        key = r[pcol['class_key']]
        if key not in frozen:
            raise Fail(f'unexpected class identifier {key!r}')
        status = r[pcol['status']]
        eligible = status == 'VERIFIED' and r[pcol['eligible_D']] == 'True' and r[pcol['eligible_F']] == 'True'
        excluded_ok = eligible or (r[pcol['P_D']] == UNAVAILABLE and r[pcol['P_F']] == UNAVAILABLE)
        if not excluded_ok:
            raise Fail(f'excluded class {key!r} does not mark both predictions as {UNAVAILABLE}')
        observed = parse_num(r[pcol['O_full']], f'O_full of {key!r}')
        pd_ = parse_num(r[pcol['P_D']], f'P_D of {key!r}') if eligible else None
        pf_ = parse_num(r[pcol['P_F']], f'P_F of {key!r}') if eligible else None
        rows.append({'key': key, 'eligible': eligible, 'conductor': r[pcol['conductor']],
                     'is_real': r[pcol['is_real']], 'O': observed, 'PD': pd_, 'PF': pf_})
    if len(rows) != n_frozen:
        raise Fail('pool row count differs from expected_count')
    eligible = sorted((r for r in rows if r['eligible']), key=lambda r: r['key'])
    keys = [r['key'] for r in eligible]
    n = len(eligible)
    if n == 0:
        raise Fail('no eligible classes')
    expected = {}
    for r in eligible:
        lo = Decimal(r['O']).ln()
        lpd = Decimal(r['PD']).ln()
        lpf = Decimal(r['PF']).ln()
        expected[r['key']] = {'log_O': lo, 'log_P_D': lpd, 'log_P_F': lpf, 'L_D': lo - lpd, 'L_F': lo - lpf}
    aD = sum((expected[k]['L_D'] for k in keys), Decimal(0)) / n
    aF = sum((expected[k]['L_F'] for k in keys), Decimal(0)) / n
    aC = (aD + aF) / 2
    results['expected'] = {'alpha_D': aD, 'alpha_F': aF, 'alpha_common': aC, 'keys': keys, 'n': n,
                           'n_pool': len(rows), 'n_excluded': len(rows) - n, 'rows': rows, 'frozen': frozen,
                           'man': man}
    return results


def main(manifest_path, outdir):
    lines = []
    ok_all = True
    try:
        exp = run(manifest_path, outdir)
    except Fail as error:
        print(f'CONSTANTS_AGREE: FAIL (inputs could not be re-derived: {error})')
        print('RESIDUALS_AGREE: FAIL (inputs could not be re-derived)')
        print('ELIGIBLE_SET_AGREE: FAIL (inputs could not be re-derived)')
        return 2
    constants_path = os.path.join(outdir, 'CALIBRATION_CONSTANTS.json')
    if not os.path.exists(constants_path):
        print('CONSTANTS_AGREE: FAIL (no constants file; a readiness stop produces none)')
        print('RESIDUALS_AGREE: FAIL (no residual file)')
        print('ELIGIBLE_SET_AGREE: FAIL (no eligible set recorded)')
        return 2
    with open(constants_path, encoding='utf-8') as handle:
        const = json.load(handle)

    # 1. constants
    bad, worst = [], 0.0
    for name in ('alpha_D', 'alpha_F', 'alpha_common'):
        diff = abs(const[name] - float(exp['expected'][name]))
        worst = max(worst, diff)
        if diff > TOL:
            bad.append(name)
    if bad:
        lines.append(f"CONSTANTS_AGREE: FAIL ({', '.join(bad)} differ beyond {TOL:g})")
        ok_all = False
    else:
        lines.append(f"CONSTANTS_AGREE: PASS (alpha_D, alpha_F, alpha_common within {TOL:g}; max difference {worst:.3e})")

    # 2. residuals: all six columns. Every value must be finite; malformed or ragged rows fail cleanly.
    residual_problems, worst_r, rows_checked = [], 0.0, 0
    table = None
    try:
        with open(os.path.join(outdir, 'CALIBRATION_RESIDUALS.csv'), newline='', encoding='utf-8') as handle:
            table = list(csv.reader(handle))
    except (OSError, UnicodeDecodeError) as error:
        residual_problems.append(f'cannot read residual file: {error}')
    if table is not None:
        if not table or table[0] != RESIDUAL_COLUMNS:
            residual_problems.append(f'residual header differs from {RESIDUAL_COLUMNS}')
        body = table[1:] if table else []
        for lineno, raw in enumerate(body, start=2):
            if len(raw) != len(RESIDUAL_COLUMNS):
                residual_problems.append(f'malformed residual row at line {lineno} '
                                         f'(expected {len(RESIDUAL_COLUMNS)} fields, found {len(raw)})')
        if not residual_problems:
            if [r[0] for r in body] != exp['expected']['keys']:
                residual_problems.append('residual class identifiers differ from the eligible set')
            else:
                column_failures = set()
                for raw in body:
                    rows_checked += 1
                    key = raw[0]
                    e = exp_row_values(exp, key)
                    for col_index, name in enumerate(RESIDUAL_COLUMNS[1:], start=1):
                        try:
                            stored = float(raw[col_index])
                        except ValueError:
                            column_failures.add(name)
                            continue
                        if not math.isfinite(stored):
                            column_failures.add(name)
                            continue
                        diff = abs(stored - float(e[name]))
                        if not math.isfinite(diff):
                            column_failures.add(name)
                            continue
                        worst_r = max(worst_r, diff)
                        if diff > TOL:
                            column_failures.add(name)
                if column_failures:
                    residual_problems.append(f"columns differ beyond {TOL:g} or are not finite: {sorted(column_failures)}")
    if residual_problems:
        lines.append(f"RESIDUALS_AGREE: FAIL ({'; '.join(residual_problems)})")
        ok_all = False
    else:
        lines.append(f"RESIDUALS_AGREE: PASS ({rows_checked} eligible classes; all six columns: "
                     f"class_key, log_O, log_P_D, log_P_F, L_D, L_F; all values finite; max difference {worst_r:.3e})")

    # 3. eligible set, partition, schema, readiness (recomputed with an independent threshold expression)
    problems = []
    n = exp['expected']['n']
    if const.get('eligible_class_keys') != exp['expected']['keys']:
        problems.append('recorded eligible set differs from the independent set')
    if const.get('n_eligible') != n:
        problems.append('n_eligible differs')
    if const.get('n_pool') != exp['expected']['n_pool'] or const.get('n_excluded') != exp['expected']['n_excluded']:
        problems.append('partition counts differ')
    if const.get('prediction_schema') != PREDICTION_SCHEMA:
        problems.append('prediction schema differs')
    man = exp['expected']['man']
    if (const.get('inputs', {}).get('frozen_pool_sha256') != man['frozen_pool']['sha256']
            or const.get('inputs', {}).get('pool_table_sha256') != man['pool_table']['sha256']):
        problems.append('input hashes differ from the manifest')
    eligible_rows = [r for r in exp['expected']['rows'] if r['eligible']]
    frozen = exp['expected']['frozen']
    conditions = {
        'A_overall_eligibility': n >= required_minimum(man['frozen_pool']['expected_count']),
        'B1_conductor_coverage': {f['conductor'] for f in frozen.values()} <= {r['conductor'] for r in eligible_rows},
        'B2_real_character_coverage': any(r['is_real'] == 'True' for r in eligible_rows),
        'B3_non_real_coverage': any(r['is_real'] == 'False' for r in eligible_rows),
    }
    if not all(conditions.values()):
        problems.append(f"readiness not met by recomputation: {[k for k, v in conditions.items() if not v]}")
    if const.get('readiness', {}).get('outcome') != 'PASS':
        problems.append('constants file does not record readiness PASS')
    try:
        with open(os.path.join(outdir, 'READINESS_REPORT.json'), encoding='utf-8') as handle:
            report = json.load(handle)
        if report.get('conditions') != conditions or report.get('readiness_pass') is not True:
            problems.append('READINESS_REPORT.json differs from the recomputed conditions')
    except (OSError, ValueError):
        problems.append('READINESS_REPORT.json missing or unreadable')
    if problems:
        lines.append(f"ELIGIBLE_SET_AGREE: FAIL ({'; '.join(problems)})")
        ok_all = False
    else:
        lines.append(f"ELIGIBLE_SET_AGREE: PASS ({n} eligible classes identical in the residual file and constants file; "
                     f"excluded classes carry UNAVAILABLE; readiness recomputed and matching)")
    for line in lines:
        print(line)
    return 0 if ok_all else 2


def exp_row_values(exp, key):
    # Recomputes the six values for one eligible class from the raw inputs held by run().
    for r in exp['expected']['rows']:
        if r['key'] == key:
            lo = Decimal(r['O']).ln()
            lpd = Decimal(r['PD']).ln()
            lpf = Decimal(r['PF']).ln()
            return {'log_O': lo, 'log_P_D': lpd, 'log_P_F': lpf, 'L_D': lo - lpd, 'L_F': lo - lpf}
    raise Fail(f'no eligible row for {key!r}')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('usage: CALIBRATION_VERIFY_v1.6.py MANIFEST.json OUTDIR', file=sys.stderr)
        sys.exit(3)
    try:
        code = main(sys.argv[1], sys.argv[2])
    except Exception as error:   # fail closed: any unexpected error is a failed verification, never a pass
        print(f'CONSTANTS_AGREE: FAIL (verifier error: {type(error).__name__})')
        print('RESIDUALS_AGREE: FAIL (verifier error)')
        print('ELIGIBLE_SET_AGREE: FAIL (verifier error)')
        code = 2
    sys.exit(code)
