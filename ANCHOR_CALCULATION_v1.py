#!/usr/bin/env python3
# ANCHOR_CALCULATION_v1.py: reproduces the development conductor-only baseline anchor (D3 support).
# Inputs are checked by SHA-256 before use. No multiplier is selected here; the director chooses it.
import csv, hashlib, json, math, sys
CLASS_LIST = 'DEVELOPMENT_CALIBRATION_CLASS_LIST.csv'
CLASS_LIST_SHA256 = 'f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1'
MODEL = 'ANCHOR_INPUT_C_model_frozen.json'
def sha(path):
    with open(path, 'rb') as handle:
        return hashlib.sha256(handle.read()).hexdigest()
def main():
    if sha(CLASS_LIST) != CLASS_LIST_SHA256:
        print('FAIL: class list hash differs from the pinned value', file=sys.stderr); return 2
    with open(CLASS_LIST, newline='', encoding='utf-8') as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 247:
        print(f'FAIL: expected 247 classes, found {len(rows)}', file=sys.stderr); return 2
    model = json.load(open(MODEL, encoding='utf-8'))
    a, b = float(model['a']), float(model['b'])
    x = [math.log(float(r['conductor'])) for r in rows]
    y = [math.log(float(r['O_full_development'])) for r in rows]
    n = len(y)
    resid = [yi - (a + b * xi) for xi, yi in zip(x, y)]
    mse = sum(e * e for e in resid) / n
    ybar = sum(y) / n
    sst = sum((yi - ybar) ** 2 for yi in y)
    r2 = 1 - sum(e * e for e in resid) / sst
    mean_e = sum(resid) / n
    sd = math.sqrt(sum((e - mean_e) ** 2 for e in resid) / (n - 1))
    out = {'class_list_sha256': sha(CLASS_LIST), 'model_file_sha256': sha(MODEL), 'n_classes': n,
           'a': repr(a), 'b': repr(b), 'baseline_mse_log_scale': f'{mse:.10f}',
           'r2_sum_of_squares': f'{r2:.6f}', 'residual_sd_n_minus_1': f'{sd:.4f}',
           'multiplier_selected': None, 'note': 'Baseline statistic only. No threshold is selected by this script.'}
    with open('ANCHOR_CALCULATION_OUTPUT_v1.json', 'w', encoding='utf-8') as handle:
        handle.write(json.dumps(out, indent=1, sort_keys=True) + '\n')
    print(json.dumps(out, indent=1, sort_keys=True))
    return 0
if __name__ == '__main__':
    sys.exit(main())
