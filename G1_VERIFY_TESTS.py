#!/usr/bin/env python3
# G1_VERIFY_TESTS.py: positive and negative controls for G1_VERIFY_MANIFEST_v2.py and G1_FREEZE.py.
# Works only in temporary directories, copies the 29 listed files from this folder, and deletes everything at the end.
import os, sys, json, shutil, subprocess, tempfile, hashlib, time

HERE = os.path.dirname(os.path.abspath(__file__))
VERIFY = os.path.join(HERE, 'G1_VERIFY_MANIFEST_v2.py')
FREEZE = os.path.join(HERE, 'G1_FREEZE.py')
MANIFEST = os.path.join(HERE, 'G1_FREEZE_CANDIDATE_MANIFEST.json')
GOV_LOG = os.path.join(HERE, 'GOVERNANCE_LOG.md')
LOG = os.path.join(HERE, 'G1_VERIFY_TESTS.json')
MANIFEST_NAME = 'G1_FREEZE_CANDIDATE_MANIFEST.json'
with open(MANIFEST, encoding='utf-8') as handle:
    CANDIDATE = json.load(handle)
NAMES = sorted(f['path'] for f in CANDIDATE['files'])
results = []


def sha(path):
    with open(path, 'rb') as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def canonical(obj):
    return (json.dumps(obj, indent=1, sort_keys=True) + '\n').encode('utf-8')


def package(tmp, name):
    d = os.path.join(tmp, name)
    os.makedirs(d)
    for n in NAMES:
        shutil.copy2(os.path.join(HERE, n), os.path.join(d, n))
    return d


def manifest_file(tmp, name, obj=None, raw=None):
    d = os.path.join(tmp, 'm_' + name)
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, MANIFEST_NAME)
    with open(path, 'wb') as handle:
        handle.write(raw if raw is not None else canonical(obj))
    return path


def verify(manifest_path, pkg, extra=()):
    proc = subprocess.run([sys.executable, VERIFY, manifest_path, pkg, *extra], capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


def freeze(manifest_path, pkg, record, outdir):
    proc = subprocess.run([sys.executable, FREEZE, manifest_path, pkg, record, GOV_LOG, outdir], capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


def case(name, expected_code, code, text, must=None, extra_ok=True):
    ok = code == expected_code and (must is None or must in text) and extra_ok
    results.append({'case': name, 'expected_exit': expected_code, 'actual_exit': code, 'passed': ok,
                    'message': text.strip().splitlines()[-1][:160] if text.strip() else ''})


def mutated(obj_fn):
    copy = json.loads(json.dumps(CANDIDATE))
    obj_fn(copy)
    return copy


def main():
    tmp = tempfile.mkdtemp(prefix='g1_tests_')
    try:
        base = manifest_file(tmp, 'base', CANDIDATE)
        # positive controls
        pkg = package(tmp, 'pkg_ok')
        code, text = verify(base, pkg)
        case('P1_candidate_package_passes_exact_directory', 0, code, text, must='RESULT: PASS')
        pkg2 = package(tmp, 'pkg_inside')
        shutil.copy2(base, os.path.join(pkg2, MANIFEST_NAME))
        code, text = verify(os.path.join(pkg2, MANIFEST_NAME), pkg2)
        case('P2_manifest_inside_package_by_name_passes', 0, code, text, must='RESULT: PASS')

        # extra files and directories (F4)
        pkg = package(tmp, 'pkg_extra')
        open(os.path.join(pkg, 'stray.txt'), 'w').write('x')
        code, text = verify(base, pkg)
        case('N01_extra_file_rejected_in_exact_mode', 2, code, text, must='extra file')
        code, text = verify(base, pkg, ['--allow-extra'])
        case('N02_extra_file_allowed_only_with_flag', 0, code, text, must='RESULT: PASS')
        pkg = package(tmp, 'pkg_subdir')
        os.makedirs(os.path.join(pkg, 'sub'))
        code, text = verify(base, pkg)
        case('N03_subdirectory_rejected', 2, code, text, must='subdirectory')

        # symbolic links (F1, F2, F4)
        outside = os.path.join(tmp, 'outside_secret.txt')
        open(outside, 'w').write('outside the package')
        pkg = package(tmp, 'pkg_link_out')
        target = os.path.join(pkg, NAMES[0]); os.remove(target); os.symlink(outside, target)
        code, text = verify(base, pkg)
        case('N04_listed_file_replaced_by_symlink_to_outside_rejected', 2, code, text, must='symbolic link')
        pkg = package(tmp, 'pkg_link_in')
        target = os.path.join(pkg, NAMES[1]); os.remove(target); os.symlink(os.path.join(pkg, NAMES[2]), target)
        code, text = verify(base, pkg)
        case('N05_listed_file_replaced_by_symlink_inside_rejected', 2, code, text, must='symbolic link')
        pkg = package(tmp, 'pkg_extra_link')
        os.symlink(outside, os.path.join(pkg, 'link_extra'))
        code, text = verify(base, pkg)
        case('N06_extra_symlink_rejected', 2, code, text, must='symbolic link')
        real_pkg = package(tmp, 'pkg_real_root')
        root_link = os.path.join(tmp, 'pkg_root_link'); os.symlink(real_pkg, root_link)
        code, text = verify(base, root_link)
        case('N07_package_directory_that_is_a_symlink_rejected', 2, code, text, must='symbolic link or not a directory')
        pkg = package(tmp, 'pkg_manifest_link')
        ml = os.path.join(tmp, 'manifest_link_dir'); os.makedirs(ml)
        os.symlink(base, os.path.join(ml, MANIFEST_NAME))
        code, text = verify(os.path.join(ml, MANIFEST_NAME), pkg)
        case('N08_manifest_that_is_a_symlink_rejected', 2, code, text, must='not a regular file')

        # path syntax and containment (M3, M4)
        def set_path(index, new):
            def f(obj):
                obj['files'][index]['path'] = new
            return f
        for label, bad in [('N09_absolute_path_rejected', '/etc/hosts'),
                           ('N10_parent_traversal_rejected', '../outside_secret.txt'),
                           ('N11_backslash_path_rejected', 'sub\\file.md'),
                           ('N12_nul_byte_path_rejected', 'bad\x00name.md')]:
            m = manifest_file(tmp, label, mutated(set_path(0, bad)))
            code, text = verify(m, package(tmp, label))
            case(label, 2, code, text, must='(M')

        # manifest self-consistency (M1 to M5)
        m = manifest_file(tmp, 'count28', mutated(lambda o: o['files'].pop()))
        code, text = verify(m, package(tmp, 'count28'))
        case('N13_wrong_entry_count_rejected', 2, code, text, must='expected 29 entries')
        m = manifest_file(tmp, 'required', mutated(set_path(0, 'GOVERNANCE_LOG.md')))
        code, text = verify(m, package(tmp, 'required'))
        case('N14_required_filename_missing_rejected', 2, code, text, must='required files missing')
        def add_key(o):
            o['files'][0]['note'] = 'x'
        m = manifest_file(tmp, 'extrakey', mutated(add_key))
        code, text = verify(m, package(tmp, 'extrakey'))
        case('N15_entry_with_extra_key_rejected', 2, code, text, must='exactly the keys')
        m = manifest_file(tmp, 'indent2', raw=(json.dumps(CANDIDATE, indent=2, sort_keys=True) + '\n').encode())
        code, text = verify(m, package(tmp, 'indent2'))
        case('N16_non_canonical_serialisation_rejected', 2, code, text, must='canonical')
        def upper(o):
            o['files'][0]['sha256'] = o['files'][0]['sha256'].upper()
        m = manifest_file(tmp, 'upper', mutated(upper))
        code, text = verify(m, package(tmp, 'upper'))
        case('N17_uppercase_hex_rejected', 2, code, text, must='lower-case hex')
        def dup(o):
            o['files'][1]['path'] = o['files'][0]['path']
        m = manifest_file(tmp, 'dup', mutated(dup))
        code, text = verify(m, package(tmp, 'dup'))
        case('N18_duplicate_path_rejected', 2, code, text, must='duplicate paths')
        m = manifest_file(tmp, 'unsorted', mutated(lambda o: o['files'].reverse()))
        code, text = verify(m, package(tmp, 'unsorted'))
        case('N19_unsorted_paths_rejected', 2, code, text, must='not sorted')
        m = manifest_file(tmp, 'topkey', mutated(lambda o: o.update({'extra': 1})))
        code, text = verify(m, package(tmp, 'topkey'))
        case('N20_extra_top_level_key_rejected', 2, code, text, must='top-level keys')
        m = manifest_file(tmp, 'wronghash', mutated(lambda o: o['files'][0].update({'sha256': '0' * 64})))
        code, text = verify(m, package(tmp, 'wronghash'))
        case('N21_manifest_hash_wrong_rejected', 2, code, text, must='hash mismatch')

        # file-level tampering (F3)
        pkg = package(tmp, 'pkg_byte')
        with open(os.path.join(pkg, NAMES[3]), 'ab') as handle:
            handle.write(b'x')
        code, text = verify(base, pkg)
        case('N22_one_byte_change_rejected', 2, code, text, must='hash mismatch')
        pkg = package(tmp, 'pkg_missing')
        os.remove(os.path.join(pkg, NAMES[4]))
        code, text = verify(base, pkg)
        case('N23_missing_listed_file_rejected', 2, code, text, must='missing file')

        # freeze procedure and time-of-check consistency
        pkg = package(tmp, 'freeze_ok')
        record = os.path.join(tmp, 'rec_ok.json')
        code, text = verify(base, pkg, ['--record', record])
        out = os.path.join(tmp, 'frozen_ok')
        code, text = freeze(base, pkg, record, out)
        snap_ok = all(sha(os.path.join(out, 'snapshot', n)) == sha(os.path.join(HERE, n)) for n in NAMES) if code == 0 else False
        freeze_rec = json.load(open(os.path.join(out, 'FREEZE_RECORD.json'))) if code == 0 else {}
        case('F1_unchanged_package_freezes_and_snapshot_matches', 0, code, text, must='FREEZE PRODUCED',
             extra_ok=(snap_ok and freeze_rec.get('manifest_sha256') == sha(base)
                       and len(freeze_rec.get('files', {})) == 29 and 'governance_log_sha256_at_freeze' in freeze_rec))

        pkg = package(tmp, 'freeze_tocheck')
        record = os.path.join(tmp, 'rec_tocheck.json')
        verify(base, pkg, ['--record', record])
        with open(os.path.join(pkg, NAMES[5]), 'ab') as handle:
            handle.write(b'!')
        out = os.path.join(tmp, 'frozen_tocheck')
        code, text = freeze(base, pkg, record, out)
        case('F2_file_changed_after_verification_refuses_freeze', 2, code, text, must='REFUSED',
             extra_ok=not os.path.exists(out) and not os.path.exists(out + '.partial'))

        pkg = package(tmp, 'freeze_swap')
        record = os.path.join(tmp, 'rec_swap.json')
        verify(base, pkg, ['--record', record])
        os.remove(os.path.join(pkg, NAMES[6])); os.symlink(outside, os.path.join(pkg, NAMES[6]))
        out = os.path.join(tmp, 'frozen_swap')
        code, text = freeze(base, pkg, record, out)
        case('F3_listed_file_swapped_for_symlink_after_verification_refuses_freeze', 2, code, text, must='REFUSED',
             extra_ok=not os.path.exists(out))

        pkg = package(tmp, 'freeze_extra')
        record = os.path.join(tmp, 'rec_extra.json')
        verify(base, pkg, ['--record', record])
        open(os.path.join(pkg, 'added_later.txt'), 'w').write('x')
        out = os.path.join(tmp, 'frozen_extra')
        code, text = freeze(base, pkg, record, out)
        case('F4_extra_file_added_after_verification_refuses_freeze', 2, code, text, must='REFUSED',
             extra_ok=not os.path.exists(out))

        pkg = package(tmp, 'freeze_otherdir')
        other = package(tmp, 'freeze_other_dir_copy')
        record = os.path.join(tmp, 'rec_other.json')
        verify(base, pkg, ['--record', record])
        out = os.path.join(tmp, 'frozen_other')
        code, text = freeze(base, other, record, out)
        case('F5_record_for_different_package_directory_refuses_freeze', 2, code, text, must='different package directory',
             extra_ok=not os.path.exists(out))

        m_alt = manifest_file(tmp, 'alt_manifest', mutated(lambda o: o.update({'generated_utc': '2000-01-01T00:00:00Z'})))
        pkg = package(tmp, 'freeze_altman')
        record = os.path.join(tmp, 'rec_altman.json')
        verify(base, pkg, ['--record', record])
        out = os.path.join(tmp, 'frozen_altman')
        code, text = freeze(m_alt, pkg, record, out)
        case('F6_record_for_different_manifest_refuses_freeze', 2, code, text, must='different manifest', extra_ok=not os.path.exists(out))

        pkg = package(tmp, 'freeze_allowextra')
        record = os.path.join(tmp, 'rec_ae.json')
        verify(base, pkg, ['--allow-extra', '--record', record])
        out = os.path.join(tmp, 'frozen_ae')
        code, text = freeze(base, pkg, record, out)
        case('F7_record_from_allow_extra_run_refuses_freeze', 2, code, text, must='exact-directory', extra_ok=not os.path.exists(out))

        pkg = package(tmp, 'freeze_tamper_rec')
        record = os.path.join(tmp, 'rec_tamper.json')
        verify(base, pkg, ['--record', record])
        rec = json.load(open(record)); rec['files'][NAMES[0]] = '0' * 64
        json.dump(rec, open(record, 'w'))
        out = os.path.join(tmp, 'frozen_tamper')
        code, text = freeze(base, pkg, record, out)
        case('F8_tampered_verification_record_refuses_freeze', 2, code, text, must='REFUSED', extra_ok=not os.path.exists(out))

        pkg = package(tmp, 'freeze_verifier_rec')
        record = os.path.join(tmp, 'rec_verifier.json')
        verify(base, pkg, ['--record', record])
        rec = json.load(open(record)); rec['verifier_sha256'] = '1' * 64
        json.dump(rec, open(record, 'w'))
        out = os.path.join(tmp, 'frozen_verifier')
        code, text = freeze(base, pkg, record, out)
        case('F9_record_from_different_verifier_refuses_freeze', 2, code, text, must='different verifier', extra_ok=not os.path.exists(out))

        pkg = package(tmp, 'freeze_exists')
        record = os.path.join(tmp, 'rec_exists.json')
        verify(base, pkg, ['--record', record])
        out = os.path.join(tmp, 'frozen_exists'); os.makedirs(out)
        code, text = freeze(base, pkg, record, out)
        case('F10_existing_output_directory_refused', 2, code, text, must='already exists')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    passed = sum(1 for r in results if r['passed'])
    summary = {'run_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
               'verifier_v2_sha256': sha(VERIFY), 'freeze_tool_sha256': sha(FREEZE), 'tests_sha256': sha(os.path.abspath(__file__)),
               'manifest_sha256': sha(MANIFEST), 'cases': len(results), 'passed': passed, 'results': results}
    with open(LOG, 'w', encoding='utf-8') as handle:
        json.dump(summary, handle, indent=1, sort_keys=True)
    for r in results:
        if not r['passed']:
            print(f"FAIL {r['case']}: expected {r['expected_exit']}, got {r['actual_exit']}: {r['message']}")
    print(f'{passed}/{len(results)} G1 verifier and freeze cases passed')
    return 0 if passed == len(results) else 1


if __name__ == '__main__':
    sys.exit(main())
