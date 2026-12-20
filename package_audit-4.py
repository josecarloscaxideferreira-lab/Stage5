#!/usr/bin/env python3
"""
Read-only audit tools for the Stage 5 reproduction package.

  python3 package_audit.py checksums PACKAGE_ROOT [--manifest SHA256SUMS.txt]
      Verify every manifest entry. Reports OK / MISMATCH / MISSING per file, rejects malformed or duplicate manifest lines,
      and lists files present in the package but absent from the manifest.

  python3 package_audit.py compare FROZEN.json REPRODUCED.json [--rtol 1e-10]
      Walk both JSON documents. Reports schema differences (paths present on
      one side only) separately from value differences. Numeric values are
      compared by max relative difference; non-numeric values must be equal.
      The tolerance is declared on the command line and recorded in the
      output; it is never adjusted after the fact.
      Non-finite policy: NaN vs NaN and +inf vs +inf (or -inf vs -inf) count
      as identical; +inf vs -inf, and any NaN/inf vs a finite value, always
      fail regardless of tolerance. Empty dict/list are compared as values.

Read-only: this tool never writes, renames or deletes anything.
Exit code 0 only if everything matches; 1 otherwise (2 for bad arguments).
"""
import argparse, hashlib, json, math, os, sys


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def safe_path(root, name):
    """Return absolute path inside root, or None if name escapes it."""
    if not name or os.path.isabs(name) or name.startswith(("/", "\\")):
        return None
    if ".." in name.replace("\\", "/").split("/"):
        return None
    real_root = os.path.realpath(root)
    real = os.path.realpath(os.path.join(root, name))
    if real != real_root and not real.startswith(real_root + os.sep):
        return None            # also catches symlinks pointing outside
    return os.path.join(root, name)


def cmd_checksums(a):
    root = a.root
    mpath = safe_path(root, a.manifest)
    if mpath is None:
        print(f"UNSAFE_MANIFEST_PATH_REJECTED {a.manifest!r}"); return 2
    if not os.path.isfile(mpath):
        print(f"MANIFEST_NOT_FOUND {a.manifest!r}"); return 2
    entries, malformed = {}, []
    with open(mpath) as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            digest, _, name = line.partition("  ")
            if not name:                      # tolerate single-space / '*' forms
                digest, _, name = line.partition(" ")
            name = name.lstrip("*").strip()
            digest = digest.strip().lower()
            if len(digest) != 64 or any(ch not in "0123456789abcdef" for ch in digest):
                print(f"MALFORMED_MANIFEST_LINE {line!r}"); malformed.append(line); continue
            if safe_path(root, name) is None:
                print(f"UNSAFE_PATH_REJECTED {name!r}"); malformed.append(line); continue
            if name in entries:
                print(f"DUPLICATE_MANIFEST_ENTRY {name}"); malformed.append(line); continue
            entries[name] = digest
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
    for d, dirs, fs in os.walk(root, followlinks=False):
        for dn in list(dirs):                     # symlinked dirs are not descended into;
            full = os.path.join(d, dn)            # list them so they cannot hide
            if os.path.islink(full):
                on_disk.add(os.path.relpath(full, root) + "  (symlinked directory)")
        for fn in fs:
            rel = os.path.relpath(os.path.join(d, fn), root)
            if rel.startswith(".git" + os.sep) or rel == a.manifest:
                continue
            on_disk.add(rel)
    extra = sorted(on_disk - set(entries))
    bad += len(malformed)
    if a.strict and extra:
        bad += len(extra)
    print(f"\n{len(entries)} manifest entries, {bad} problem(s); "
          f"{len(extra)} file(s) on disk not in manifest")
    for e in extra:
        print(f"  NOT_IN_MANIFEST {e}")
    return 1 if bad else 0


class _Empty:
    """Unique sentinel: cannot collide with any JSON string value."""
    def __init__(self, kind): self.kind = kind
    def __repr__(self): return f"<empty {self.kind}>"
EMPTY_DICT, EMPTY_LIST = _Empty("dict"), _Empty("list")


def fmt_path(p):
    """Display form of a typed path. Keys use JSON-Pointer escaping (~0, ~1)."""
    parts = []
    for kind, v in p:
        if kind == "k":
            parts.append("/" + str(v).replace("~", "~0").replace("/", "~1"))
        else:
            parts.append(f"[{v}]")
    return "".join(parts) or "(root)"


def flatten(o, p=()):
    """Paths are tuples of ('k', key) / ('i', index), so a dict key such as
    'a/b' or '0' can never collide with nesting or a list index."""
    out = {}
    if isinstance(o, dict):
        if not o:
            out[p] = EMPTY_DICT
        for k, v in o.items():
            out.update(flatten(v, p + (("k", k),)))
    elif isinstance(o, list):
        if not o:
            out[p] = EMPTY_LIST
        for i, v in enumerate(o):
            out.update(flatten(v, p + (("i", i),)))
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
            if not (math.isfinite(x) and math.isfinite(y)):
                over.append((k, x, y, float("inf")))   # non-finite mismatch always fails
                worst = float("inf")
                continue
            d = abs(x - y) / (max(abs(x), abs(y)) or 1.0)
            worst = max(worst, d)
            if d > a.rtol:
                over.append((k, x, y, d))
        elif x != y:
            nonnum.append((k, x, y))
    print(f"rtol declared: {a.rtol}")
    print(f"paths only in frozen: {len(only_a)}; only in reproduced: {len(only_b)}")
    for k in only_a[:a.max_print]: print("  ONLY_FROZEN    ", fmt_path(k))
    for k in only_b[:a.max_print]: print("  ONLY_REPRODUCED", fmt_path(k))
    print(f"non-numeric differences: {len(nonnum)}")
    for k, x, y in nonnum[:a.max_print]: print(f"  {fmt_path(k)}: {x!r} vs {y!r}")
    print(f"numeric values beyond rtol: {len(over)}; max relative difference: {worst:.3e}")
    for k, x, y, d in sorted(over, key=lambda t: -t[3])[:a.max_print]:
        print(f"  {fmt_path(k)}: {x!r} vs {y!r} (rel {d:.3e})")
    ok = not (only_a or only_b or nonnum or over)
    print("RESULT:", "MATCH within tolerance" if ok else "DIFFERENCES FOUND (report as is)")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("checksums"); c.add_argument("root")
    c.add_argument("--manifest", default="SHA256SUMS.txt")
    c.add_argument("--strict", action="store_true",
                   help="treat files not in the manifest as failures"); c.set_defaults(fn=cmd_checksums)
    m = sub.add_parser("compare"); m.add_argument("frozen"); m.add_argument("reproduced")
    m.add_argument("--rtol", type=float, default=1e-10)
    m.add_argument("--max-print", type=int, default=50); m.set_defaults(fn=cmd_compare)
    a = ap.parse_args()
    if a.cmd == "compare":
        if not math.isfinite(a.rtol) or a.rtol < 0:
            ap.error("--rtol must be finite and non-negative")
        if a.max_print < 0:
            ap.error("--max-print must be non-negative")
    sys.exit(a.fn(a))


if __name__ == "__main__":
    main()
