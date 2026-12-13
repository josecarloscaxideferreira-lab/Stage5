#!/usr/bin/env python3
# CALIBRATION_VERIFY_v1.7: self-contained independent check. Shares NO code with the calibration script.
# Decimal throughout: every supplied and recomputed number is a Decimal. Recomputed logarithms are 60-digit Decimal.ln.
# Supplied numbers are parsed from their text by a strict grammar and converted with Decimal(text), never with float().
# Non-finite values are rejected before any arithmetic, on both the supplied side and the recomputed side.
# Non-standard JSON constants (NaN, Infinity, -Infinity) are rejected when the constants file is loaded.
# Tolerance (Decimal): absolute difference <= 1e-12 for each of the three constants and each of the six residual columns.
# Residuals: class_key (exact string), log_O, log_P_D, log_P_F, L_D, L_F. Row width is enforced before any indexing.
# Output: three results on separate lines: CONSTANTS_AGREE, RESIDUALS_AGREE, ELIGIBLE_SET_AGREE.
# Exit: 0 if all three pass; 2 otherwise (including any unexpected error, which fails closed); 3 usage.
import sys, os, json, csv, io, re, hashlib
from decimal import Decimal, getcontext

getcontext().prec = 60
TOL = Decimal('1e-12')
POOL_COLUMNS = ['class_key', 'conjugate_key', 'canonical', 'conductor', 'parity', 'is_real', 'status',
                'eligible_D', 'eligible_F', 'exclusion_reason', 'O_full', 'P_D', 'P_F']
FROZEN_REQUIRED = ['class_key', 'conductor', 'parity', 'is_real']
RESIDUAL_COLUMNS = ['class_key', 'log_O', 'log_P_D', 'log_P_F', 'L_D', 'L_F']
NUMERIC = re.compile(r'[+-]?(?:[0-9]+\.[0-9]*|\.[0-9]+|[0-9]+)(?:[eE][+-]?[0-9]+)?')
UNAVAILABLE = 'UNAVAILABLE'
PREDICTION_SCHEMA = ('D and F predictions are required for eligible classes only; '
                     'excluded classes carry the exact token UNAVAILABLE in both prediction fields')


def required_minimum(n_frozen):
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


def parse_dec(token, what, positive=False):
    if not isinstance(token, str) or NUMERIC.fullmatch(token) is None:
        raise Fail(f'malformed numeric token in {what}: {token!r}')
    value = Decimal(token)
    if not value.is_finite():
        raise Fail(f'non-finite value in {what}')
    if positive and value <= 0:
        raise Fail(f'non-positive value in {what}: {token!r}')
    return value


def reject_constant(name):
    raise Fail(f'non-standard JSON constant {name!r} in the constants file')


def derive(manifest_path):
    """Re-derive every expected quantity from the raw inputs. Raises Fail on any input problem."""
    with open(manifest_path, encoding='utf-8') as handle:
        man = json.load(handle)
    n_frozen = man['frozen_pool']['expected_count']
    fh, fb = read_csv_checked(man['frozen_pool']['path'], man['frozen_pool']['sha256'], 'frozen pool manifest')
    fcol = {c: fh.index(c) for c in FROZEN_REQUIRED}
    frozen = {r[fcol['class_key']]: {'conductor': r[fcol['conductor']], 'is_real': r[fcol['is_real']]} for r in fb}
    if len(frozen) != n_frozen:
        raise Fail('frozen manifest row count differs from expected_count')
    ph, pb = read_csv_checked(man['pool_table']['path'], man['pool_table']['sha256'], 'pool table')
    if set(ph) != set(POOL_COLUMNS) or len(ph) != len(POOL_COLUMNS):
        raise Fail('pool table columns differ from the specification')
    pcol = {c: ph.index(c) for c in POOL_COLUMNS}
    rows = []
    for r in pb:
        if len(r) != len(ph):
            raise Fail('pool table has a malformed row')
        key = r[pcol['class_key']]
        if key not in frozen:
            raise Fail(f'unexpected class identifier {key!r}')
        eligible = r[pcol['status']] == 'VERIFIED' and r[pcol['eligible_D']] == 'True' and r[pcol['eligible_F']] == 'True'
        if not eligible and not (r[pcol['P_D']] == UNAVAILABLE and r[pcol['P_F']] == UNAVAILABLE):
            raise Fail(f'excluded class {key!r} does not mark both predictions as {UNAVAILABLE}')
        observed = parse_dec(r[pcol['O_full']], f'O_full of {key!r}', positive=True)
        pd_ = parse_dec(r[pcol['P_D']], f'P_D of {key!r}', positive=True) if eligible else None
        pf_ = parse_dec(r[pcol['P_F']], f'P_F of {key!r}', positive=True) if eligible else None
        rows.append({'key': key, 'eligible': eligible, 'conductor': r[pcol['conductor']],
                     'is_real': r[pcol['is_real']], 'O': observed, 'PD': pd_, 'PF': pf_})
    if len(rows) != n_frozen:
        raise Fail('pool row count differs from expected_count')
    eligible_rows = sorted((r for r in rows if r['eligible']), key=lambda r: r['key'])
    n = len(eligible_rows)
    if n == 0:
        raise Fail('no eligible classes')
    expected = {}
    for r in eligible_rows:
        lo = r['O'].ln()
        lpd = r['PD'].ln()
        lpf = r['PF'].ln()
        expected[r['key']] = {'log_O': lo, 'log_P_D': lpd, 'log_P_F': lpf, 'L_D': lo - lpd, 'L_F': lo - lpf}
    keys = [r['key'] for r in eligible_rows]
    aD = sum((expected[k]['L_D'] for k in keys), Decimal(0)) / n
    aF = sum((expected[k]['L_F'] for k in keys), Decimal(0)) / n
    aC = (aD + aF) / 2
    return {'man': man, 'frozen': frozen, 'rows': rows, 'keys': keys, 'n': n, 'expected': expected,
            'alphas': {'alpha_D': aD, 'alpha_F': aF, 'alpha_common': aC}, 'eligible_rows': eligible_rows,
            'n_pool': len(rows), 'n_excluded': len(rows) - n}


def main(manifest_path, outdir):
    try:
        exp = derive(manifest_path)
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
    try:
        with open(constants_path, encoding='utf-8') as handle:
            const = json.load(handle, parse_float=Decimal, parse_constant=reject_constant)
    except Fail as error:
        print(f'CONSTANTS_AGREE: FAIL ({error})')
        print('RESIDUALS_AGREE: FAIL (constants file unreadable)')
        print('ELIGIBLE_SET_AGREE: FAIL (constants file unreadable)')
        return 2
    ok_all = True

    # 1. constants (Decimal; finiteness checked before comparison)
    bad, worst = [], Decimal(0)
    for name, value in exp['alphas'].items():
        stored = const.get(name)
        if not isinstance(stored, Decimal) or not stored.is_finite():
            bad.append(f'{name} (not a finite number)')
            continue
        diff = abs(stored - value)
        worst = max(worst, diff)
        if diff > TOL:
            bad.append(name)
    if bad:
        print(f"CONSTANTS_AGREE: FAIL ({', '.join(bad)} differ beyond 1e-12 or are not finite)")
        ok_all = False
    else:
        print(f'CONSTANTS_AGREE: PASS (alpha_D, alpha_F, alpha_common within 1e-12 in Decimal; max difference {float(worst):.3e})')

    # 2. residuals: all six columns, Decimal parsing, finiteness, exact row width and class identifiers
    residual_problems, worst_r, rows_checked = [], Decimal(0), 0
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
            if [r[0] for r in body] != exp['keys']:
                residual_problems.append('residual class identifiers differ from the eligible set')
            else:
                column_failures = set()
                for raw in body:
                    rows_checked += 1
                    key = raw[0]
                    e = exp['expected'][key]
                    for col_index, name in enumerate(RESIDUAL_COLUMNS[1:], start=1):
                        try:
                            stored = parse_dec(raw[col_index], f'{name} of {key!r}')
                        except Fail:
                            column_failures.add(name)
                            continue
                        diff = abs(stored - e[name])
                        worst_r = max(worst_r, diff)
                        if diff > TOL:
                            column_failures.add(name)
                if column_failures:
                    residual_problems.append(f"columns differ beyond 1e-12 or are not finite: {sorted(column_failures)}")
    if residual_problems:
        print(f"RESIDUALS_AGREE: FAIL ({'; '.join(residual_problems)})")
        ok_all = False
    else:
        print(f"RESIDUALS_AGREE: PASS ({rows_checked} eligible classes; all six columns in Decimal: class_key, log_O, "
              f"log_P_D, log_P_F, L_D, L_F; all values finite; max difference {float(worst_r):.3e})")

    # 3. eligible set, partition, schema and readiness, recomputed from the raw inputs
    problems = []
    n = exp['n']
    if const.get('eligible_class_keys') != exp['keys']:
        problems.append('recorded eligible set differs from the independent set')
    if const.get('n_eligible') != n:
        problems.append('n_eligible differs')
    if const.get('n_pool') != exp['n_pool'] or const.get('n_excluded') != exp['n_excluded']:
        problems.append('partition counts differ')
    if const.get('prediction_schema') != PREDICTION_SCHEMA:
        problems.append('prediction schema differs')
    man = exp['man']
    if (const.get('inputs', {}).get('frozen_pool_sha256') != man['frozen_pool']['sha256']
            or const.get('inputs', {}).get('pool_table_sha256') != man['pool_table']['sha256']):
        problems.append('input hashes differ from the manifest')
    eligible_rows = exp['eligible_rows']
    conditions = {
        'A_overall_eligibility': n >= required_minimum(man['frozen_pool']['expected_count']),
        'B1_conductor_coverage': {f['conductor'] for f in exp['frozen'].values()} <= {r['conductor'] for r in eligible_rows},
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
        print(f"ELIGIBLE_SET_AGREE: FAIL ({'; '.join(problems)})")
        ok_all = False
    else:
        print(f'ELIGIBLE_SET_AGREE: PASS ({n} eligible classes identical in the residual file and constants file; '
              f'excluded classes carry UNAVAILABLE; readiness recomputed and matching)')
    return 0 if ok_all else 2


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('usage: CALIBRATION_VERIFY_v1.7.py MANIFEST.json OUTDIR', file=sys.stderr)
        sys.exit(3)
    try:
        code = main(sys.argv[1], sys.argv[2])
    except Exception as error:   # fail closed: an unexpected error is never a pass
        print(f'CONSTANTS_AGREE: FAIL (verifier error: {type(error).__name__})')
        print('RESIDUALS_AGREE: FAIL (verifier error)')
        print('ELIGIBLE_SET_AGREE: FAIL (verifier error)')
        code = 2
    sys.exit(code)
