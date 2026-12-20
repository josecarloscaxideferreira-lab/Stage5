#!/usr/bin/env python3
"""
Read-only audit tools for the Stage 5 reproduction package.

  python3 package_audit.py checksums PACKAGE_ROOT [--manifest SHA256SUMS.txt]
      Verify every manifest entry. Reports OK / MISMATCH / MISSING per file,
      and lists files present in the package but absent from the manifest.

  python3 package_audit.py compare FROZEN.json REPRODUCED.json [--rtol 1e-10]
      Walk both JSON documents. Reports schema differences (paths present on
      one side only) separately from value differences. Numeric values are
      compared by max relative difference; non-numeric values must be equal.
      The tolerance is declared on the command line and recorded in the
      output; it is never adjusted after the fact.

Exit code 0 only if everything matches; 1 otherwise.
"""
import argparse, hashlib, json, math, os, sys


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def cmd_checksums(a):
    root = a.root
    mpath = os.path.join(root, a.manifest)
    entries = {}
    with open(mpath) as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            digest, _, name = line.partition("  ")
            if not name:                      # tolerate single-space / '*' forms
                digest, _, name = line.partition(" ")
            name = name.lstrip("*").strip()
            entries[name] = digest.strip().lower()
    bad = 0
    for name, digest in sorted(entries.items()):
        p = os.path.join(root, name)
        if not os.path.isfile(p):
            print(f"MISSING   {name}"); bad += 1; continue
        got = sha256(p)
        if got == digest:
            print(f"OK        {name}")
        else:
            print(f"MISMATCH  {name}\n   manifest {digest}\n   actual   {got}"); bad += 1
    on_disk = set()
    for d, _, fs in os.walk(root):
        for fn in fs:
            rel = os.path.relpath(os.path.join(d, fn), root)
            if rel.startswith(".git" + os.sep) or rel == a.manifest:
                continue
            on_disk.add(rel)
    extra = sorted(on_disk - set(entries))
    print(f"\n{len(entries)} manifest entries, {bad} problem(s); "
          f"{len(extra)} file(s) on disk not in manifest")
    for e in extra:
        print(f"  NOT_IN_MANIFEST {e}")
    return 1 if bad else 0


def flatten(o, p=""):
    out = {}
    if isinstance(o, dict):
        for k, v in o.items():
            out.update(flatten(v, f"{p}/{k}"))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            out.update(flatten(v, f"{p}[{i}]"))
    else:
        out[p] = o
    return out


def cmd_compare(a):
    fa = flatten(json.load(open(a.frozen)))
    fb = flatten(json.load(open(a.reproduced)))
    only_a = sorted(set(fa) - set(fb))
    only_b = sorted(set(fb) - set(fa))
    worst, nonnum, over = 0.0, [], []
    for k in sorted(set(fa) & set(fb)):
        x, y = fa[k], fb[k]
        num = all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in (x, y))
        if num:
            if x == y or (isinstance(x, float) and isinstance(y, float)
                          and math.isnan(x) and math.isnan(y)):
                continue
            d = abs(x - y) / (max(abs(x), abs(y)) or 1.0)
            worst = max(worst, d)
            if d > a.rtol:
                over.append((k, x, y, d))
        elif x != y:
            nonnum.append((k, x, y))
    print(f"rtol declared: {a.rtol}")
    print(f"paths only in frozen: {len(only_a)}; only in reproduced: {len(only_b)}")
    for k in only_a[:50]: print("  ONLY_FROZEN    ", k)
    for k in only_b[:50]: print("  ONLY_REPRODUCED", k)
    print(f"non-numeric differences: {len(nonnum)}")
    for k, x, y in nonnum[:50]: print(f"  {k}: {x!r} vs {y!r}")
    print(f"numeric values beyond rtol: {len(over)}; max relative difference: {worst:.3e}")
    for k, x, y, d in sorted(over, key=lambda t: -t[3])[:50]:
        print(f"  {k}: {x!r} vs {y!r} (rel {d:.3e})")
    ok = not (only_a or only_b or nonnum or over)
    print("RESULT:", "MATCH within tolerance" if ok else "DIFFERENCES FOUND (report as is)")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("checksums"); c.add_argument("root")
    c.add_argument("--manifest", default="SHA256SUMS.txt"); c.set_defaults(fn=cmd_checksums)
    m = sub.add_parser("compare"); m.add_argument("frozen"); m.add_argument("reproduced")
    m.add_argument("--rtol", type=float, default=1e-10); m.set_defaults(fn=cmd_compare)
    a = ap.parse_args()
    sys.exit(a.fn(a))


if __name__ == "__main__":
    main()
