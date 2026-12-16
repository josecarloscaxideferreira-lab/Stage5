"""Compare PARI/GP zero lists (zeros_raw.gp from generate_zeros.gp) with zeros_to_150.json.
Usage: python3 compare_pari.py zeros_raw.gp zeros_to_150.json [T]
Compares sorted positive ordinates <= T for each of the seven sequences:
counts must match, and the largest |difference| is reported."""
import re, sys, json, ast

def parse_gp(path):
    s = open(path).read().replace('\n', ' ')
    names = ast.literal_eval(re.search(r'names\s*=\s*(\[.*?\])\s*;', s).group(1))
    body = s[s.index('allzeros') + len('allzeros'):]
    body = body[body.index('=') + 1:body.rindex(';')].strip()
    lists = ast.literal_eval(body.replace(' ', ''))
    return dict(zip(names, lists))

def compare(gp, ours, T):
    worst = {}
    for name, zs in gp.items():
        a = sorted(z for z in zs if z <= T)
        b = sorted(z for z in ours[name] if z <= T)
        if len(a) != len(b):
            worst[name] = ('COUNT MISMATCH', len(a), len(b)); continue
        d = max((abs(x - y) for x, y in zip(a, b)), default=0.0)
        worst[name] = ('ok', len(a), d)
    return worst

if __name__ == '__main__':
    gp = parse_gp(sys.argv[1])
    ours = json.load(open(sys.argv[2]))
    T = float(sys.argv[3]) if len(sys.argv) > 3 else 100.0
    for name, r in compare(gp, ours, T).items():
        if r[0] != 'ok': print(f"{name:22s} {r[0]}: pari={r[1]} ours={r[2]}")
        else: print(f"{name:22s} count={r[1]:4d}  max|diff|={r[2]:.2e}")
