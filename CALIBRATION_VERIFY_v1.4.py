#!/usr/bin/env python3
# CALIBRATION_VERIFY_v1.4: independent check of CALIBRATION_CONSTANTS_SCRIPT_v1.4 outputs.
# Loader dependence (disclosed): parsing and validation reuse the script's loaders, which the harness tests.
# Arithmetic and readiness logic are recomputed here independently: 60-digit Decimal.ln (not math.log), Decimal means,
# and the four readiness conditions evaluated from first principles.
# Tolerance: each Decimal result is converted to the nearest double and compared with the stored float by absolute
# difference <= 1e-12. Stored values are shortest round-trip floats. No other rounding is applied.
# Output: three explicit results, one per line: CONSTANTS_AGREE, RESIDUALS_AGREE, ELIGIBLE_SET_AGREE.
# Exit: 0 if all three pass; 2 otherwise; 3 usage.
import sys, os, json, csv, importlib.util
from decimal import Decimal, getcontext

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('calib_v14', os.path.join(HERE, 'CALIBRATION_CONSTANTS_SCRIPT_v1.4.py'))
calib = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(calib)
getcontext().prec = 60
TOL = 1e-12


def main(manifest_path, outdir):
    manifest = calib.load_manifest(manifest_path)
    frozen = calib.load_frozen(manifest)
    rows = calib.load_pool_rows(manifest)
    constants_path = os.path.join(outdir, 'CALIBRATION_CONSTANTS.json')
    if not os.path.exists(constants_path):
        print("CONSTANTS_AGREE: FAIL (no constants file; a readiness stop produces none)")
        print("RESIDUALS_AGREE: FAIL (no residual file)")
        print("ELIGIBLE_SET_AGREE: FAIL (no eligible set recorded)")
        return 2
    with open(constants_path, encoding='utf-8') as handle:
        const = json.load(handle)
    eligible = sorted((r for r in rows if r['eligible']), key=lambda r: r['key'])
    eligible_keys = [r['key'] for r in eligible]
    n = len(eligible)
    LD = [Decimal(r['O']).ln() - Decimal(r['PD']).ln() for r in eligible]
    LF = [Decimal(r['O']).ln() - Decimal(r['PF']).ln() for r in eligible]
    aD = sum(LD, Decimal(0)) / n if n else Decimal(0)
    aF = sum(LF, Decimal(0)) / n if n else Decimal(0)
    aC = (aD + aF) / 2

    # 1. constants
    bad_const, worst = [], 0.0
    for name, value in (('alpha_D', aD), ('alpha_F', aF), ('alpha_common', aC)):
        diff = abs(const[name] - float(value))
        worst = max(worst, diff)
        if diff > TOL:
            bad_const.append(name)
    constants_ok = not bad_const
    line1 = (f"CONSTANTS_AGREE: PASS (alpha_D, alpha_F, alpha_common within {TOL:g}; max difference {worst:.3e})"
             if constants_ok else f"CONSTANTS_AGREE: FAIL ({', '.join(bad_const)} differ beyond {TOL:g})")

    # 2. per-class residuals
    residual_ok = False
    try:
        with open(os.path.join(outdir, 'CALIBRATION_RESIDUALS.csv'), newline='', encoding='utf-8') as handle:
            residuals = list(csv.DictReader(handle))
    except OSError as error:
        residuals = None
        line2 = f"RESIDUALS_AGREE: FAIL (cannot read residual file: {error})"
    if residuals is not None:
        if [r['class_key'] for r in residuals] != eligible_keys:
            line2 = "RESIDUALS_AGREE: FAIL (residual rows differ from the eligible class set)"
        else:
            bad_rows, worst_r = [], 0.0
            for rr, ld, lf in zip(residuals, LD, LF):
                dd = max(abs(float(rr['L_D']) - float(ld)), abs(float(rr['L_F']) - float(lf)))
                worst_r = max(worst_r, dd)
                if dd > TOL:
                    bad_rows.append(rr['class_key'])
            if bad_rows:
                line2 = f"RESIDUALS_AGREE: FAIL ({len(bad_rows)} classes differ beyond {TOL:g}, e.g. {bad_rows[:3]})"
            else:
                residual_ok = True
                line2 = (f"RESIDUALS_AGREE: PASS ({len(residuals)} eligible classes, both L_D and L_F, "
                         f"max difference {worst_r:.3e})")

    # 3. eligible set, partition, and readiness (four conditions recomputed from first principles)
    problems = []
    if const.get('eligible_class_keys') != eligible_keys:
        problems.append('recorded eligible set differs from the independent set')
    if const.get('n_eligible') != n:
        problems.append('n_eligible differs')
    if const.get('n_pool') != len(rows) or const.get('n_excluded') != len(rows) - n:
        problems.append('partition counts differ')
    eligible_conductors = {r['conductor'] for r in eligible}
    frozen_conductors = {f['conductor'] for f in frozen.values()}
    conditions = {
        'A_overall_eligibility': n >= calib.minimum_eligible(manifest['frozen_pool']['expected_count']),
        'B1_conductor_coverage': frozen_conductors <= eligible_conductors,
        'B2_real_character_coverage': any(r['is_real'] == 'True' for r in eligible),
        'B3_non_real_coverage': any(r['is_real'] == 'False' for r in eligible),
    }
    if not all(conditions.values()):
        problems.append(f"readiness not met by recomputation: {[k for k, v in conditions.items() if not v]}")
    try:
        with open(os.path.join(outdir, 'READINESS_REPORT.json'), encoding='utf-8') as handle:
            report = json.load(handle)
        if report.get('conditions') != conditions or report.get('readiness_pass') is not True:
            problems.append('READINESS_REPORT.json differs from the recomputed conditions')
    except (OSError, ValueError):
        problems.append('READINESS_REPORT.json missing or unreadable')
    if const.get('readiness', {}).get('outcome') != 'PASS':
        problems.append('constants file does not record readiness PASS')
    if const.get('prediction_schema') != calib.PREDICTION_SCHEMA:
        problems.append('prediction schema differs')
    if (const.get('inputs', {}).get('frozen_pool_sha256') != manifest['frozen_pool']['sha256']
            or const.get('inputs', {}).get('pool_table_sha256') != manifest['pool_table']['sha256']):
        problems.append('input hashes differ from the manifest')
    line3 = (f"ELIGIBLE_SET_AGREE: PASS ({n} eligible classes identical in the residual file and constants file; "
             f"readiness conditions recomputed and matching)" if not problems
             else f"ELIGIBLE_SET_AGREE: FAIL ({'; '.join(problems)})")

    print(line1)
    print(line2)
    print(line3)
    return 0 if (constants_ok and residual_ok and not problems) else 2


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('usage: CALIBRATION_VERIFY_v1.4.py MANIFEST.json OUTDIR', file=sys.stderr)
        sys.exit(3)
    sys.exit(main(sys.argv[1], sys.argv[2]))
