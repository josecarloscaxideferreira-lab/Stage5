#!/usr/bin/env python3
# CALIBRATION_CONSTANTS_SCRIPT_v1.4
# Deterministic calibration constants from eligible development classes, behind the readiness rule of addendum v1.4 (revision 2, section 4B).
# Usage:  python3 CALIBRATION_CONSTANTS_SCRIPT_v1.4.py MANIFEST.json OUTDIR
# Exit:   0 constants written (readiness PASS); READINESS_REPORT.json also written
#         2 refusal or unexpected error; no new output
#         3 usage error
#         4 readiness STOP: READINESS_REPORT.json and RUN_RECORD.json written; NO constants, NO residuals
# Supersedes v1.3 (retained unchanged). Changes: readiness gate is conductor coverage plus real and non-real coverage;
# the 29-stratum conductor-parity table is diagnostic only; parity is read as even/odd, as in the frozen manifest;
# is_real is required in both tables; the readiness report is written on pass as well as on stop.
import sys, os, json, csv, re, math, hashlib, platform, time, shutil

EXIT_OK = 0
EXIT_REFUSE = 2
EXIT_USAGE = 3
EXIT_READINESS_STOP = 4
POOL_COLUMNS = ['class_key', 'conjugate_key', 'canonical', 'conductor', 'parity', 'is_real', 'status',
                'eligible_D', 'eligible_F', 'exclusion_reason', 'O_full', 'P_D', 'P_F']
FROZEN_REQUIRED = ['class_key', 'conductor', 'parity', 'is_real']
PARITY_VALUES = ('even', 'odd')
STATUSES = ('VERIFIED', 'NOT VERIFIED')
BOOLS = ('True', 'False')
UNAVAILABLE = 'UNAVAILABLE'
PREDICTION_SCHEMA = ('D and F predictions are required for eligible classes only; '
                     'excluded classes carry the exact token UNAVAILABLE in both prediction fields')
NUMERIC = re.compile(r'[+-]?(?:[0-9]+\.[0-9]*|\.[0-9]+|[0-9]+)(?:[eE][+-]?[0-9]+)?')
CONDUCTOR = re.compile(r'[1-9][0-9]*')
READINESS_FRACTION = (4, 5)   # 80 percent as an exact rational
READINESS_RULE = ('A: eligible count >= ceil(4/5 x frozen pool size); '
                  'B1: every conductor of the frozen manifest has at least one eligible class; '
                  'B2: at least one eligible class with is_real True; '
                  'B3: at least one eligible class with is_real False. '
                  'The conductor-parity table is diagnostic and is not a gate.')


class Refuse(Exception):
    pass


class ReadinessStop(Exception):
    def __init__(self, report):
        super().__init__('readiness stop')
        self.report = report


def refuse(message):
    raise Refuse(message)


def minimum_eligible(n_frozen):
    numerator, denominator = READINESS_FRACTION
    return (numerator * n_frozen + denominator - 1) // denominator   # ceil(4n/5) in integers


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(65536), b''):
            digest.update(block)
    return digest.hexdigest()


def parse_positive_finite(token, where):
    if NUMERIC.fullmatch(token) is None:
        refuse(f"malformed numeric token at {where}: {token!r}")
    value = float(token)          # reached only after the full pattern matched; no dynamic evaluation of input
    if not math.isfinite(value):
        refuse(f"non-finite value at {where}: {token!r}")
    if value <= 0.0:
        refuse(f"non-positive value at {where}: {token!r}")
    return value


def read_table(path):
    try:
        with open(path, newline='', encoding='utf-8') as handle:
            table = list(csv.reader(handle))
    except (OSError, UnicodeDecodeError) as error:
        refuse(f"cannot read {path}: {error}")
    if not table:
        refuse(f"empty table: {path}")
    header, body = table[0], table[1:]
    if len(set(header)) != len(header):
        refuse(f"duplicate column names in {path}")
    for lineno, row in enumerate(body, start=2):
        if len(row) != len(header):
            refuse(f"ragged or blank row at line {lineno} of {path}")
    return header, body


def load_manifest(path):
    try:
        with open(path, encoding='utf-8') as handle:
            manifest = json.load(handle)
    except (OSError, ValueError) as error:
        refuse(f"cannot parse manifest: {error}")
    for section in ('frozen_pool', 'pool_table'):
        if not isinstance(manifest.get(section), dict):
            refuse(f"manifest lacks section {section}")
        for field in ('path', 'sha256'):
            if not isinstance(manifest[section].get(field), str):
                refuse(f"manifest {section} lacks {field}")
    count = manifest['frozen_pool'].get('expected_count')
    if not isinstance(count, int) or isinstance(count, bool) or count < 1:
        refuse("manifest lacks a positive integer expected_count")
    return manifest


def load_frozen(manifest):
    spec = manifest['frozen_pool']
    if sha256_file(spec['path']) != spec['sha256']:
        refuse("input hash mismatch: frozen pool manifest")
    header, body = read_table(spec['path'])
    absent = [c for c in FROZEN_REQUIRED if c not in header]
    if absent:
        refuse(f"frozen pool lacks required columns: {absent}")
    idx = {c: header.index(c) for c in FROZEN_REQUIRED}
    frozen = {}
    for raw in body:
        key = raw[idx['class_key']]
        if not key or any(ch.isspace() for ch in key):
            refuse(f"malformed class_key in frozen pool: {key!r}")
        if key in frozen:
            refuse(f"duplicate class_key in frozen pool: {key!r}")
        conductor, parity, is_real = raw[idx['conductor']], raw[idx['parity']], raw[idx['is_real']]
        if CONDUCTOR.fullmatch(conductor) is None:
            refuse(f"malformed conductor in frozen pool for {key!r}")
        if parity not in PARITY_VALUES:
            refuse(f"parity must be one of {PARITY_VALUES} in frozen pool for {key!r}")
        if is_real not in BOOLS:
            refuse(f"is_real must be True or False in frozen pool for {key!r}")
        frozen[key] = {'conductor': conductor, 'parity': parity, 'is_real': is_real}
    if len(frozen) != spec['expected_count']:
        refuse(f"frozen pool has {len(frozen)} rows, expected {spec['expected_count']}")
    return frozen


def load_pool_rows(manifest):
    spec = manifest['pool_table']
    if sha256_file(spec['path']) != spec['sha256']:
        refuse("input hash mismatch: pool table")
    header, body = read_table(spec['path'])
    if len(header) != len(POOL_COLUMNS) or set(header) != set(POOL_COLUMNS):
        refuse(f"pool table columns differ from the specification: {header}")
    col = {name: header.index(name) for name in POOL_COLUMNS}
    rows = []
    for lineno, raw in enumerate(body, start=2):
        key = raw[col['class_key']]
        where = f"line {lineno} ({key!r})"
        if not key or any(ch.isspace() for ch in key):
            refuse(f"malformed class_key at {where}")
        conj = raw[col['conjugate_key']]
        if not conj or any(ch.isspace() for ch in conj):
            refuse(f"malformed conjugate_key at {where}")
        if raw[col['canonical']] != 'True':
            refuse(f"canonical flag is not True at {where}")
        conductor, parity, is_real = raw[col['conductor']], raw[col['parity']], raw[col['is_real']]
        if CONDUCTOR.fullmatch(conductor) is None:
            refuse(f"malformed conductor at {where}")
        if parity not in PARITY_VALUES:
            refuse(f"parity must be one of {PARITY_VALUES} at {where}")
        if is_real not in BOOLS:
            refuse(f"is_real must be True or False at {where}")
        status = raw[col['status']]
        if status not in STATUSES:
            refuse(f"invalid status at {where}: {status!r}")
        flag_d, flag_f = raw[col['eligible_D']], raw[col['eligible_F']]
        if flag_d not in BOOLS or flag_f not in BOOLS:
            refuse(f"invalid eligibility flag at {where}")
        if flag_d != flag_f:
            refuse(f"eligible_D and eligible_F disagree at {where}")
        eligible = flag_d == 'True'
        if eligible != (status == 'VERIFIED'):
            refuse(f"eligibility inconsistent with status at {where}")
        reason = raw[col['exclusion_reason']]
        if eligible and reason != '':
            refuse(f"eligible row carries an exclusion reason at {where}")
        if not eligible and reason.strip() == '':
            refuse(f"excluded row lacks an exclusion reason at {where}")
        observed = parse_positive_finite(raw[col['O_full']], f"O_full {where}")   # required for every row
        if eligible:
            pred_d = parse_positive_finite(raw[col['P_D']], f"P_D {where}")
            pred_f = parse_positive_finite(raw[col['P_F']], f"P_F {where}")
        else:
            if raw[col['P_D']] != UNAVAILABLE or raw[col['P_F']] != UNAVAILABLE:
                refuse(f"excluded row must mark both predictions exactly as {UNAVAILABLE} at {where}")
            pred_d = pred_f = None
        rows.append({'key': key, 'conj': conj, 'eligible': eligible, 'status': status, 'reason': reason,
                     'conductor': conductor, 'parity': parity, 'is_real': is_real,
                     'O': observed, 'PD': pred_d, 'PF': pred_f})
    keys = [r['key'] for r in rows]
    if len(set(keys)) != len(keys):
        refuse("duplicate class_key in pool table")
    keyset = set(keys)
    for r in rows:
        if r['conj'] != r['key'] and r['conj'] in keyset:
            refuse(f"conjugate of {r['key']} is also in the pool: double counting")
    return rows


def _fin(cell):
    return {'pool': cell['pool'], 'eligible': cell['eligible'], 'excluded': cell['excluded'],
            'excluded_reasons': dict(sorted(cell['excluded_reasons'].items()))}


def _new_cell():
    return {'pool': 0, 'eligible': 0, 'excluded': 0, 'excluded_reasons': {}}


def _bump(cell, row):
    cell['pool'] += 1
    if row['eligible']:
        cell['eligible'] += 1
    else:
        cell['excluded'] += 1
        cell['excluded_reasons'][row['reason']] = cell['excluded_reasons'].get(row['reason'], 0) + 1


def readiness_report(manifest, rows, frozen):
    n_frozen = manifest['frozen_pool']['expected_count']
    need = minimum_eligible(n_frozen)
    conductors = sorted({f['conductor'] for f in frozen.values()}, key=int)
    cond = {c: _new_cell() for c in conductors}
    cat = {'real': _new_cell(), 'non_real': _new_cell()}
    pairs = sorted({(f['conductor'], f['parity']) for f in frozen.values()}, key=lambda s: (int(s[0]), s[1]))
    strata = {s: _new_cell() for s in pairs}
    for r in rows:
        _bump(cond[r['conductor']], r)
        _bump(cat['real' if r['is_real'] == 'True' else 'non_real'], r)
        _bump(strata[(r['conductor'], r['parity'])], r)
    n_eligible = sum(1 for r in rows if r['eligible'])
    failing_conductors = [c for c in conductors if cond[c]['eligible'] == 0]
    conditions = {
        'A_overall_eligibility': n_eligible >= need,
        'B1_conductor_coverage': not failing_conductors,
        'B2_real_character_coverage': cat['real']['eligible'] >= 1,
        'B3_non_real_coverage': cat['non_real']['eligible'] >= 1,
    }
    failing_categories = [name for name, key in (('real', 'B2_real_character_coverage'),
                                                 ('non_real', 'B3_non_real_coverage'))
                          if not conditions[key]]
    return {
        'rule': READINESS_RULE,
        'frozen_pool_size': n_frozen, 'minimum_eligible': need,
        'n_pool': len(rows), 'n_eligible': n_eligible, 'n_excluded': len(rows) - n_eligible,
        'conditions': conditions,
        'readiness_pass': all(conditions.values()),
        'failing_conductors': failing_conductors,
        'failing_categories': failing_categories,
        'conductor_table': [dict(conductor=c, **_fin(cond[c])) for c in conductors],
        'category_table': {'real': _fin(cat['real']), 'non_real': _fin(cat['non_real'])},
        'diagnostic_conductor_parity_table_not_a_gate': [dict(conductor=s[0], parity=s[1], **_fin(strata[s])) for s in pairs],
        'inputs': {'frozen_pool_sha256': manifest['frozen_pool']['sha256'],
                   'pool_table_sha256': manifest['pool_table']['sha256']},
        'interpretation': ('Calibration proceeds only if every condition holds. A failed condition does not redefine '
                           'eligibility or change verification criteria, and is not evidence that the hypothesis is false.'),
    }


def compute(manifest_path):
    manifest = load_manifest(manifest_path)
    frozen = load_frozen(manifest)
    rows = load_pool_rows(manifest)
    expected = manifest['frozen_pool']['expected_count']
    if len(rows) != expected:
        refuse(f"pool has {len(rows)} rows, expected {expected}")
    pool_keys = {r['key'] for r in rows}
    unexpected = sorted(pool_keys - set(frozen))
    missing = sorted(set(frozen) - pool_keys)
    if unexpected:
        refuse(f"unexpected class identifiers: {unexpected[:5]}")
    if missing:
        refuse(f"missing class identifiers: {missing[:5]}")
    for r in rows:
        f = frozen[r['key']]
        if (r['conductor'], r['parity'], r['is_real']) != (f['conductor'], f['parity'], f['is_real']):
            refuse(f"conductor, parity or is_real of {r['key']} differs from the frozen manifest")
    d1 = set(frozen)
    d2 = {r['key'] for r in rows if r['eligible']}
    d3 = {r['key'] for r in rows if not r['eligible']}
    if d2 & d3:
        refuse("eligible and excluded sets overlap")
    if d2 | d3 != d1:
        refuse("eligible and excluded sets do not partition the frozen pool")
    if len(d2) + len(d3) != len(d1):
        refuse("partition size mismatch")
    report = readiness_report(manifest, rows, frozen)
    if not report['readiness_pass']:
        raise ReadinessStop(report)
    eligible_rows = sorted((r for r in rows if r['eligible']), key=lambda r: r['key'])
    n = len(eligible_rows)
    L_D = [math.log(r['O']) - math.log(r['PD']) for r in eligible_rows]
    L_F = [math.log(r['O']) - math.log(r['PF']) for r in eligible_rows]
    alpha_D = math.fsum(L_D) / n
    alpha_F = math.fsum(L_F) / n
    alpha_common = (alpha_D + alpha_F) / 2.0
    stationarity = math.fsum(x - alpha_common for x in L_D) + math.fsum(x - alpha_common for x in L_F)
    if abs(stationarity) > 1e-9 * max(1.0, n):
        refuse("common-shift stationarity check failed")
    return manifest, eligible_rows, L_D, L_F, alpha_D, alpha_F, alpha_common, len(d1), len(d3), report


def write_run_record(partial, names):
    record = {'run_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
              'python': platform.python_version(), 'implementation': platform.python_implementation(),
              'platform': platform.platform(),
              'output_sha256': {name: sha256_file(os.path.join(partial, name)) for name in names}}
    with open(os.path.join(partial, 'RUN_RECORD.json'), 'w', encoding='utf-8') as handle:
        json.dump(record, handle, indent=1, sort_keys=True)
        handle.write('\n')


def write_report(partial, report, outcome):
    with open(os.path.join(partial, 'READINESS_REPORT.json'), 'w', encoding='utf-8') as handle:
        json.dump(dict(report, outcome=outcome, script='CALIBRATION_CONSTANTS_SCRIPT_v1.4'), handle, indent=1, sort_keys=True)
        handle.write('\n')


def write_stop(outdir, report):
    partial = outdir + '.partial'
    os.makedirs(partial)
    try:
        write_report(partial, report, 'READINESS STOP')
        write_run_record(partial, ['READINESS_REPORT.json'])
        os.rename(partial, outdir)
    except BaseException:
        shutil.rmtree(partial, ignore_errors=True)
        raise


def write_constants(outdir, manifest, eligible_rows, L_D, L_F, alpha_D, alpha_F, alpha_common, n_pool, n_excluded, report):
    partial = outdir + '.partial'
    os.makedirs(partial)
    try:
        with open(os.path.join(partial, 'CALIBRATION_RESIDUALS.csv'), 'w', newline='', encoding='utf-8') as handle:
            writer = csv.writer(handle, lineterminator='\n')
            writer.writerow(['class_key', 'log_O', 'log_P_D', 'log_P_F', 'L_D', 'L_F'])
            for row, ld, lf in zip(eligible_rows, L_D, L_F):
                writer.writerow([row['key'], repr(math.log(row['O'])), repr(math.log(row['PD'])),
                                 repr(math.log(row['PF'])), repr(ld), repr(lf)])
        constants = {
            'script': 'CALIBRATION_CONSTANTS_SCRIPT_v1.4',
            'script_sha256': sha256_file(os.path.abspath(__file__)),
            'prediction_schema': PREDICTION_SCHEMA,
            'method': ('alpha_D = mean(log O - log P_D) over eligible classes; alpha_F likewise; '
                       'alpha_common = (alpha_D + alpha_F)/2; equal class weight; sums by math.fsum'),
            'alpha_D': alpha_D, 'alpha_F': alpha_F, 'alpha_common': alpha_common,
            'n_pool': n_pool, 'n_eligible': len(eligible_rows), 'n_excluded': n_excluded,
            'eligible_class_keys': [r['key'] for r in eligible_rows],
            'readiness': {'outcome': 'PASS', 'conditions': report['conditions'],
                          'minimum_eligible': report['minimum_eligible'], 'n_eligible': report['n_eligible']},
            'inputs': {'frozen_pool_sha256': manifest['frozen_pool']['sha256'],
                       'pool_table_sha256': manifest['pool_table']['sha256']},
        }
        with open(os.path.join(partial, 'CALIBRATION_CONSTANTS.json'), 'w', encoding='utf-8') as handle:
            json.dump(constants, handle, indent=1, sort_keys=True)
            handle.write('\n')
        write_report(partial, report, 'READINESS PASS')
        write_run_record(partial, ['CALIBRATION_CONSTANTS.json', 'CALIBRATION_RESIDUALS.csv', 'READINESS_REPORT.json'])
        os.rename(partial, outdir)
    except BaseException:
        shutil.rmtree(partial, ignore_errors=True)
        raise


def main(argv):
    if len(argv) != 3:
        print("usage: CALIBRATION_CONSTANTS_SCRIPT_v1.4.py MANIFEST.json OUTDIR", file=sys.stderr)
        return EXIT_USAGE
    manifest_path, outdir = argv[1], argv[2]
    try:
        if os.path.exists(outdir) or os.path.exists(outdir + '.partial'):
            refuse(f"output directory already exists: {outdir}")
        try:
            (manifest, rows, L_D, L_F, aD, aF, aC, n_pool, n_excl, report) = compute(manifest_path)
        except ReadinessStop as stop:
            write_stop(outdir, stop.report)
            r = stop.report
            failing = [k for k, ok in r['conditions'].items() if not ok]
            print(f"READINESS STOP: eligible {r['n_eligible']} of {r['frozen_pool_size']} (minimum {r['minimum_eligible']}); "
                  f"failing conditions {failing}; failing conductors {r['failing_conductors']}; "
                  f"see READINESS_REPORT.json. No constants computed.", file=sys.stderr)
            return EXIT_READINESS_STOP
        write_constants(outdir, manifest, rows, L_D, L_F, aD, aF, aC, n_pool, n_excl, report)
    except Refuse as error:
        print(f"REFUSED: {error}", file=sys.stderr)
        return EXIT_REFUSE
    except Exception as error:   # fail closed on anything unexpected
        print(f"REFUSED (unexpected error): {type(error).__name__}: {error}", file=sys.stderr)
        return EXIT_REFUSE
    print(f"OK n_eligible={len(rows)} alpha_D={aD!r} alpha_F={aF!r} alpha_common={aC!r}")
    return EXIT_OK


if __name__ == '__main__':
    sys.exit(main(sys.argv))
