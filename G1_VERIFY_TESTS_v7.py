#!/usr/bin/env python3
# G1_VERIFY_TESTS_v2.py: positive and negative controls for G1_VERIFY_MANIFEST_v7.py and G1_FREEZE_v7.py.
# Each test builds its own manifest from a package copy, so the tests do not depend on any candidate manifest.
# Works only in temporary directories, which are deleted at the end.
import os, sys, json, shutil, subprocess, tempfile, hashlib, time, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
VERIFY = os.path.join(HERE, 'G1_VERIFY_MANIFEST_v7.py')
FREEZE = os.path.join(HERE, 'G1_FREEZE_v7.py')
GOV_LOG = os.path.join(HERE, 'GOVERNANCE_LOG.md')
LOG = os.path.join(HERE, 'G1_VERIFY_TESTS_v7.json')
_spec = importlib.util.spec_from_file_location('g1v7_tests', VERIFY)
vmod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vmod)
NAMES = sorted(vmod.EXPECTED_PATHS)
MANIFEST_NAME = vmod.MANIFEST_NAME
VERIFY_SHA = None
FREEZE_SHA = None
results = []


ARCHIVE_SHA256 = None
EXTRACTION_ID = None
PLACEHOLDERS_USED = 0


def sha(path):
    with open(path, 'rb') as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def canonical(obj):
    return (json.dumps(obj, indent=1, sort_keys=True) + '\n').encode('utf-8')


def build_manifest(pkg):
    files = [{'path': n, 'sha256': sha(os.path.join(pkg, n))} for n in NAMES]
    return {'package': 'G1 test manifest generated from the package under test',
            'generated_utc': '2026-12-12T00:00:00Z', 'excluded_by_design': ['GOVERNANCE_LOG.md'], 'files': files}


def package(tmp, name):
    d = os.path.join(tmp, name)
    os.makedirs(d)
    for n in NAMES:
        source = os.path.join(HERE, n)
        if not os.path.isfile(source):
            raise RuntimeError(f'expected source file missing; no placeholder is substituted: {n}')
        shutil.copy2(source, os.path.join(d, n))
    return d


def manifest_at(tmp, name, obj=None, raw=None):
    d = os.path.join(tmp, 'm_' + name)
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, MANIFEST_NAME)
    with open(path, 'wb') as handle:
        handle.write(raw if raw is not None else canonical(obj))
    return path


def verify(manifest_path, pkg, extra=()):
    proc = subprocess.run([sys.executable, VERIFY, manifest_path, pkg, *extra], capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


def freeze(manifest_path, pkg, record, outdir, freeze_hash=None, verifier_hash=None):
    args = [sys.executable, FREEZE, manifest_path, pkg, record, GOV_LOG, outdir,
            '--expected-freeze-tool-sha256', freeze_hash or FREEZE_SHA,
            '--expected-verifier-sha256', verifier_hash or VERIFY_SHA]
    proc = subprocess.run(args, capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


def case(name, expected_code, code, text, must=None, extra_ok=True):
    ok = code == expected_code and (must is None or must in text) and extra_ok
    results.append({'case': name, 'expected_exit': expected_code, 'actual_exit': code, 'passed': ok,
                    'message': (text.strip().splitlines()[-1][:160] if text.strip() else '')})


def main():
    global GOV_LOG, VERIFY_SHA, FREEZE_SHA
    VERIFY_SHA, FREEZE_SHA = sha(VERIFY), sha(FREEZE)
    tmp = tempfile.mkdtemp(prefix='g1_tests_v7_')
    GOV_LOG = os.path.join(tmp, 'GOVERNANCE_LOG.md')
    with open(GOV_LOG, 'w', encoding='utf-8') as handle:
        handle.write('temporary governance log created by the test run; the freeze tests need one at a fixed location\n')
    try:
        pristine = package(tmp, 'pristine')
        base_obj = build_manifest(pristine)
        base = manifest_at(tmp, 'base', base_obj)

        # positive controls
        code, text = verify(base, package(tmp, 'p1'))
        case('P1_package_of_listed_files_passes_exact_directory', 0, code, text, must='RESULT: PASS')
        p2 = package(tmp, 'p2')
        shutil.copy2(base, os.path.join(p2, MANIFEST_NAME))
        code, text = verify(os.path.join(p2, MANIFEST_NAME), p2)
        case('P2_manifest_inside_package_by_name_passes', 0, code, text, must='RESULT: PASS')

        # extra entries (F4)
        pkg = package(tmp, 'n01')
        open(os.path.join(pkg, 'stray.txt'), 'w').write('x')
        code, text = verify(base, pkg)
        case('N01_extra_file_rejected_in_exact_mode', 2, code, text, must='extra file')
        code, text = verify(base, pkg, ['--allow-extra'])
        case('N02_extra_file_allowed_only_with_flag', 0, code, text, must='RESULT: PASS')
        pkg = package(tmp, 'n03')
        os.makedirs(os.path.join(pkg, 'sub'))
        code, text = verify(base, pkg)
        case('N03_subdirectory_rejected', 2, code, text, must='subdirectory')

        # symbolic links (F1, F2, F4)
        outside = os.path.join(tmp, 'outside_secret.txt')
        open(outside, 'w').write('outside the package')
        pkg = package(tmp, 'n04')
        os.remove(os.path.join(pkg, NAMES[0])); os.symlink(outside, os.path.join(pkg, NAMES[0]))
        code, text = verify(base, pkg)
        case('N04_listed_file_replaced_by_symlink_to_outside_rejected', 2, code, text, must='without following symbolic links')
        pkg = package(tmp, 'n05')
        os.remove(os.path.join(pkg, NAMES[1])); os.symlink(os.path.join(pkg, NAMES[2]), os.path.join(pkg, NAMES[1]))
        code, text = verify(base, pkg)
        case('N05_listed_file_replaced_by_symlink_inside_rejected', 2, code, text, must='without following symbolic links')
        pkg = package(tmp, 'n06')
        os.symlink(outside, os.path.join(pkg, 'link_extra'))
        code, text = verify(base, pkg)
        case('N06_extra_symlink_rejected', 2, code, text, must='symbolic link')
        real_pkg = package(tmp, 'n07_real')
        root_link = os.path.join(tmp, 'n07_root_link'); os.symlink(real_pkg, root_link)
        code, text = verify(base, root_link)
        case('N07_package_directory_that_is_a_symlink_rejected', 2, code, text, must='symbolic link or not a directory')
        ml = os.path.join(tmp, 'n08_manifest_link'); os.makedirs(ml)
        os.symlink(base, os.path.join(ml, MANIFEST_NAME))
        code, text = verify(os.path.join(ml, MANIFEST_NAME), package(tmp, 'n08'))
        case('N08_manifest_that_is_a_symlink_rejected', 2, code, text, must='without following symbolic links')

        # openat-style traversal unit control: an intermediate symbolic link component must be rejected
        root = os.path.join(tmp, 'u1_root'); os.makedirs(os.path.join(root, 'real'))
        open(os.path.join(root, 'real', 'f.txt'), 'w').write('x')
        os.symlink(os.path.join(root, 'real'), os.path.join(root, 'link'))
        fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            ok_problems, bad_problems = [], []
            good = vmod.open_listed(fd, 'real/f.txt', ok_problems)
            bad = vmod.open_listed(fd, 'link/f.txt', bad_problems)
        finally:
            os.close(fd)
        results.append({'case': 'U1_intermediate_symlink_component_rejected_by_descriptor_walk',
                        'expected_exit': 0, 'actual_exit': 0, 'passed': good == b'x' and bad is None and bool(bad_problems),
                        'message': (bad_problems[0] if bad_problems else 'no problem recorded')[:160]})

        # path syntax and containment (M3, M4)
        def set_path(index, new):
            def f(obj):
                obj['files'][index]['path'] = new
            return f
        def mutated(fn):
            copy = json.loads(json.dumps(base_obj)); fn(copy); return copy
        for label, bad_path in [('N09_absolute_path_rejected', '/etc/hosts'),
                                ('N10_parent_traversal_rejected', '../outside_secret.txt'),
                                ('N11_backslash_path_rejected', 'sub\\file.md'),
                                ('N12_nul_byte_path_rejected', 'bad\x00name.md')]:
            m = manifest_at(tmp, label, mutated(set_path(0, bad_path)))
            code, text = verify(m, package(tmp, label))
            case(label, 2, code, text, must='(M')

        # manifest self-consistency (M1 to M5)
        m = manifest_at(tmp, 'count18', mutated(lambda o: o['files'].pop()))
        code, text = verify(m, package(tmp, 'count18'))
        case('N13_wrong_entry_count_rejected', 2, code, text, must=f'expected {len(NAMES)} entries')
        m = manifest_at(tmp, 'required', mutated(set_path(0, 'GOVERNANCE_LOG.md')))
        code, text = verify(m, package(tmp, 'required'))
        case('N14_required_filename_missing_rejected', 2, code, text, must='required files missing')
        def add_key(o):
            o['files'][0]['note'] = 'x'
        m = manifest_at(tmp, 'extrakey', mutated(add_key))
        code, text = verify(m, package(tmp, 'extrakey'))
        case('N15_entry_with_extra_key_rejected', 2, code, text, must='exactly the keys')
        m = manifest_at(tmp, 'indent2', raw=(json.dumps(base_obj, indent=2, sort_keys=True) + '\n').encode())
        code, text = verify(m, package(tmp, 'indent2'))
        case('N16_non_canonical_serialisation_rejected', 2, code, text, must='canonical')
        def upper(o):
            o['files'][0]['sha256'] = o['files'][0]['sha256'].upper()
        m = manifest_at(tmp, 'upper', mutated(upper))
        code, text = verify(m, package(tmp, 'upper'))
        case('N17_uppercase_hex_rejected', 2, code, text, must='lower-case hex')
        def dup(o):
            o['files'][1]['path'] = o['files'][0]['path']
        m = manifest_at(tmp, 'dup', mutated(dup))
        code, text = verify(m, package(tmp, 'dup'))
        case('N18_duplicate_path_rejected', 2, code, text, must='duplicate paths')
        m = manifest_at(tmp, 'unsorted', mutated(lambda o: o['files'].reverse()))
        code, text = verify(m, package(tmp, 'unsorted'))
        case('N19_unsorted_paths_rejected', 2, code, text, must='not sorted')
        m = manifest_at(tmp, 'topkey', mutated(lambda o: o.update({'extra': 1})))
        code, text = verify(m, package(tmp, 'topkey'))
        case('N20_extra_top_level_key_rejected', 2, code, text, must='top-level keys')
        m = manifest_at(tmp, 'wronghash', mutated(lambda o: o['files'][0].update({'sha256': '0' * 64})))
        code, text = verify(m, package(tmp, 'wronghash'))
        case('N21_manifest_hash_wrong_rejected', 2, code, text, must='hash mismatch')

        # file-level tampering (F3)
        pkg = package(tmp, 'n22')
        with open(os.path.join(pkg, NAMES[3]), 'ab') as handle:
            handle.write(b'x')
        code, text = verify(base, pkg)
        case('N22_one_byte_change_rejected', 2, code, text, must='hash mismatch')
        pkg = package(tmp, 'n23')
        os.remove(os.path.join(pkg, NAMES[4]))
        code, text = verify(base, pkg)
        case('N23_missing_listed_file_rejected', 2, code, text, must='missing file')

        # freeze procedure: time-of-check and expected-hash binding
        pkg = package(tmp, 'f1')
        rec = os.path.join(tmp, 'rec_f1.json')
        verify(base, pkg, ['--record', rec])
        out = os.path.join(tmp, 'frozen_f1')
        code, text = freeze(base, pkg, rec, out)
        snap_ok = (code == 0 and all(sha(os.path.join(out, 'snapshot', n)) == sha(os.path.join(pkg, n)) for n in NAMES))
        fr = json.load(open(os.path.join(out, 'FREEZE_RECORD.json'))) if code == 0 else {}
        case('F1_unchanged_package_freezes_and_snapshot_matches', 0, code, text, must='FREEZE PRODUCED',
             extra_ok=snap_ok and fr.get('manifest_sha256') == sha(base) and len(fr.get('files', {})) == len(NAMES)
             and 'governance_log_sha256_at_freeze' in fr)

        pkg = package(tmp, 'f2')
        rec = os.path.join(tmp, 'rec_f2.json'); verify(base, pkg, ['--record', rec])
        with open(os.path.join(pkg, NAMES[5]), 'ab') as handle:
            handle.write(b'!')
        out = os.path.join(tmp, 'frozen_f2')
        code, text = freeze(base, pkg, rec, out)
        case('F2_file_changed_after_verification_refuses_freeze', 2, code, text, must='REFUSED',
             extra_ok=not os.path.exists(out) and not os.path.exists(out + '.partial'))

        pkg = package(tmp, 'f3')
        rec = os.path.join(tmp, 'rec_f3.json'); verify(base, pkg, ['--record', rec])
        os.remove(os.path.join(pkg, NAMES[6])); os.symlink(outside, os.path.join(pkg, NAMES[6]))
        out = os.path.join(tmp, 'frozen_f3')
        code, text = freeze(base, pkg, rec, out)
        case('F3_listed_file_swapped_for_symlink_refuses_freeze', 2, code, text, must='REFUSED', extra_ok=not os.path.exists(out))

        pkg = package(tmp, 'f4')
        rec = os.path.join(tmp, 'rec_f4.json'); verify(base, pkg, ['--record', rec])
        open(os.path.join(pkg, 'added_later.txt'), 'w').write('x')
        out = os.path.join(tmp, 'frozen_f4')
        code, text = freeze(base, pkg, rec, out)
        case('F4_extra_file_added_after_verification_refuses_freeze', 2, code, text, must='REFUSED', extra_ok=not os.path.exists(out))

        pkg = package(tmp, 'f5')
        other = package(tmp, 'f5_other')
        rec = os.path.join(tmp, 'rec_f5.json'); verify(base, pkg, ['--record', rec])
        out = os.path.join(tmp, 'frozen_f5')
        code, text = freeze(base, other, rec, out)
        case('F5_record_for_different_package_directory_refuses_freeze', 2, code, text, must='different package directory',
             extra_ok=not os.path.exists(out))

        alt = manifest_at(tmp, 'alt', mutated(lambda o: o.update({'generated_utc': '2000-01-01T00:00:00Z'})))
        pkg = package(tmp, 'f6')
        rec = os.path.join(tmp, 'rec_f6.json'); verify(base, pkg, ['--record', rec])
        out = os.path.join(tmp, 'frozen_f6')
        code, text = freeze(alt, pkg, rec, out)
        case('F6_record_for_different_manifest_refuses_freeze', 2, code, text, must='different manifest', extra_ok=not os.path.exists(out))

        pkg = package(tmp, 'f7')
        rec = os.path.join(tmp, 'rec_f7.json'); verify(base, pkg, ['--allow-extra', '--record', rec])
        out = os.path.join(tmp, 'frozen_f7')
        code, text = freeze(base, pkg, rec, out)
        case('F7_record_from_allow_extra_run_refuses_freeze', 2, code, text, must='exact-directory', extra_ok=not os.path.exists(out))

        pkg = package(tmp, 'f8')
        rec = os.path.join(tmp, 'rec_f8.json'); verify(base, pkg, ['--record', rec])
        r8 = json.load(open(rec)); r8['files'][NAMES[0]] = '0' * 64; json.dump(r8, open(rec, 'w'))
        out = os.path.join(tmp, 'frozen_f8')
        code, text = freeze(base, pkg, rec, out)
        case('F8_tampered_verification_record_refuses_freeze', 2, code, text, must='REFUSED', extra_ok=not os.path.exists(out))

        pkg = package(tmp, 'f9')
        out = os.path.join(tmp, 'frozen_f9')
        code, text = freeze(base, pkg, os.path.join(tmp, 'no_record.json'), out)
        case('F9_missing_record_refuses_freeze', 2, code, text, must='REFUSED', extra_ok=not os.path.exists(out))

        pkg = package(tmp, 'f10')
        rec = os.path.join(tmp, 'rec_f10.json'); verify(base, pkg, ['--record', rec])
        out = os.path.join(tmp, 'frozen_f10'); os.makedirs(out)
        code, text = freeze(base, pkg, rec, out)
        case('F10_existing_output_directory_refused', 2, code, text, must='already exists')

        pkg = package(tmp, 'f11')
        rec = os.path.join(tmp, 'rec_f11.json'); verify(base, pkg, ['--record', rec])
        out = os.path.join(tmp, 'frozen_f11')
        code, text = freeze(base, pkg, rec, out, freeze_hash='1' * 64)
        case('F11_wrong_expected_freeze_tool_hash_refuses_before_reading', 2, code, text, must='freeze tool hash differs',
             extra_ok=not os.path.exists(out))

        pkg = package(tmp, 'f12')
        rec = os.path.join(tmp, 'rec_f12.json'); verify(base, pkg, ['--record', rec])
        out = os.path.join(tmp, 'frozen_f12')
        code, text = freeze(base, pkg, rec, out, verifier_hash='2' * 64)
        case('F12_wrong_expected_verifier_hash_refuses_before_reading', 2, code, text, must='verifier hash differs',
             extra_ok=not os.path.exists(out))

        pkg = package(tmp, 'f13')
        rec = os.path.join(tmp, 'rec_f13.json'); verify(base, pkg, ['--record', rec])
        out = os.path.join(tmp, 'frozen_f13')
        code, text = freeze(base, pkg, rec, out)
        fr = json.load(open(os.path.join(out, 'FREEZE_RECORD.json'))) if code == 0 else {}
        case('F13_freeze_record_binds_expected_hashes_and_log_hash', 0, code, text, must='FREEZE PRODUCED',
             extra_ok=fr.get('expected_freeze_tool_sha256_bound') == FREEZE_SHA and fr.get('expected_verifier_sha256_bound') == VERIFY_SHA
             and len(fr.get('governance_log_sha256_at_freeze', '')) == 64)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    passed = sum(1 for r in results if r['passed'])
    summary = {'archive_sha256': ARCHIVE_SHA256, 'extraction_id': EXTRACTION_ID, 'placeholders_used': PLACEHOLDERS_USED,
               'sources_checked': len(NAMES), 'run_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
               'verifier_v7_sha256': sha(VERIFY), 'freeze_v7_sha256': sha(FREEZE), 'tests_sha256': sha(os.path.abspath(__file__)),
               'expected_paths_count': len(NAMES), 'cases': len(results), 'passed': passed, 'results': results}
    with open(LOG, 'w', encoding='utf-8') as handle:
        json.dump(summary, handle, indent=1, sort_keys=True)
    for r in results:
        if not r['passed']:
            print(f"FAIL {r['case']}: expected {r['expected_exit']}, got {r['actual_exit']}: {r['message']}")
    print(f'{passed}/{len(results)} G1 verifier v7 and freeze v7 cases passed')
    return 0 if passed == len(results) else 1


if __name__ == '__main__':
    _args = sys.argv[1:]
    if '--archive-sha256' in _args:
        ARCHIVE_SHA256 = _args[_args.index('--archive-sha256') + 1]
    if '--extraction-id' in _args:
        EXTRACTION_ID = _args[_args.index('--extraction-id') + 1]
    sys.exit(main())
