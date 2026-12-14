# PACKAGE VALIDATION REPORT, VERSION 1: DEV_RUNNER_PACKAGE_v1 (runtime, development classes only)

Scope. Validation of the package's constants, lookup tables and verification records against the held-out verification functions. Development classes only. The held-out module was not imported; its functions were extracted from source by syntax tree and executed in an isolated namespace on development inputs. No held-out data were read. No zeros were computed for the development population beyond the three test classes. The package was not modified.

Artefacts: PACKAGE_VALIDATION_v1.py (SHA-256 daff0e5842d441318d5c73ba4771d78a20f734ecedf7758cd7a25c9345d12cd2); PACKAGE_VALIDATION_v1_RESULTS.json (SHA-256 d9d129f970154a8fa9d38f40572ac7dcecf49bf7ff18429a5f32a3fc0b28a7d0); held-out source SHA-256 6a3f5bcfaec0b9d339ec8ae200af54ec322ffe94d0fdcfde08f29f3b3ee97fc9; package archive /home/claude/handoff/DEV_RUNNER_PACKAGE_v1.tar.gz (SHA-256 ead242653cf0e55d8b50850b1f02d28bd602d6b8f87ef625ef9a2eacc1510e5d).

## Results
1. Numerical constants: STEPS, PHASE_LIMIT, COUNT_TOL, BOTTOM, SIGMA, DIST_MIN, CAND, SEARCH_TOP, USE_TOP, LOWEST_MIN all equal to the held-out values.
2. Lookup tables: DL for primes 3, 5, 7, 11 and 13, and ORD, identical to the held-out tables.
3. Verification records: identical for conductor 3 (class 3|1), conductor 35 (class 35|1.1) and conductor 105 (class 105|1.1.1), including status VERIFIED, H_eff, counts, phases, step attempts and reasons. Held-out and package code run on the same inputs.
4. Syntax-tree check (earlier): the four copied functions are identical to the held-out source.
5. Changes to the package relative to the held-out pipeline: paths are relative, and an import os line was added to the zero routine. Neither changes any numerical operation.

## Held-out top-level statements not executed
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))) and os.chdir(ROOT). These set the working directory. None of the verification functions read files, so the omitted statements do not affect the records above. Importing the held-out module therefore changes the working directory of the process, which is a further reason never to import it into any development process.

## What this validates and what it does not
Validates: the package reproduces the held-out verification logic, constants and tables on the tested development classes.
Does not validate: correctness of the zero computation against an independent method; the verification procedure's adequacy; behaviour on the full development pool. Three classes are a sample, not a proof.

## Status
Package passes its runtime validation on the tested classes. Execution on the 247-class population is awaiting authorisation. Predictions not generated. Comparison statistics deferred. Calibration not started. Held-out locked.
