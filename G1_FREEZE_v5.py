#!/usr/bin/env python3
# G1_FREEZE_v5.py: freeze procedure (supersedes v4; imports verifier v5; manifest copy keeps its own name)
# The manifest copy in the snapshot keeps the manifest's own file name.
# Usage: python3 G1_FREEZE_v5.py MANIFEST PACKAGE_DIR RECORD GOVERNANCE_LOG OUTDIR \
#            --expected-freeze-tool-sha256 HASH --expected-verifier-sha256 HASH
# The two expected hashes are supplied by the reviewer from the reviewed record. Before any package file or manifest is
# read, the tool checks that its own SHA-256 and the verifier's SHA-256 equal those values; otherwise it refuses (exit 2).
# It then refuses unless: the record is for this manifest, this package directory and this verifier, as an exact-directory
# verification; the exact-directory verification passes now; every file hash read now equals the record's hash; OUTDIR does
# not exist. The bytes hashed are the bytes written to the snapshot.
# This tool records what was frozen. It is not an approval, a signature or a G2 authorisation.
import sys, os, json, hashlib, shutil, time, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('g1_verify_v5', os.path.join(HERE, 'G1_VERIFY_MANIFEST_v5.py'))
verifier = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(verifier)


def sha_file(path):
    with open(path, 'rb') as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def refuse(message):
    print(f'REFUSED: {message}', file=sys.stderr)
    sys.exit(2)


def parse(argv):
    args = argv[1:]
    expected = {}
    for flag in ('--expected-freeze-tool-sha256', '--expected-verifier-sha256'):
        if flag not in args or args.index(flag) + 1 >= len(args):
            return None
        index = args.index(flag)
        expected[flag] = args[index + 1]
        args = args[:index] + args[index + 2:]
    if len(args) != 5:
        return None
    return args, expected


def main(argv):
    parsed = parse(argv)
    if parsed is None:
        print('usage: G1_FREEZE_v5.py MANIFEST PACKAGE_DIR RECORD GOVERNANCE_LOG OUTDIR '
              '--expected-freeze-tool-sha256 HASH --expected-verifier-sha256 HASH', file=sys.stderr)
        return 3
    (manifest, package, record_path, log_path, outdir), expected = parsed
    if sha_file(os.path.abspath(__file__)) != expected['--expected-freeze-tool-sha256']:
        refuse('freeze tool hash differs from the expected value; nothing was read')
    if sha_file(verifier.__file__) != expected['--expected-verifier-sha256']:
        refuse('verifier hash differs from the expected value; nothing was read')
    if os.path.exists(outdir) or os.path.exists(outdir + '.partial'):
        refuse('output directory already exists')
    if not os.path.isfile(record_path):
        refuse('verification record not found')
    with open(record_path, encoding='utf-8') as handle:
        record = json.load(handle)
    if record.get('manifest_sha256') != sha_file(manifest):
        refuse('verification record is for a different manifest, or the manifest has changed')
    if record.get('package_dir') != os.path.realpath(package):
        refuse('verification record is for a different package directory')
    if record.get('allow_extra') is not False:
        refuse('verification record must come from an exact-directory verification')
    if record.get('verifier_sha256') != expected['--expected-verifier-sha256']:
        refuse('verification record was produced by a different verifier')
    manifest_sha, data, hashes, problems = verifier.verify(manifest, package, allow_extra=False)
    if problems:
        refuse('exact-directory verification fails at freeze time: ' + '; '.join(problems[:3]))
    if record.get('files') != hashes:
        refuse('file hashes changed since verification (time-of-check failure)')
    partial = outdir + '.partial'
    os.makedirs(os.path.join(partial, 'snapshot'))
    try:
        for rel, content in data.items():
            with open(os.path.join(partial, 'snapshot', rel), 'wb') as handle:
                handle.write(content)
        for rel in data:
            if sha_file(os.path.join(partial, 'snapshot', rel)) != hashes[rel]:
                raise RuntimeError(f'snapshot does not match the hashed bytes: {rel}')
        with open(manifest, 'rb') as handle:
            manifest_bytes = handle.read()
        if hashlib.sha256(manifest_bytes).hexdigest() != manifest_sha:
            raise RuntimeError('manifest bytes changed while being copied')
        with open(os.path.join(partial, os.path.basename(manifest)), 'wb') as handle:
            handle.write(manifest_bytes)
        freeze = {'freeze_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                  'status': ('FREEZE PRODUCED. Human approvals, signatures and the G2 authorisation are recorded '
                             'separately and are not implied by this file.'),
                  'manifest_name': os.path.basename(manifest), 'manifest_sha256': manifest_sha,
                  'package_dir': record['package_dir'], 'expected_count': verifier.EXPECTED_COUNT,
                  'files': hashes,
                  'expected_freeze_tool_sha256_bound': expected['--expected-freeze-tool-sha256'],
                  'expected_verifier_sha256_bound': expected['--expected-verifier-sha256'],
                  'verification_record_sha256': sha_file(record_path),
                  'freeze_tool_sha256': sha_file(os.path.abspath(__file__)),
                  'governance_log_path': os.path.abspath(log_path),
                  'governance_log_sha256_at_freeze': sha_file(log_path)}
        with open(os.path.join(partial, 'FREEZE_RECORD.json'), 'w', encoding='utf-8') as handle:
            json.dump(freeze, handle, indent=1, sort_keys=True)
            handle.write('\n')
        os.rename(partial, outdir)
    except BaseException:
        shutil.rmtree(partial, ignore_errors=True)
        raise
    print(f'FREEZE PRODUCED: manifest SHA-256 {manifest_sha}; {len(hashes)} files snapshotted; output {outdir}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
