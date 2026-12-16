# Running the two deferred development classes locally

Status: 245 of 247 development classes have records (234 VERIFIED, 11 NOT VERIFIED). The two pending classes,
`1155|1.1.3.5` (frozen-list position 31) and `1155|1.1.4.9` (position 44), exceeded a 290-295 s call limit
on a single-core sandbox (3 attempts and 2 attempts respectively). No record was written for either. They are pending, not failed.

This runbook uses only the unchanged sequential runner from DEV_RUNNER_PACKAGE_v1. It changes no verification logic.

## 1. Check the package identifiers (should match DEV_ZERO_AUTHORISATION_SCOPE_v3)

    sha256sum DEV_RUNNER_PACKAGE_v1.tar.gz
    tar xzf DEV_RUNNER_PACKAGE_v1.tar.gz && cd DEV_RUNNER_PACKAGE_v1
    sha256sum MANIFEST_v1.json dev_verify_run.py zeros_v2.py stage5_code.py DEVELOPMENT_CALIBRATION_CLASS_LIST.csv

Expected SHA-256 prefixes, in that order: ead242653cf0e55d, 6e7954aa6427a0a6, b5d53c15ec9fefdb, b59851a279cef9b2, 9d4bb7eb7d657b10, f5ec041d392008fe.

## 2. Install the 245 existing records

    rm -rf records && mkdir records
    mkdir -p /tmp/cp09 && tar xzf RECORDS_DEV_ZERO_SANDBOX_CHECKPOINT_09.tar.gz -C /tmp/cp09
    cp /tmp/cp09/records/*.json records/
    (cd /tmp/cp09 && sha256sum -c RECORDS_SHA256.txt | grep -vc ': OK$')   # expect 0 non-OK lines

Checkpoint 09 archive SHA-256: 2180fe6d9b9c5e9429a9716aa896ce588f9b12a231ba24a3b6acfec685dfb913

If you have your own original records for positions 20-29, compare them with the regenerated ones in this checkpoint
before relying on either set (positions 20-29 were regenerated in the sandbox; yours stay canonical).

## 3. Run the pending classes (no time limit locally)

    python3 dev_verify_run.py 100000 > run_deferred.log 2>&1; echo "exit=$?"
    tail -n 5 run_deferred.log

The runner processes pending classes in frozen-list order, so it will run position 31, then position 44. Each record is written
only when its class finishes. Expect "this call: processed 2, skipped 245; total records 247 of 247".

## 4. Afterwards

    python3 summarise_records.py
    ls records | wc -l          # expect 247

Then run your v3 consistency check (the contiguous-prefix check should now pass). Do not reclassify or edit any record. Preserve
every NOT VERIFIED record and its original diagnostic.

Note: records produced by the sequential runner carry an `elapsed_s` field that is cumulative within a call. Positions 1-19 and 30 come from the
sequential runner; positions 32 onward in this checkpoint came from `dev_parallel.work`, so they lack `elapsed_s`.
