#!/usr/bin/env python3
# ANCHOR_SENSITIVITY_v1.py: divisor sensitivity for the conductor-only baseline anchor (D3 support).
# Reads the same pinned inputs as ANCHOR_CALCULATION_v1.py. Selects no divisor and no multiplier.
import csv, hashlib, json, math, sys
CLASS_LIST, CLASS_LIST_SHA256 = 'DEVELOPMENT_CALIBRATION_CLASS_LIST.csv', 'f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1'
MODEL, MODEL_SHA256 = 'ANCHOR_INPUT_C_model_frozen.json', 'ece7dd201dc439fc4bcab3a307fa4ae964ef3973be11be77103f6d608fdeb68b'
def sha(path):
    with open(path, 'rb') as handle:
        return hashlib.sha256(handle.read()).hexdigest()
def main():
    if sha(CLASS_LIST) != CLASS_LIST_SHA256 or sha(MODEL) != MODEL_SHA256:
        print('FAIL: an input hash differs from its pinned value', file=sys.stderr); return 2
    rows = list(csv.DictReader(open(CLASS_LIST, newline='', encoding='utf-8')))
    if len(rows) != 247:
        print('FAIL: expected 247 classes', file=sys.stderr); return 2
    model = json.load(open(MODEL, encoding='utf-8')); a, b = float(model['a']), float(model['b'])
    x = [math.log(float(r['conductor'])) for r in rows]; y = [math.log(float(r['O_full_development'])) for r in rows]
    n = len(y); resid = [yi - (a + b * xi) for xi, yi in zip(x, y)]
    ss = sum(r * r for r in resid); mean_resid = sum(resid) / n
    out = {'n': n, 'sum_squared_residuals': f'{ss:.10f}', 'mean_residual': f'{mean_resid:.3e}',
           'divisor_n_population_mean': {'mse': f'{ss/n:.10f}', 'anchor_at_0.05': f'{0.05*ss/n:.10f}'},
           'divisor_n_minus_1_sample_variance_of_residuals': {'mse': f'{ss/(n-1):.10f}', 'anchor_at_0.05': f'{0.05*ss/(n-1):.10f}'},
           'divisor_n_minus_2_unbiased_error_variance_estimate': {'mse': f'{ss/(n-2):.10f}', 'anchor_at_0.05': f'{0.05*ss/(n-2):.10f}'},
           'relative_change_from_n': {'n_minus_1': f'{(n/(n-1)-1)*100:.4f} percent', 'n_minus_2': f'{(n/(n-2)-1)*100:.4f} percent'},
           'in_sample_note': 'The frozen C model was fitted on these 247 classes, so the residuals are in-sample.',
           'multiplier_selected': None, 'divisor_selected': None}
    with open('ANCHOR_SENSITIVITY_OUTPUT_v1.json', 'w', encoding='utf-8') as handle:
        handle.write(json.dumps(out, indent=1, sort_keys=True) + '\n')
    print(json.dumps(out, indent=1, sort_keys=True)); return 0
if __name__ == '__main__':
    sys.exit(main())
