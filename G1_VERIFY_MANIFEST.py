#!/usr/bin/env python3
# G1_VERIFY_MANIFEST.py: standalone verification of a G1 candidate or frozen manifest.
# Depends only on the Python standard library. It does not use any other project tool.
# Usage: python3 G1_VERIFY_MANIFEST.py MANIFEST.json ROOT_DIR
# Hashing procedure: SHA-256 over the exact bytes of each file, written as 64 lower-case hexadecimal characters.
# Canonical serialisation of the manifest: json.dumps(obj, indent=1, sort_keys=True) + "\n", UTF-8, LF newlines.
# Checks: canonical serialisation (round-trip); no duplicate or unsorted paths; every listed file exists under ROOT_DIR
# and its SHA-256 matches. Exit 0 on PASS; 2 on FAIL; 3 on usage error.
import sys, os, json, hashlib


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def main(manifest_path, root):
    with open(manifest_path, 'rb') as handle:
        raw = handle.read()
    problems = []
    try:
        manifest = json.loads(raw.decode('utf-8'))
    except (UnicodeDecodeError, ValueError) as error:
        print(f"RESULT: FAIL (manifest is not valid UTF-8 JSON: {error})")
        return 2
    canonical = (json.dumps(manifest, indent=1, sort_keys=True) + '\n').encode('utf-8')
    if canonical != raw:
        problems.append('manifest is not in canonical serialisation')
    files = manifest.get('files', [])
    paths = [f['path'] for f in files]
    if len(set(paths)) != len(paths):
        problems.append('duplicate paths in manifest')
    if paths != sorted(paths):
        problems.append('paths are not sorted')
    for entry in files:
        target = os.path.join(root, entry['path'])
        if not os.path.isfile(target):
            problems.append(f"missing file: {entry['path']}")
            continue
        with open(target, 'rb') as handle:
            if sha_bytes(handle.read()) != entry['sha256']:
                problems.append(f"hash mismatch: {entry['path']}")
    print(f"manifest SHA-256 over exact bytes: {sha_bytes(raw)}")
    print(f"entries checked: {len(files)}")
    print("RESULT: " + ("PASS" if not problems else "FAIL"))
    for problem in problems:
        print(f"  - {problem}")
    return 0 if not problems else 2


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('usage: G1_VERIFY_MANIFEST.py MANIFEST.json ROOT_DIR', file=sys.stderr)
        sys.exit(3)
    sys.exit(main(sys.argv[1], sys.argv[2]))
