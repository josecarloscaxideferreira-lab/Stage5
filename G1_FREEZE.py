#!/usr/bin/env python3
# G1_FREEZE.py: freeze procedure with time-of-check consistency. Standard library, plus G1_VERIFY_MANIFEST_v2.py in this folder.
# Usage: python3 G1_FREEZE.py MANIFEST PACKAGE_DIR VERIFICATION_RECORD GOVERNANCE_LOG OUTDIR
# Refuses (exit 2, nothing left behind) unless all of the following hold at freeze time:
#   the verification record was produced for this manifest (exact-bytes SHA-256), this package directory (real path),
#   by this verifier (its SHA-256), as an exact-directory verification; the exact-directory verification passes now;
#   every file hash read now equals the hash in the record; OUTDIR does not exist.
# The bytes that are hashed are the same in-memory bytes that are written to the snapshot, so nothing can change in between.
# This tool produces a record of what was frozen. It is not an approval, a signature or a G2 authorisation.
import sys, os, json, hashlib, shutil, time, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('g1_verify_v2', os.path.join(HERE, 'G1_VERIFY_MANIFEST_v2.py'))
verifier = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(verifier)


def sha_file(path):
    with open(path, 'rb') as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def refuse(message):
    print(f'REFUSED: {message}', file=sys.stderr)
    sys.exit(2)


def main(argv):
    if len(argv) != 6:
        print('usage: G1_FREEZE.py MANIFEST PACKAGE_DIR VERIFICATION_RECORD GOVERNANCE_LOG OUTDIR', file=sys.stderr)
        return 3
    manifest, package, record_path, log_path, outdir = argv[1:]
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
    if record.get('verifier_sha256') != sha_file(verifier.__file__):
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
        with open(os.path.join(partial, verifier.MANIFEST_NAME), 'wb') as handle:
            handle.write(manifest_bytes)
        if hashlib.sha256(manifest_bytes).hexdigest() != manifest_sha:
            raise RuntimeError('manifest bytes changed while being copied')
        freeze = {'freeze_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                  'status': ('FREEZE PRODUCED. Human approvals, signatures and the G2 authorisation are recorded '
                             'separately and are not implied by this file.'),
                  'manifest_name': verifier.MANIFEST_NAME,
                  'manifest_sha256': manifest_sha,
                  'package_dir': record['package_dir'],
                  'expected_count': verifier.EXPECTED_COUNT,
                  'files': hashes,
                  'verification_record_sha256': sha_file(record_path),
                  'verifier_sha256': sha_file(verifier.__file__),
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
