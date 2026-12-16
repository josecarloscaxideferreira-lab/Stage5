#!/usr/bin/env python3
# THEORY_CHECKS_v1.py: reproduces the numerical checks cited in THEORY_NOTE_CROSS_ZERO_v1.md.
# Uses only the modulus-1155 pilot output (indicative) and synthetic data. No Stage 6 held-out data,
# no development predictions, no conductor-35 data.
import hashlib, json, math, sys
import numpy as np
PILOT = '/home/claude/Stage5/outputs/pilot_cross_terms_1155_development.json'
def sha(path):
    with open(path, 'rb') as handle:
        return hashlib.sha256(handle.read()).hexdigest()
out = {'pilot_sha256': sha(PILOT)}
# 1. exact identity Delta = e_D^2 - e_F^2 = 2 u m, with u = log P_F - log P_D and m = log O - (log P_D + log P_F)/2
rng = np.random.default_rng(20261213)
logO = rng.normal(size=10000); logPD = rng.normal(size=10000); logPF = logPD + 0.05 * rng.normal(size=10000)
eD = logO - logPD; eF = logO - logPF; u = logPF - logPD; m = logO - (logPD + logPF) / 2
out['identity_Delta_equals_2um_max_abs_error'] = float(np.max(np.abs((eD**2 - eF**2) - 2 * u * m)))
# 2. general response: log O = log P_D + beta*u + eps  =>  Delta = (2 beta - 1) u^2 + 2 u eps
beta = 0.7; eps = 0.03 * rng.normal(size=10000); logO2 = logPD + beta * u + eps
eD2 = logO2 - logPD; eF2 = logO2 - logPF; D2 = eD2**2 - eF2**2
out['beta_identity_max_abs_error'] = float(np.max(np.abs(D2 - ((2*beta - 1) * u**2 + 2 * u * eps))))
# 3. pilot (modulus 1155, n = 20; indicative only)
d = json.load(open(PILOT))
eDp = np.array([r['diag_error'] for r in d]); eFp = np.array([r['full_error'] for r in d]); sh = np.array([r['cross_share'] for r in d])
DeltaP = eDp**2 - eFp**2; delta = 0.0066950868
out['pilot'] = {'n': len(d), 'mean_e_D2': float((eDp**2).mean()), 'mean_e_F2': float((eFp**2).mean()),
    'mean_Delta': float(DeltaP.mean()), 'sd_Delta': float(DeltaP.std(ddof=1)), 'd_standardised': float(DeltaP.mean() / DeltaP.std(ddof=1)),
    'mean_Delta_over_delta_abs': float(DeltaP.mean() / delta), 'mean_share2': float((sh**2).mean()),
    'rms_share': float(math.sqrt((sh**2).mean())), 'median_share': float(np.median(sh)),
    'relative_error_reduction_r': float(1 - (eFp**2).mean() / (eDp**2).mean()),
    'corr_diag_error_share': float(np.corrcoef(eDp, sh)[0, 1]), 'slope_diag_error_on_share': float(np.polyfit(sh, eDp, 1)[0]),
    'rms_residual_diag_minus_share': float(math.sqrt(((eDp - sh)**2).mean())), 'rms_full_error': float(math.sqrt((eFp**2).mean()))}
# 4. window kernel: mean of exp(i w L) over the protocol's 600 log-spaced x in [1e5, 1e7]
L = np.linspace(math.log(1e5), math.log(1e7), 600); W = L[-1] - L[0]
out['window_W'] = W; out['first_kernel_zero'] = 2 * math.pi / W
out['kernel'] = {str(w): {'grid_mean': float(abs(np.mean(np.exp(1j * w * L)))), 'sinc': float(abs(np.sinc(w * W / (2 * math.pi))))} for w in [0.5, 1.0, 2.0, 3.0, 5.0, 10.0]}
# 5. threshold scale implied by the identity under F-correct (beta = 1): E[Delta] = E[u^2]
out['rms_u_needed_for_delta_abs'] = math.sqrt(delta)
json.dump(out, open('THEORY_CHECKS_v1_OUTPUT.json', 'w', encoding='utf-8'), indent=1, sort_keys=True)
print(json.dumps(out, indent=1, sort_keys=True))
