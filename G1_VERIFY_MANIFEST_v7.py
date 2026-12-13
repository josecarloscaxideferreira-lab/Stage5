#!/usr/bin/env python3
# G1_VERIFY_MANIFEST_v7.py: standalone verifier (supersedes v5; logic unchanged; the expected list and the in-package
# manifest name are stated constants). A manifest outside PACKAGE_DIR is accepted under any name. An in-package
# manifest is accepted only under MANIFEST_NAME. Hashes are SHA-256 over the exact bytes read through descriptors.
# Usage: python3 G1_VERIFY_MANIFEST_v7.py MANIFEST.json PACKAGE_DIR [--allow-extra] [--record RECORD.json]
# Exit: 0 PASS; 2 FAIL; 3 usage error.
# Checks, all of which must pass:
#   M1 canonical serialisation of the manifest: json.dumps(obj, indent=1, sort_keys=True) + LF, UTF-8.
#   M2 top-level keys are exactly package, generated_utc, excluded_by_design, files; each entry has exactly path and sha256.
#   M3 the entry count is EXPECTED_COUNT and the path set equals EXPECTED_PATHS, which are fixed in this file.
#   M4 paths are unique, sorted, relative and normal: no empty, '.', '..', absolute, backslash or NUL.
#   M5 every sha256 is 64 lower-case hexadecimal characters.
#   F1 PACKAGE_DIR is opened as a directory with O_NOFOLLOW; a symbolic link there fails.
#   F2 each listed file is opened by walking from a directory file descriptor, with O_NOFOLLOW at every component
#      (openat-style). A symbolic link in any component fails, and a swap of a directory between steps cannot redirect the walk.
#   F3 each listed file is a regular file; its descriptor is fstat-checked; the exact bytes hash to the listed sha256.
#   F4 unless --allow-extra: the package directory, listed through its descriptor, contains only the listed files, plus the
#      manifest if it is named G1_FREEZE_CANDIDATE_MANIFEST_v7.json and lies in PACKAGE_DIR. No subdirectories, symbolic links or other files.
# Time-of-check: a verification record (--record) stores the manifest hash, the package directory, every file hash read,
# and the verifier's own hash. The freeze tool refuses to freeze if any of these differ at freeze time.
import sys, os, json, hashlib, re, stat, errno

EXPECTED_COUNT = 21
EXPECTED_PATHS = frozenset(['CALIBRATION_CONSTANTS_SCRIPT_v1.5.py', 'CALIBRATION_SCRIPT_TEST_LOG_v1.9.json', 'CALIBRATION_VERIFY_v1.9.py', 'COMPARISON_POLICY_v1.9.md', 'DEVELOPMENT_CALIBRATION_CLASS_LIST.csv', 'DEVELOPMENT_VERIFICATION_PROCEDURE_v1.1.md', 'EXECUTION_ENVIRONMENT_ARTIFACTS_sandbox.json', 'EXECUTION_ENVIRONMENT_SPEC_v1.1.md', 'FINAL_CHECKS_v1.5.json', 'FINAL_CHECKS_v1.5.py', 'G1_FREEZE_v7.py', 'G1_VERIFY_MANIFEST_v7.py', 'G1_VERIFY_TESTS_v7.json', 'G1_VERIFY_TESTS_v7.py', 'NUMPY_BUILD_CONFIG_sandbox.json', 'NUMPY_BUILD_CONFIG_sandbox_RAW.txt', 'REFERENCE_SELFTEST_sandbox_v1.1.json', 'STAGE6_CALIBRATION_ADDENDUM_v1.4_FOR_COUNTERSIGNATURE.md', 'SUCCESS_NULL_CRITERIA_v1.2.md', 'TEST_CALIBRATION_SCRIPT_v1.9.py', 'VERIFICATION_SCOPE_STATEMENT_v1.1.md'])
TOP_KEYS = frozenset(['package', 'generated_utc', 'excluded_by_design', 'files'])
ENTRY_KEYS = frozenset(['path', 'sha256'])
HEX64 = re.compile(r'[0-9a-f]{64}')
MANIFEST_NAME = 'G1_FREEZE_CANDIDATE_MANIFEST_v7.json'  # the only in-package manifest name this verifier recognises
NOFOLLOW = getattr(os, 'O_NOFOLLOW', 0)
DIRECTORY = getattr(os, 'O_DIRECTORY', 0)


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def canonical_bytes(obj):
    return (json.dumps(obj, indent=1, sort_keys=True) + '\n').encode('utf-8')


def check_path_syntax(path):
    if not isinstance(path, str) or path == '':
        return 'empty or non-string path'
    if '\x00' in path:
        return 'NUL byte in path'
    if '\\' in path:
        return 'backslash in path'
    if path.startswith('/') or os.path.isabs(path):
        return 'absolute path'
    if any(part in ('', '.', '..') for part in path.split('/')):
        return 'non-normal path component'
    return None


def check_manifest(raw):
    problems = []
    try:
        manifest = json.loads(raw.decode('utf-8'))
    except (UnicodeDecodeError, ValueError) as error:
        return None, [f'manifest is not UTF-8 JSON: {error} (M1)']
    if canonical_bytes(manifest) != raw:
        problems.append('manifest is not in canonical serialisation (M1)')
    if not isinstance(manifest, dict) or set(manifest) != TOP_KEYS:
        return None, [f'top-level keys must be exactly {sorted(TOP_KEYS)} (M2)']
    files = manifest['files']
    if not isinstance(files, list):
        return None, ['files is not a list (M2)']
    for entry in files:
        if not isinstance(entry, dict) or set(entry) != ENTRY_KEYS:
            return None, ['an entry does not have exactly the keys path and sha256 (M2)']
    paths = [entry['path'] for entry in files]
    if not all(isinstance(p, str) for p in paths):
        return None, ['a path is not a string (M4)']
    if len(files) != EXPECTED_COUNT:
        problems.append(f'expected {EXPECTED_COUNT} entries, found {len(files)} (M3)')
    missing = sorted(EXPECTED_PATHS - set(paths))
    unexpected = sorted(set(paths) - EXPECTED_PATHS)
    if missing:
        problems.append(f'required files missing from manifest: {missing} (M3)')
    if unexpected:
        problems.append(f'unexpected files in manifest: {unexpected} (M3)')
    if len(set(paths)) != len(paths):
        problems.append('duplicate paths (M4)')
    if paths != sorted(paths):
        problems.append('paths are not sorted (M4)')
    for entry in files:
        error = check_path_syntax(entry['path'])
        if error:
            problems.append(f"{error}: {entry['path']!r} (M4)")
        if not isinstance(entry['sha256'], str) or HEX64.fullmatch(entry['sha256']) is None:
            problems.append(f"sha256 is not 64 lower-case hex for {entry['path']!r} (M5)")
    return manifest, problems


def open_listed(package_fd, rel, problems):
    """Walk from a directory descriptor, O_NOFOLLOW at every component (openat-style), then read the regular file."""
    parts = rel.split('/')
    dir_fd = os.dup(package_fd)
    try:
        for part in parts[:-1]:
            next_fd = os.open(part, os.O_RDONLY | DIRECTORY | NOFOLLOW, dir_fd=dir_fd)
            os.close(dir_fd)
            dir_fd = next_fd
        fd = os.open(parts[-1], os.O_RDONLY | NOFOLLOW, dir_fd=dir_fd)
    except OSError as error:
        if error.errno == errno.ENOENT:
            problems.append(f'missing file: {rel} (F3)')
        else:
            problems.append(f'cannot open {rel} without following symbolic links: {error} (F2)')
        return None
    finally:
        os.close(dir_fd)
    try:
        fst = os.fstat(fd)
        if not stat.S_ISREG(fst.st_mode):
            problems.append(f'not a regular file: {rel} (F3)')
            return None
        chunks = []
        while True:
            block = os.read(fd, 1 << 20)
            if not block:
                break
            chunks.append(block)
        return b''.join(chunks)
    finally:
        os.close(fd)


def verify(manifest_path, package_dir, allow_extra=False):
    problems = []
    if os.path.islink(package_dir) or not os.path.isdir(package_dir):
        return None, None, None, ['package directory is a symbolic link or not a directory (F1)']
    try:
        package_fd = os.open(package_dir, os.O_RDONLY | DIRECTORY | NOFOLLOW)
    except OSError as error:
        return None, None, None, [f'cannot open package directory without following links: {error} (F1)']
    try:
        try:
            manifest_fd = os.open(manifest_path, os.O_RDONLY | NOFOLLOW)
        except OSError as error:
            return None, None, None, [f'cannot open manifest without following symbolic links: {error} (M1/F3)']
        try:
            mst = os.fstat(manifest_fd)
            if not stat.S_ISREG(mst.st_mode):
                return None, None, None, ['manifest is not a regular file (F3)']
            chunks = []
            while True:
                block = os.read(manifest_fd, 1 << 20)
                if not block:
                    break
                chunks.append(block)
            raw = b''.join(chunks)
        finally:
            os.close(manifest_fd)
        manifest, syntax_problems = check_manifest(raw)
        problems += syntax_problems
        data, hashes = {}, {}
        if manifest is not None:
            for entry in manifest['files']:
                if check_path_syntax(entry['path']) is not None:
                    continue
                content = open_listed(package_fd, entry['path'], problems)
                if content is None:
                    continue
                digest = sha_bytes(content)
                data[entry['path']] = content
                hashes[entry['path']] = digest
                if digest != entry['sha256']:
                    problems.append(f"hash mismatch: {entry['path']} (F3)")
        if not allow_extra:
            manifest_inside = (os.path.realpath(manifest_path)
                               == os.path.join(os.path.realpath(package_dir), MANIFEST_NAME))
            with os.scandir(package_fd) as iterator:
                for item in iterator:
                    rel = item.name
                    mode = item.stat(follow_symlinks=False).st_mode
                    if stat.S_ISLNK(mode):
                        problems.append(f'symbolic link in package: {rel} (F4)')
                    elif stat.S_ISDIR(mode):
                        problems.append(f'subdirectory in package: {rel} (F4)')
                    elif rel in EXPECTED_PATHS:
                        continue
                    elif rel == MANIFEST_NAME and manifest_inside:
                        continue
                    else:
                        problems.append(f'extra file in package: {rel} (F4)')
        return sha_bytes(raw), data, hashes, problems
    finally:
        os.close(package_fd)


def main(argv):
    args = argv[1:]
    allow_extra = '--allow-extra' in args
    args = [a for a in args if a != '--allow-extra']
    record_path = None
    if '--record' in args:
        index = args.index('--record')
        if index + 1 >= len(args):
            print('usage error: --record needs a path', file=sys.stderr)
            return 3
        record_path = args[index + 1]
        args = args[:index] + args[index + 2:]
    if len(args) != 2:
        print('usage: G1_VERIFY_MANIFEST_v7.py MANIFEST.json PACKAGE_DIR [--allow-extra] [--record RECORD.json]', file=sys.stderr)
        return 3
    manifest_path, package_dir = args
    manifest_sha, data, hashes, problems = verify(manifest_path, package_dir, allow_extra)
    if manifest_sha is not None:
        print(f'manifest SHA-256 over exact bytes: {manifest_sha}')
    print(f'expected entries: {EXPECTED_COUNT}; file hashes read: {len(hashes or {})}')
    if problems:
        print('RESULT: FAIL')
        for problem in problems:
            print(f'  - {problem}')
        return 2
    print('RESULT: PASS')
    if record_path:
        with open(os.path.abspath(__file__), 'rb') as handle:
            verifier_sha = sha_bytes(handle.read())
        record = {'manifest_sha256': manifest_sha, 'package_dir': os.path.realpath(package_dir),
                  'allow_extra': allow_extra, 'traversal': 'openat-style, O_NOFOLLOW per component, from a directory descriptor',
                  'files': dict(sorted(hashes.items())), 'verifier_sha256': verifier_sha}
        with open(record_path, 'w', encoding='utf-8') as handle:
            json.dump(record, handle, indent=1, sort_keys=True)
            handle.write('\n')
        print(f'verification record written: {record_path}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
