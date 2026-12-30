# CS-NRRM Validator v2.2 — Targeted Issue Reproduction Report (Publication Version)

**Date:** 2026-12-30 (KST)  
**Developer/founder:** Changhun Shin  
**Reviewer:** ChatGPT (AI-assisted technical reproduction; not independent human certification)  
**Reviewed revision:** 88b612aa54b2b662bbea68ba9f9368eb63a51c73  
**Source:** https://github.com/changhunshin-csnrrm/cs-nrrm/tree/88b612aa54b2b662bbea68ba9f9368eb63a51c73/validator/v2.2  
**Purpose:** Reproduce the concrete findings from the December 30 multi-AI review without modifying the existing release.  
**Relationship and disclosure:** This is the public-facing version of the follow-up ChatGPT execution described in the [companion synthesis report](CS-NRRM_Validator_v2.2_Public_Review_Synthesis_2026-12-30.md). ChatGPT also performed an earlier technical review in another session and consolidated the AI reports. The targeted tests were actually executed by ChatGPT in a separate local working copy. This is not independent human expert review, third-party certification, or clinical validation. The original execution evidence is preserved below; publication follow-up tests are labeled separately.

**Known issues remain unresolved in v2.2.** The malformed-CSV and hard-link output defects warrant particular attention because malformed data may be silently accepted or input data may be lost. These are prioritization judgments, not formal severity scores; the hard-link case requires a specific local filesystem setup. Use a disposable working copy, trusted well-formed inputs and a fresh, distinct output path. Do not treat this report as an assurance of production readiness. A structural PASS cannot establish factual correctness, source authenticity, completeness of the original archive or clinical validity.

## 1. Execution and preservation

The reviewer fetched all ten top-level files in the Validator directory through GitHub's file API at the pinned revision, preserving bytes via base64 transfer. Every Git blob object hash matched the hash returned by GitHub. The local workspace was not a Git checkout. Python 3.12.16, Linux-6.18.64-x86_64-with-glibc2.41.

Original SHA-256 values were calculated before execution and checked again after execution. All ten matched. Only separate evidence files and disposable synthetic fixtures were modified. Intentional test mutants were created in separate temporary directories. No GitHub file was edited, committed or pushed. The public CSV file was read only; hard-link/overwrite tests used only disposable synthetic files.

### Baseline (direct execution in this session)

| Operation | Exit code | Observed result |
|---|---:|---|
| Documented unittest command | 0 | 39/39 passed |
| Documented mutation script | 0 | 30/30 killed; 0 survived; 0 skipped |
| Representative CSV with expected count 585 | 0 | 585 rows; 0 reported structural issues |
| Parsed JSON versus checked-in reference | — | All fields equal except runtime |
| Targeted reproduction script | 0 | 15 probes completed; status classifications below |
| Post-execution SHA-256 check | 0 | 10/10 original files unchanged |

The mutation result applies only to the existing predefined mutation set. Targeted probe exit code 0 means the diagnostic script finished, not that the software passed every safety expectation.

## 2. Targeted findings

| ID | Status | Observation | Recommended disposition |
|---|---|---|---|
| P01 | Reproduced defect — high | Unterminated quoted field, followed by extra content, passed validate() with zero issues and count 1; strict CSV parser raised unexpected end of data. Valid control also passed. | Add strict parsing and regression test. |
| P02 | Reproduced defect — high | Same output path was blocked (exit 2); distinct hard-link path pointed to same inode, CLI returned 0 and disposable input became JSON. | Strengthen same-file checks and safe output creation; regression test. |
| P03 | Observed behavior | Existing separate output file overwritten without warning (exit 0). | Decide explicit overwrite policy; distinguish documented behavior from bug. |
| P04 | Reproduced operational defect | Missing output directory caused FileNotFoundError and exit 1; invalid date also returned exit 1. | Normalize I/O diagnostics and distinguish operational/validation exits. |
| P05 | Reproduced configuration defect | Empty max-date silently resulted in cutoff null and exit 0. Valid explicit cutoff rejected later observation, exit 1. | Reject explicitly provided empty date; test. |
| P06 | Scope limitation | 200 of 585 synthetic records removed then renumbered: 385 rows passed without expected-count; fixed expected count 585 reported unexpected_record_count. Replacing one record by duplicate of another and renumbering passed with 585 rows even with expected count. | Internal consistency cannot establish archive completeness; stable trusted identity/manifest would be separate scope. |
| P07 | Scope limitation | Arbitrary nonempty metadata, zero-width space, NUL and formula-looking text passed; whitespace-only value failed. Spreadsheet execution not tested. | Define optional metadata/control-character policies; source authenticity is beyond field-presence check. |
| P08 | Definition note | Exact midnight observation followed by same-day unknown time counted as one ambiguous adjacent pair, no issue. Strict reverse order cannot occur in that particular pair. | Clarify overlap-based ambiguity metric, not an algorithmic ordering error under the present definition. |
| P09 | Reproduced test-entry defect | Direct audit_new_tests.py execution ran 4 tests, module invocation ran all 13; both exit 0. | Move unittest.main() to end; documented command currently runs correctly. |
| P10 | Documentation note | Linux low-year regression test passed; docstring still says expected failure on glibc/Linux. | Update stale wording. |
| P11 | Reproduced test gap | Temporary mutant disabled CLI cutoff forwarding; all 39 tests passed, and explicitly supplied cutoff no longer rejected a later observation. Original unmodified code correctly rejected it in P05. | Add CLI integration regression test; not an existing failure of cutoff forwarding. |
| P12 | Reproduced runner design gap | Temporary runner with only known surviving cutoff mutation returned 0 despite 1 survivor and 0% score. Only the temporary mutation list was changed, not runner exit logic. | Distinguish mutation failures, define nonzero status for survivors/skips as appropriate for CI. Existing 30-mutant result remains valid within its set. |
| P13 | Observed behavior | All-pairs loop matched expected quadratic pair counts. Local homogeneous synthetic runs: 500 / 1000 / 2000 / 4000 rows took 0.0367 / 0.1395 / 0.5596 / 1.9548 s. | Optimize only after benchmark and equivalence tests; one run is not production performance evidence. |
| P14 | Reproduced operational defect under forced encoding | With PYTHONIOENCODING=cp1252 and non-ASCII output filename, JSON was written but printing saved path raised UnicodeEncodeError; exit 1. | Make CLI output robust across console encodings. This does not establish all Windows terminals fail. |
| P15 | Scope limitation | Synthetic date 3025 accepted without optional cutoff; with explicitly supplied cutoff rejected. | Document optional date-bound enforcement; future-date rejection is not part of validation when cutoff omitted. |

Classification: 8 reproduced defects/test/operational gaps, 3 scope limitations, 2 definition/documentation notes, 2 observed behaviors. This is not a count of eight defects in the chronological algorithm. The two high-priority confirmed robustness defects are P01 and P02. Existing baseline test results were not invalidated. No core temporal-logic failure was demonstrated by these targeted probes, but the probe suite primarily exercised robustness, file behavior and test infrastructure; it did not comprehensively test the chronological algorithm.

### 2.1 Publication follow-up: expanded P01 and Python-dependent P07

After the separate Claude and Grok publication reviews, the reviewer executed a focused supplement on the same verified source:

| Check | Linux Python 3.12.16 | Linux Python 3.13.5 |
|---|---|---|
| Unmodified public CSV using strict parser | 585 records | 585 records |
| Unmodified public CSV with Validator, expected count 585 | 0 issues | 0 issues |
| Disposable synthetic CSV with unterminated last-field quote and 100 appended CSV-looking lines (685 physical data lines) | 585 parsed records, 0 issues | 585 parsed records, 0 issues |
| Strict parser on malformed synthetic input | unexpected end of data | unexpected end of data |
| NUL in synthetic note | 0 issues | 0 issues |

P01 shows that malformed quoting can cause additional physical lines to be absorbed into the last field even when `--expected-count 585` is used (the local follow-up exercised the equivalent `expected_count=585` validation argument). These are synthetically appended lines, not 100 records discovered missing from the public data. The existing public CSV was strictly parseable and the baseline remains 585/0. P01 was not fixed.

P07 is environment-dependent. The subsequent Claude review reported CSV parse rejection for NUL on Python 3.10; Python 3.10 was not installed locally and that result was not independently reproduced in this publication follow-up. The direct results above establish acceptance only on the two tested versions, not all supported Python versions. The document originally described Python 3.9+; behavior outside the tested versions must not be generalized. See Section 9 for the actual supplementary code and raw logs.

### 2.2 Prior findings and different mutation sets

Several observations are re-reproductions, not wholly new discoveries: P07 (metadata/control characters), P09 (direct audit entry point), P10 (stale Linux note), and P13 (quadratic scaling) were previously addressed in the [November 24 Claude review](https://github.com/changhunshin-csnrrm/cs-nrrm/blob/88b612aa54b2b662bbea68ba9f9368eb63a51c73/validator/v2.2/external-reviews/claude-2026-11-24/claude-review-original.txt). The [December 14 external-review summary](https://github.com/changhunshin-csnrrm/cs-nrrm/blob/88b612aa54b2b662bbea68ba9f9368eb63a51c73/validator/v2.2/external-reviews/README.md) documents contributor @nootxlm's reported overlapping observations (P07, P08, P13), distinct from the separate December 11–12 CSV check.

The [November 24 review README](https://github.com/changhunshin-csnrrm/cs-nrrm/blob/88b612aa54b2b662bbea68ba9f9368eb63a51c73/validator/v2.2/external-reviews/claude-2026-11-24/README.md) records a separate 32-mutation set: 10/32 killed using the existing 39 tests, 26/32 with the additional 16 proposed tests. These historical experiments were not re-executed in this targeted session; the archived Windows logs and document were read during publication preparation. The 30/30 baseline in Section 1 refers only to the predefined mutation set. A nonzero child exit counts as killed; the mutation results are neither exhaustive coverage nor a proof of correctness.

A subsequent Claude session reported re-execution of 15/15 probe classifications and a 3,000-case temporal comparison without mismatch. This is an AI-reported result with no standalone follow-up logs attached to this publication; it is not counted as another independent human review.

## 3. Recommended next step (implementation changes not performed)

Preserve v2.2 unchanged. For the next approved candidate version, first fix strict CSV parsing and input/output file safety, then the empty cutoff, CLI I/O and test-entry issues. Encode the reproduced failures as regression tests before making changes and rerun the published test suite, original mutation suite, public CSV and additional synthetic tests. Treat archive completeness, provenance authentication, scalability and ambiguity metrics as separately scoped design decisions. No patch or new release was created. The existing README documents an output filename identical to the published reference JSON; in a writable copy, that command may replace the reference artifact. The replay below deliberately uses a new output under a detached, disposable working directory, and P03 confirms the separate-output overwrite behavior. Never use an input alias, hard link or valuable existing file as the output.

## 4. Scope and limitations

All findings concern the pinned public software and synthetic test inputs. The original private archive, ground truth, clinical claims, all platform variants, competitive superiority and formal third-party certification were not evaluated. Timings are not a rigorous benchmark. The additional 843-case and 5,000-case experiments of the prior AI reviews were not re-executed in this targeted session. This report contains actual execution logs and reproduction source; no missing logs have been reconstructed.


## 5. Exact replay instructions

**Safety:** Use a new disposable copy of the pinned revision. Do not run historical capture scripts with absolute paths or destructive directory-cleanup commands unmodified. The script below intentionally overwrites only synthetic temporary files to demonstrate the defects, and creates temporary mutant copies. Never run against original or private records. Save the reproduction script below as `evidence/reproduce_findings.py` under `validator/v2.2`. Use a new output directory with no valuable files; do not use a path from a previous execution.

```bash
cd validator/v2.2
mkdir -p evidence
python -m unittest -v test_validate_csnrrm_v2_2 test_v2_1_mutation_gaps audit_new_tests audit_bug_repro
python mutate_v2_2_with_gaps.py
python validate_csnrrm_v2_2.py representative_observation_sample.csv --expected-count 585 --output evidence/reproduced_result.json
python evidence/reproduce_findings.py
```

## 6. Source file integrity


### Before execution — SHA-256 manifest

SHA-256: `6883df38bf45c41ee634bc9fb33a36587a04b10eb30f622d74786bd6d3f25ebd` (909 bytes).

```text
148bf25d77b83c8c9d5cdaa0cced12a0f4e75eb1ddcfbd0632454ec82f536363  audit_bug_repro.py
7540a607f86b876338312fdcb19fd5bf1cb264352e661b75949cabff3d941229  audit_new_tests.py
d61187260b0397fbea99d0df72bda8485a16683fb07b6df238851b6fe69abf5d  mutate_v2_2_with_gaps.py
1e49fbd8039711c5e4d86be406cdddeec08f3f5aba5b8b1a24c4aea5fe4442d2  test_v2_1_mutation_gaps.py
61b2e4ef97b31133dfd5e0e3875b068819712d25cf906b53fc440784c06de5b3  test_validate_csnrrm_v2_2.py
d5f79ffbbfc648e1c1b8f3e8eda95b88290e68600edc7ccf1604eb71364b2e5d  validate_csnrrm_v2_2.py
745beb502ee5ed4641ce1b4226315b45973effec304ba965e9513ad7292dfa13  representative_observation_sample.csv
b5417f43472a65e6a931edbdd5ad4cc11ce531c2a313a6e5acda415d0f295224  validation_result_v2_2.json
087eb27ead184b23de8193a079ba500e780ab7dab43d1deae92047da24812ff5  Final_Technical_Audit_v2.2.md
552253892c25f7dfbc98a04742ee65e8a7d0315d543dd6878e0e84758c619ba1  README.md
```

### After execution — integrity verification

SHA-256: `ef5b7db4432152f55c133d2dc39dc84950deee48d114067e35e704bd0e4821c3` (289 bytes).

```text
audit_bug_repro.py: OK
audit_new_tests.py: OK
mutate_v2_2_with_gaps.py: OK
test_v2_1_mutation_gaps.py: OK
test_validate_csnrrm_v2_2.py: OK
validate_csnrrm_v2_2.py: OK
representative_observation_sample.csv: OK
validation_result_v2_2.json: OK
Final_Technical_Audit_v2.2.md: OK
README.md: OK
```

## 7. Actual execution logs and JSON

### Automated unit tests

SHA-256: `baf3b75325464c8001ad29916d9f991fa49ddf4ddacd14650f73b58b2556f6b2` (4173 bytes).

```text
test_adjacent_inversion (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_adjacent_inversion) ... ok
test_bad_dates (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_bad_dates) ... ok
test_cli (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_cli) ... ok
test_confidence (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_confidence) ... ok
test_count (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_count) ... ok
test_counts_unknown (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_counts_unknown) ... ok
test_duplicate (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_duplicate) ... ok
test_empty (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_empty) ... ok
test_id_sequence (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_id_sequence) ... ok
test_invalid_encoding (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_invalid_encoding) ... ok
test_max_date (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_max_date) ... ok
test_midnight_overlap_both_directions (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_midnight_overlap_both_directions) ... ok
test_missing_field (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_missing_field) ... ok
test_next_link (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_next_link) ... ok
test_nonadjacent_inversion (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_nonadjacent_inversion) ... ok
test_nonadjacent_witness_when_adjacent_is_peak (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_nonadjacent_witness_when_adjacent_is_peak) ... ok
test_previous_link (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_previous_link) ... ok
test_region_whitespace (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_region_whitespace) ... ok
test_schema (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_schema) ... ok
test_sequence_order (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_sequence_order) ... ok
test_ties (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_ties) ... ok
test_valid_and_hashes (test_validate_csnrrm_v2_2.ValidatorV21Tests.test_valid_and_hashes) ... ok
test_equal_latest_start_keeps_first_witness (test_v2_1_mutation_gaps.MutationGapTests.test_equal_latest_start_keeps_first_witness) ... ok
test_nonadjacent_equal_boundary_is_not_inversion (test_v2_1_mutation_gaps.MutationGapTests.test_nonadjacent_equal_boundary_is_not_inversion) ... ok
test_unsupported_year_boundaries (test_v2_1_mutation_gaps.MutationGapTests.test_unsupported_year_boundaries) ... ok
test_bom_input_accepted (audit_new_tests.GapClosers.test_bom_input_accepted) ... ok
test_cli_argument_guards (audit_new_tests.GapClosers.test_cli_argument_guards) ... ok
test_day_interval_does_not_reach_next_midnight (audit_new_tests.GapClosers.test_day_interval_does_not_reach_next_midnight) ... ok
test_input_regex_strictness (audit_new_tests.GapClosers.test_input_regex_strictness) ... ok
test_invalid_timestamp_reported_through_validate (audit_new_tests.GapClosers.test_invalid_timestamp_reported_through_validate) ... ok
test_lowercase_unknown_region_counted (audit_new_tests.GapClosers.test_lowercase_unknown_region_counted) ... ok
test_max_date_boundaries (audit_new_tests.GapClosers.test_max_date_boundaries) ... ok
test_oversize_field_reports_csv_parse_error (audit_new_tests.GapClosers.test_oversize_field_reports_csv_parse_error) ... ok
test_whitespace_only_field_is_missing (audit_new_tests.GapClosers.test_whitespace_only_field_is_missing) ... ok
test_nonadjacent_exact_tie_counted_globally_only (audit_new_tests.TieSite2.test_nonadjacent_exact_tie_counted_globally_only) ... ok
test_point_vs_containing_day_is_overlap_not_exact_tie (audit_new_tests.TieSite2.test_point_vs_containing_day_is_overlap_not_exact_tie) ... ok
test_two_identical_imprecise_intervals_are_not_exact_ties (audit_new_tests.TieSite2.test_two_identical_imprecise_intervals_are_not_exact_ties) ... ok
test_year_zero_and_9999_report_validator_message (audit_new_tests.YearBoundaryMessage.test_year_zero_and_9999_report_validator_message) ... ok
test_documented_range_includes_0001_to_0999 (audit_bug_repro.YearBelow1000.test_documented_range_includes_0001_to_0999) ... ok

----------------------------------------------------------------------
Ran 39 tests in 0.540s

OK
```

### Predefined mutation tests

SHA-256: `0fd43d78282b7780179b9d2fb238a1b6fd15d9663ad7d07fc373b0bee27a8093` (1127 bytes).

```text
Baseline: PASS
KILLED   adjacent inversion > to >=
KILLED   adjacent overlap inclusive to strict
KILLED   nonadjacent > to >=
KILLED   nonadjacent candidate > to >=
KILLED   global overlap inclusive to strict
KILLED   drop previous_link check
KILLED   drop next_link check
KILLED   drop sequence_order check
KILLED   drop id_sequence check
KILLED   drop duplicate_id check
KILLED   drop schema check
KILLED   drop max_date after check
KILLED   drop max_date interval straddle
KILLED   drop missing_or_extra_field
KILLED   confidence set add unknown
KILLED   year range 1..9998 to 0..9999
KILLED   year-only requires unknown drop
KILLED   unknown_region case insensitive to sensitive
KILLED   tie both sites to starts equal
KILLED   drop empty_dataset
KILLED   drop expected_count
KILLED   drop confidence tally
KILLED   drop year_only tally
KILLED   drop unknown_time tally
KILLED   replace csv sha256
KILLED   replace validator sha256
KILLED   drop ambiguous append
KILLED   drop exact ties count
KILLED   drop whitespace region check
KILLED   drop invalid encoding issue

mutants=30 killed=30 survived=0 skipped=0 score=100%
```

### CSV validation

SHA-256: `a7beadaa472d9a5cf76556a406a060d77cd39d3368703d4e57ac0c20d59498cc` (459 bytes).

```text
{
  "record_count": 585,
  "counts": {
    "confidence_high": 503,
    "confidence_low": 34,
    "confidence_medium": 48,
    "identical_timestamp_adjacent_pairs": 2,
    "identical_timestamp_all_record_pairs": 3,
    "overlapping_all_record_pairs_including_ties": 432,
    "temporally_ambiguous_adjacent_pairs": 34,
    "unknown_region": 49,
    "unknown_time": 36,
    "year_only_date": 34
  },
  "issue_counts": {}
}
Saved: evidence/reproduced_result.json
```

### Complete reproduced JSON

SHA-256: `64819bf7e16ff9db6c48f50188d36788e33ddfd3a543a9d87bfe23b46b5beca2` (4757 bytes).

```json
{
  "validator_version": "2.2.0",
  "source_file": "representative_observation_sample.csv",
  "sha256": "745beb502ee5ed4641ce1b4226315b45973effec304ba965e9513ad7292dfa13",
  "validator_sha256": "d5f79ffbbfc648e1c1b8f3e8eda95b88290e68600edc7ccf1604eb71364b2e5d",
  "runtime": {
    "python": "3.12.16",
    "platform": "Linux-6.18.64-x86_64-with-glibc2.41"
  },
  "validation_parameters": {
    "expected_count": 585,
    "max_date": null
  },
  "record_count": 585,
  "columns": [
    "observation_id",
    "observation_date",
    "observation_time",
    "sequence_order",
    "anatomical_region",
    "previous_observation_id",
    "next_observation_id",
    "source_type",
    "confidence_level",
    "observation_scope_note"
  ],
  "counts": {
    "confidence_high": 503,
    "confidence_low": 34,
    "confidence_medium": 48,
    "identical_timestamp_adjacent_pairs": 2,
    "identical_timestamp_all_record_pairs": 3,
    "overlapping_all_record_pairs_including_ties": 432,
    "temporally_ambiguous_adjacent_pairs": 34,
    "unknown_region": 49,
    "unknown_time": 36,
    "year_only_date": 34
  },
  "temporally_ambiguous_adjacent_pairs": [
    {
      "previous_id": "CSNRRM-OBS-0001",
      "current_id": "CSNRRM-OBS-0002"
    },
    {
      "previous_id": "CSNRRM-OBS-0002",
      "current_id": "CSNRRM-OBS-0003"
    },
    {
      "previous_id": "CSNRRM-OBS-0003",
      "current_id": "CSNRRM-OBS-0004"
    },
    {
      "previous_id": "CSNRRM-OBS-0004",
      "current_id": "CSNRRM-OBS-0005"
    },
    {
      "previous_id": "CSNRRM-OBS-0006",
      "current_id": "CSNRRM-OBS-0007"
    },
    {
      "previous_id": "CSNRRM-OBS-0007",
      "current_id": "CSNRRM-OBS-0008"
    },
    {
      "previous_id": "CSNRRM-OBS-0008",
      "current_id": "CSNRRM-OBS-0009"
    },
    {
      "previous_id": "CSNRRM-OBS-0009",
      "current_id": "CSNRRM-OBS-0010"
    },
    {
      "previous_id": "CSNRRM-OBS-0010",
      "current_id": "CSNRRM-OBS-0011"
    },
    {
      "previous_id": "CSNRRM-OBS-0011",
      "current_id": "CSNRRM-OBS-0012"
    },
    {
      "previous_id": "CSNRRM-OBS-0012",
      "current_id": "CSNRRM-OBS-0013"
    },
    {
      "previous_id": "CSNRRM-OBS-0013",
      "current_id": "CSNRRM-OBS-0014"
    },
    {
      "previous_id": "CSNRRM-OBS-0014",
      "current_id": "CSNRRM-OBS-0015"
    },
    {
      "previous_id": "CSNRRM-OBS-0015",
      "current_id": "CSNRRM-OBS-0016"
    },
    {
      "previous_id": "CSNRRM-OBS-0016",
      "current_id": "CSNRRM-OBS-0017"
    },
    {
      "previous_id": "CSNRRM-OBS-0017",
      "current_id": "CSNRRM-OBS-0018"
    },
    {
      "previous_id": "CSNRRM-OBS-0018",
      "current_id": "CSNRRM-OBS-0019"
    },
    {
      "previous_id": "CSNRRM-OBS-0019",
      "current_id": "CSNRRM-OBS-0020"
    },
    {
      "previous_id": "CSNRRM-OBS-0020",
      "current_id": "CSNRRM-OBS-0021"
    },
    {
      "previous_id": "CSNRRM-OBS-0021",
      "current_id": "CSNRRM-OBS-0022"
    },
    {
      "previous_id": "CSNRRM-OBS-0022",
      "current_id": "CSNRRM-OBS-0023"
    },
    {
      "previous_id": "CSNRRM-OBS-0023",
      "current_id": "CSNRRM-OBS-0024"
    },
    {
      "previous_id": "CSNRRM-OBS-0024",
      "current_id": "CSNRRM-OBS-0025"
    },
    {
      "previous_id": "CSNRRM-OBS-0025",
      "current_id": "CSNRRM-OBS-0026"
    },
    {
      "previous_id": "CSNRRM-OBS-0026",
      "current_id": "CSNRRM-OBS-0027"
    },
    {
      "previous_id": "CSNRRM-OBS-0027",
      "current_id": "CSNRRM-OBS-0028"
    },
    {
      "previous_id": "CSNRRM-OBS-0028",
      "current_id": "CSNRRM-OBS-0029"
    },
    {
      "previous_id": "CSNRRM-OBS-0029",
      "current_id": "CSNRRM-OBS-0030"
    },
    {
      "previous_id": "CSNRRM-OBS-0030",
      "current_id": "CSNRRM-OBS-0031"
    },
    {
      "previous_id": "CSNRRM-OBS-0031",
      "current_id": "CSNRRM-OBS-0032"
    },
    {
      "previous_id": "CSNRRM-OBS-0032",
      "current_id": "CSNRRM-OBS-0033"
    },
    {
      "previous_id": "CSNRRM-OBS-0033",
      "current_id": "CSNRRM-OBS-0034"
    },
    {
      "previous_id": "CSNRRM-OBS-0549",
      "current_id": "CSNRRM-OBS-0550"
    },
    {
      "previous_id": "CSNRRM-OBS-0555",
      "current_id": "CSNRRM-OBS-0556"
    }
  ],
  "identical_timestamp_adjacent_pairs": [
    {
      "previous_id": "CSNRRM-OBS-0393",
      "current_id": "CSNRRM-OBS-0394"
    },
    {
      "previous_id": "CSNRRM-OBS-0394",
      "current_id": "CSNRRM-OBS-0395"
    }
  ],
  "issue_counts": {},
  "issues": [],
  "interpretation": "Structural checks on this public CSV only. Row-derived IDs and links do not prove continuity in the private archive. Interval overlap is not an ordering error. No private-original, clinical, or ground-truth verification."
}
```

### Targeted probes — raw stdout

SHA-256: `666af1e6dcdc3504fdbadfb1238311e6bc35ec04901e9134271e52b36865e021` (4217 bytes).

```text
ENV 3.12.16 Linux-6.18.64-x86_64-with-glibc2.41
{"name": "P01 malformed CSV false pass", "status": "REPRODUCED", "observed": {"valid_issues": {}, "malformed_issues": {}, "strict_parser": "unexpected end of data", "parsed_record_count": 1}}
{"name": "P02 hardlink defeats input-output protection", "status": "REPRODUCED", "observed": {"same_path_exit": 2, "same_path_preserved": true, "same_inode": true, "hardlink_exit": 0, "disposable_input_replaced_by_JSON": true}}
{"name": "P03 existing separate output overwritten", "status": "OBSERVED_BEHAVIOR", "observed": {"exit": 0, "sentinel_preserved": false}}
{"name": "P04 I/O failure and structural failure share exit code", "status": "REPRODUCED", "observed": {"missing_output_parent_exit": 1, "exception": "FileNotFoundError: [Errno 2] No such file or directory: '/tmp/csnrrm-issue-probes-2zgiiu_k/missing-parent/out.json'", "structural_error_exit": 1, "structural_issues": {"invalid_timestamp": 1}}}
{"name": "P05 empty max-date silently bypasses cutoff", "status": "REPRODUCED", "observed": {"empty_exit": 0, "empty_cutoff": null, "empty_issues": {}, "explicit_cutoff_exit": 1, "explicit_issues": {"date_after_max_date": 1}}}
{"name": "P06 omission/reindex and same-count replacement", "status": "SCOPE_LIMITATION", "observed": {"original_rows": 585, "reduced_rows": 385, "no_expected_count_issues": {}, "expected_count_585_issues": {"unexpected_record_count": 1}, "same_count_delete_and_duplicate_issues": {}}}
{"name": "P07 arbitrary provenance and special characters", "status": "SCOPE_LIMITATION", "observed": {"arbitrary_issues": {}, "whitespace_only_issues": {"missing_or_extra_field": 1}, "zero_width_issues": {}, "NUL_issues": {}, "formula_string_issues": {}, "spreadsheet_not_executed": true}}
{"name": "P08 overlap without possible strict inversion", "status": "DEFINITION_NOTE", "observed": {"ambiguous_adjacent_pairs": 1, "issues": [], "interpretation": "closed intervals overlap; a later same-day time cannot strictly precede midnight"}}
{"name": "P09 direct audit execution omits tests", "status": "REPRODUCED", "observed": {"direct_tests": 4, "module_tests": 13, "direct_exit": 0, "module_exit": 0}}
{"name": "P10 stale Linux failure docstring", "status": "DOCUMENTATION_NOTE", "observed": {"tests": 1, "exit": 0, "docstring": "\"\"\"Reproduces platform-dependent bug (expected to FAIL on glibc/Linux). Run: python -m unittest -v audit_bug_repro\"\"\""}}
{"name": "P11 cutoff forwarding mutant survives published suite", "status": "REPRODUCED", "observed": {"mutated_tests_run": 39, "mutated_suite_exit": 0, "actual_cutoff_bypass_exit": 0, "actual_cutoff_bypass_issues": {}, "note": "only disposable mutant changed; unmodified implementation passes cutoff correctly"}}
{"name": "P12 mutation runner exits successfully despite survivor", "status": "REPRODUCED", "observed": {"isolated_runner_exit": 0, "summary": "Baseline: PASS\nSURVIVED drop CLI cutoff forwarding\n\nmutants=1 killed=0 survived=1 skipped=0 score=0%", "note": "modified only the mutation list in a temporary runner copy, not its exit logic"}}
{"name": "P13 quadratic all-pairs scaling", "status": "OBSERVED_BEHAVIOR", "observed": {"timings": [{"records": 500, "seconds": 0.0367, "overlap_count": 124750, "expected_pairs": 124750}, {"records": 1000, "seconds": 0.1395, "overlap_count": 499500, "expected_pairs": 499500}, {"records": 2000, "seconds": 0.5596, "overlap_count": 1999000, "expected_pairs": 1999000}, {"records": 4000, "seconds": 1.9548, "overlap_count": 7998000, "expected_pairs": 7998000}], "note": "one local run, homogeneous synthetic timestamps; no production benchmark"}}
{"name": "P14 console encoding error after JSON saved", "status": "REPRODUCED", "observed": {"forced_console_encoding": "cp1252", "exit": 1, "result_written": true, "exception": "UnicodeEncodeError: 'charmap' codec can't encode characters in position 34-37: character maps to <undefined>"}}
{"name": "P15 future dates accepted without optional cutoff", "status": "SCOPE_LIMITATION", "observed": {"no_cutoff_issues": {}, "explicit_cutoff_issues": {"date_after_max_date": 1}}}
SUMMARY {"DEFINITION_NOTE": 1, "DOCUMENTATION_NOTE": 1, "OBSERVED_BEHAVIOR": 2, "REPRODUCED": 8, "SCOPE_LIMITATION": 3}
```

### Targeted probes — structured results

SHA-256: `70e8d795e070d19019443645e69c87f17a2c696c5ba08dd79312eb9b74c0620d` (5089 bytes).

```json
[
  {
    "name": "P01 malformed CSV false pass",
    "status": "REPRODUCED",
    "observed": {
      "valid_issues": {},
      "malformed_issues": {},
      "strict_parser": "unexpected end of data",
      "parsed_record_count": 1
    }
  },
  {
    "name": "P02 hardlink defeats input-output protection",
    "status": "REPRODUCED",
    "observed": {
      "same_path_exit": 2,
      "same_path_preserved": true,
      "same_inode": true,
      "hardlink_exit": 0,
      "disposable_input_replaced_by_JSON": true
    }
  },
  {
    "name": "P03 existing separate output overwritten",
    "status": "OBSERVED_BEHAVIOR",
    "observed": {
      "exit": 0,
      "sentinel_preserved": false
    }
  },
  {
    "name": "P04 I/O failure and structural failure share exit code",
    "status": "REPRODUCED",
    "observed": {
      "missing_output_parent_exit": 1,
      "exception": "FileNotFoundError: [Errno 2] No such file or directory: '/tmp/csnrrm-issue-probes-2zgiiu_k/missing-parent/out.json'",
      "structural_error_exit": 1,
      "structural_issues": {
        "invalid_timestamp": 1
      }
    }
  },
  {
    "name": "P05 empty max-date silently bypasses cutoff",
    "status": "REPRODUCED",
    "observed": {
      "empty_exit": 0,
      "empty_cutoff": null,
      "empty_issues": {},
      "explicit_cutoff_exit": 1,
      "explicit_issues": {
        "date_after_max_date": 1
      }
    }
  },
  {
    "name": "P06 omission/reindex and same-count replacement",
    "status": "SCOPE_LIMITATION",
    "observed": {
      "original_rows": 585,
      "reduced_rows": 385,
      "no_expected_count_issues": {},
      "expected_count_585_issues": {
        "unexpected_record_count": 1
      },
      "same_count_delete_and_duplicate_issues": {}
    }
  },
  {
    "name": "P07 arbitrary provenance and special characters",
    "status": "SCOPE_LIMITATION",
    "observed": {
      "arbitrary_issues": {},
      "whitespace_only_issues": {
        "missing_or_extra_field": 1
      },
      "zero_width_issues": {},
      "NUL_issues": {},
      "formula_string_issues": {},
      "spreadsheet_not_executed": true
    }
  },
  {
    "name": "P08 overlap without possible strict inversion",
    "status": "DEFINITION_NOTE",
    "observed": {
      "ambiguous_adjacent_pairs": 1,
      "issues": [],
      "interpretation": "closed intervals overlap; a later same-day time cannot strictly precede midnight"
    }
  },
  {
    "name": "P09 direct audit execution omits tests",
    "status": "REPRODUCED",
    "observed": {
      "direct_tests": 4,
      "module_tests": 13,
      "direct_exit": 0,
      "module_exit": 0
    }
  },
  {
    "name": "P10 stale Linux failure docstring",
    "status": "DOCUMENTATION_NOTE",
    "observed": {
      "tests": 1,
      "exit": 0,
      "docstring": "\"\"\"Reproduces platform-dependent bug (expected to FAIL on glibc/Linux). Run: python -m unittest -v audit_bug_repro\"\"\""
    }
  },
  {
    "name": "P11 cutoff forwarding mutant survives published suite",
    "status": "REPRODUCED",
    "observed": {
      "mutated_tests_run": 39,
      "mutated_suite_exit": 0,
      "actual_cutoff_bypass_exit": 0,
      "actual_cutoff_bypass_issues": {},
      "note": "only disposable mutant changed; unmodified implementation passes cutoff correctly"
    }
  },
  {
    "name": "P12 mutation runner exits successfully despite survivor",
    "status": "REPRODUCED",
    "observed": {
      "isolated_runner_exit": 0,
      "summary": "Baseline: PASS\nSURVIVED drop CLI cutoff forwarding\n\nmutants=1 killed=0 survived=1 skipped=0 score=0%",
      "note": "modified only the mutation list in a temporary runner copy, not its exit logic"
    }
  },
  {
    "name": "P13 quadratic all-pairs scaling",
    "status": "OBSERVED_BEHAVIOR",
    "observed": {
      "timings": [
        {
          "records": 500,
          "seconds": 0.0367,
          "overlap_count": 124750,
          "expected_pairs": 124750
        },
        {
          "records": 1000,
          "seconds": 0.1395,
          "overlap_count": 499500,
          "expected_pairs": 499500
        },
        {
          "records": 2000,
          "seconds": 0.5596,
          "overlap_count": 1999000,
          "expected_pairs": 1999000
        },
        {
          "records": 4000,
          "seconds": 1.9548,
          "overlap_count": 7998000,
          "expected_pairs": 7998000
        }
      ],
      "note": "one local run, homogeneous synthetic timestamps; no production benchmark"
    }
  },
  {
    "name": "P14 console encoding error after JSON saved",
    "status": "REPRODUCED",
    "observed": {
      "forced_console_encoding": "cp1252",
      "exit": 1,
      "result_written": true,
      "exception": "UnicodeEncodeError: 'charmap' codec can't encode characters in position 34-37: character maps to <undefined>"
    }
  },
  {
    "name": "P15 future dates accepted without optional cutoff",
    "status": "SCOPE_LIMITATION",
    "observed": {
      "no_cutoff_issues": {},
      "explicit_cutoff_issues": {
        "date_after_max_date": 1
      }
    }
  }
]
```

## 8. Exact executed reproduction script

### reproduce_findings.py

SHA-256: `a5d3c71f3920655f9dc4721e84b5e5df0cf9a8a5f6ef5b8275b14a36ea784b5a` (12034 bytes).

```python
#!/usr/bin/env python3
"""Read-only v2.2 reproduction; all altered inputs and mutant code live in TemporaryDirectory."""
import csv, io, json, os, platform, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path
from datetime import datetime
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT))
import validate_csnrrm_v2_2 as V
TESTS=['test_validate_csnrrm_v2_2','test_v2_1_mutation_gaps','audit_new_tests','audit_bug_repro']
PYFILES=['validate_csnrrm_v2_2.py']+[t+'.py' for t in TESTS]
results=[]
def record(name, status, observed):
    results.append(dict(name=name,status=status,observed=observed))
    print(json.dumps(results[-1],ensure_ascii=False), flush=True)
def row(n, date='2025-01-02', time_='08:00:00', note=None):
    return dict(zip(V.FIELDS,[f'CSNRRM-OBS-{n:04d}',date,time_,str(n),'region','none','none','synthetic','high',note or f'synthetic note {n}']))
def write(path, rows, renumber=True):
    rows=[dict(r) for r in rows]
    for i,r in enumerate(rows):
        if renumber: r.update(observation_id=f'CSNRRM-OBS-{i+1:04d}',sequence_order=str(i+1))
    for i,r in enumerate(rows):
        r.update(previous_observation_id=rows[i-1]['observation_id'] if i else 'none',next_observation_id=rows[i+1]['observation_id'] if i+1<len(rows) else 'none')
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=V.FIELDS);w.writeheader();w.writerows(rows)
    return path
def run(args,cwd=ROOT,env=None):
    return subprocess.run([sys.executable,*map(str,args)],cwd=cwd,capture_output=True,text=True,encoding='utf-8',errors='replace',env=env,timeout=45)
def cli(infile,outfile,*extra,env=None,source=None):
    return run([source or ROOT/'validate_csnrrm_v2_2.py',infile,'--output',outfile,*extra],env=env)
def read_result(p):return json.loads(p.read_text(encoding='utf-8'))
def count(p,**kw): return V.validate(p,**kw)['issue_counts']
def numtests(p):
    m=re.search(r'Ran (\d+) tests?',p.stdout+p.stderr)
    return int(m.group(1)) if m else None
print('ENV',platform.python_version(),platform.platform(),flush=True)
with tempfile.TemporaryDirectory(prefix='csnrrm-issue-probes-') as tmp:
    d=Path(tmp)
    valid=write(d/'clean.csv',[row(1)])
    clean=count(valid,expected_count=1)
    # One field with an unclosed quote. Separate strict parser is the malformed-input reference.
    raw=valid.read_text(encoding='utf-8').rstrip('\r\n')
    assert raw.endswith('synthetic note 1')
    malformed=d/'malformed.csv'; malformed.write_text(raw.removesuffix('synthetic note 1')+'"synthetic note 1\nextra content',encoding='utf-8')
    try:
        list(csv.DictReader(io.StringIO(malformed.read_text()),strict=True)); strict='ACCEPTED'
    except csv.Error as e:strict=str(e)
    mal=count(malformed,expected_count=1)
    record('P01 malformed CSV false pass','REPRODUCED' if clean=={} and mal=={} and strict!='ACCEPTED' else 'NOT_REPRODUCED',{'valid_issues':clean,'malformed_issues':mal,'strict_parser':strict,'parsed_record_count':V.validate(malformed)['record_count']})
    # Test only disposable synthetic CSVs. Same-path guard control + hardlink alias.
    same=write(d/'same.csv',[row(1)]); before=same.read_bytes()
    same_run=cli(same,same)
    hard=write(d/'hard_input.csv',[row(1)]); old=hard.read_bytes()
    alias=d/'hard_output.json';os.link(hard,alias); identical=os.path.samefile(hard,alias)
    p=cli(hard,alias); overwritten=hard.read_bytes()!=old and hard.read_bytes().startswith(b'{')
    record('P02 hardlink defeats input-output protection','REPRODUCED' if same_run.returncode==2 and same.read_bytes()==before and identical and p.returncode==0 and overwritten else 'NOT_REPRODUCED',{'same_path_exit':same_run.returncode,'same_path_preserved':same.read_bytes()==before,'same_inode':identical,'hardlink_exit':p.returncode,'disposable_input_replaced_by_JSON':overwritten})
    # Output overwrite and error code semantics.
    out=d/'existing.json';out.write_text('sentinel existing file')
    p=cli(valid,out)
    record('P03 existing separate output overwritten','OBSERVED_BEHAVIOR' if p.returncode==0 and out.read_text().startswith('{') else 'NOT_REPRODUCED',{'exit':p.returncode,'sentinel_preserved':out.read_text()=='sentinel existing file'})
    p=cli(valid,d/'missing-parent'/'out.json')
    bad=write(d/'invalid.csv',[row(1,'2025-02-30')]);q=cli(bad,d/'bad.json')
    record('P04 I/O failure and structural failure share exit code','REPRODUCED' if p.returncode==q.returncode==1 and 'FileNotFoundError' in p.stderr else 'NOT_REPRODUCED',{'missing_output_parent_exit':p.returncode,'exception':p.stderr.strip().splitlines()[-1] if p.stderr else '', 'structural_error_exit':q.returncode,'structural_issues':read_result(d/'bad.json')['issue_counts']})
    # Empty configured cutoff vs explicit cutoff.
    p=cli(valid,d/'cut_empty.json','--max-date','');q=cli(valid,d/'cut_valid.json','--max-date','2025-01-01')
    a=read_result(d/'cut_empty.json');b=read_result(d/'cut_valid.json')
    record('P05 empty max-date silently bypasses cutoff','REPRODUCED' if p.returncode==0 and a['validation_parameters']['max_date'] is None and q.returncode==1 and b['issue_counts'].get('date_after_max_date')==1 else 'NOT_REPRODUCED',{'empty_exit':p.returncode,'empty_cutoff':a['validation_parameters']['max_date'],'empty_issues':a['issue_counts'],'explicit_cutoff_exit':q.returncode,'explicit_issues':b['issue_counts']})
    # Record omission: count check is optional, not proof of provenance.
    rows=[row(i) for i in range(1,586)]
    reduced=write(d/'reduced.csv',rows[:100]+rows[300:])
    optional=count(reduced);fixed=count(reduced,expected_count=585)
    samecount=write(d/'replacement.csv',rows[:100]+[rows[99]]+rows[101:])
    replay=count(samecount,expected_count=585)
    record('P06 omission/reindex and same-count replacement','SCOPE_LIMITATION' if optional=={} and fixed=={'unexpected_record_count':1} and replay=={} else 'NOT_REPRODUCED',{'original_rows':585,'reduced_rows':V.validate(reduced)['record_count'],'no_expected_count_issues':optional,'expected_count_585_issues':fixed,'same_count_delete_and_duplicate_issues':replay})
    # Provenance: emptiness is checked; semantic authenticity not checked.
    bogus=row(1);bogus.update(source_type='invented source',observation_scope_note='?',anatomical_region='invented region')
    arbitrary=count(write(d/'arbitrary.csv',[bogus]))
    blank=dict(bogus,source_type='  ');blank_issues=count(write(d/'blank.csv',[blank]))
    zero=count(write(d/'zero_width.csv',[dict(bogus,source_type='\u200b')]))
    nul=count(write(d/'nul.csv',[dict(bogus,observation_scope_note='note\x00')]))
    formula=count(write(d/'formula.csv',[dict(bogus,observation_scope_note='=HYPERLINK("https://example.invalid","label")')]))
    record('P07 arbitrary provenance and special characters','SCOPE_LIMITATION' if arbitrary=={} and blank_issues.get('missing_or_extra_field') and zero=={} and nul=={} and formula=={} else 'NOT_REPRODUCED',{'arbitrary_issues':arbitrary,'whitespace_only_issues':blank_issues,'zero_width_issues':zero,'NUL_issues':nul,'formula_string_issues':formula,'spreadsheet_not_executed':True})
    # Time ambiguity is definition-dependent, not ordering failure.
    p=write(d/'midnight.csv',[row(1,'2025-01-02','00:00:00'),row(2,'2025-01-02','unknown')]);r=V.validate(p)
    record('P08 overlap without possible strict inversion','DEFINITION_NOTE' if r['counts']['temporally_ambiguous_adjacent_pairs']==1 and not r['issues'] else 'NOT_REPRODUCED',{'ambiguous_adjacent_pairs':r['counts']['temporally_ambiguous_adjacent_pairs'],'issues':r['issues'],'interpretation':'closed intervals overlap; a later same-day time cannot strictly precede midnight'})
    # Audit test direct entry point and stale platform note.
    a=run([ROOT/'audit_new_tests.py']);b=run(['-m','unittest','-v','audit_new_tests'])
    record('P09 direct audit execution omits tests','REPRODUCED' if numtests(a)==4 and numtests(b)==13 and a.returncode==b.returncode==0 else 'NOT_REPRODUCED',{'direct_tests':numtests(a),'module_tests':numtests(b),'direct_exit':a.returncode,'module_exit':b.returncode})
    q=run(['-m','unittest','-v','audit_bug_repro'])
    record('P10 stale Linux failure docstring','DOCUMENTATION_NOTE' if q.returncode==0 and numtests(q)==1 else 'NOT_REPRODUCED',{'tests':numtests(q),'exit':q.returncode,'docstring':(ROOT/'audit_bug_repro.py').read_text().splitlines()[0]})
    # Intentional mutant of CLI cutoff forwarding, isolated from the exact source.
    m=d/'cli_mutant';m.mkdir()
    for f in PYFILES:shutil.copy2(ROOT/f,m/f)
    p=m/'validate_csnrrm_v2_2.py';s=p.read_text();old='result = validate(args.csv_file, args.expected_count, max_date)';new='result = validate(args.csv_file, args.expected_count, None)';assert s.count(old)==1
    p.write_text(s.replace(old,new),encoding='utf-8')
    q=run(['-m','unittest','-v',*TESTS],cwd=m)
    mutant=cli(valid,d/'cut_mutant.json','--max-date','2025-01-01',source=p)
    record('P11 cutoff forwarding mutant survives published suite','REPRODUCED' if numtests(q)==39 and q.returncode==0 and mutant.returncode==0 else 'NOT_REPRODUCED',{'mutated_tests_run':numtests(q),'mutated_suite_exit':q.returncode,'actual_cutoff_bypass_exit':mutant.returncode,'actual_cutoff_bypass_issues':read_result(d/'cut_mutant.json')['issue_counts'],'note':'only disposable mutant changed; unmodified implementation passes cutoff correctly'})
    # Modified runner's mutation set (only) isolates the same known surviving mutation.
    runner=d/'runner_control';runner.mkdir()
    for f in PYFILES:shutil.copy2(ROOT/f,runner/f)
    sp=ROOT/'mutate_v2_2_with_gaps.py';s=sp.read_text();marker='\nwith tempfile.TemporaryDirectory() as d:';assert s.count(marker)==1
    s=s.replace(marker,'\nM = '+repr([('drop CLI cutoff forwarding',old,new)])+marker,1)
    rp=runner/sp.name;rp.write_text(s,encoding='utf-8')
    q=run([rp],cwd=runner)
    record('P12 mutation runner exits successfully despite survivor','REPRODUCED' if q.returncode==0 and 'survived=1' in q.stdout else 'NOT_REPRODUCED',{'isolated_runner_exit':q.returncode,'summary':q.stdout.strip(),'note':'modified only the mutation list in a temporary runner copy, not its exit logic'})
    # Throughput demonstration, not a benchmark claim.
    timings=[]
    for n in [500,1000,2000,4000]:
        p=write(d/'scale.csv',[row(i) for i in range(1,n+1)]);start=time.perf_counter();r=V.validate(p);elapsed=time.perf_counter()-start
        timings.append({'records':n,'seconds':round(elapsed,4),'overlap_count':r['counts']['overlapping_all_record_pairs_including_ties'],'expected_pairs':n*(n-1)//2})
    record('P13 quadratic all-pairs scaling','OBSERVED_BEHAVIOR' if all(t['overlap_count']==t['expected_pairs'] for t in timings) else 'NOT_REPRODUCED',{'timings':timings,'note':'one local run, homogeneous synthetic timestamps; no production benchmark'})
    # Encoding-dependent console output issue, only on synthetic filename.
    env=dict(os.environ,PYTHONIOENCODING='cp1252')
    out=d/'시험결과.json';q=cli(valid,out,env=env)
    record('P14 console encoding error after JSON saved','REPRODUCED' if q.returncode==1 and out.exists() and 'UnicodeEncodeError' in q.stderr else 'NOT_REPRODUCED',{'forced_console_encoding':'cp1252','exit':q.returncode,'result_written':out.exists(),'exception':q.stderr.strip().splitlines()[-1] if q.stderr else ''})
    # Dates after a selected limit need explicit cutoff; optional by design.
    future=write(d/'future.csv',[row(1,'3025-01-01')])
    a=count(future);b=count(future,max_date=datetime(2026,12,30))
    record('P15 future dates accepted without optional cutoff','SCOPE_LIMITATION' if a=={} and b=={'date_after_max_date':1} else 'NOT_REPRODUCED',{'no_cutoff_issues':a,'explicit_cutoff_issues':b})
print('SUMMARY',json.dumps({s:sum(r['status']==s for r in results) for s in sorted({r['status'] for r in results})},ensure_ascii=False),flush=True)
(ROOT/'evidence'/'probe_results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
```

## 9. Publication follow-up execution evidence

The three artifacts below are from the local supplementary execution, separate from the original 15-probe run. Python exit status was 0 in both follow-up runs. All ten pinned source files were checked again after the runs; every SHA-256 matched the original Section 6 manifest. No GitHub files were modified. The equivalent Python argument was used to exercise expected-count logic; explicit CLI forwarding was tested separately in P05 and P11.

To replay, save the script as `evidence/publication_followup.py` in an expendable working copy of the pinned folder; run `python evidence/publication_followup.py` and, where available, repeat using the intended Python version. No old interpreter installation is required to interpret the reported version limitation.

### Exact follow-up code

SHA-256: `1d71b8557f83abceca2ec159dcc55c1d222893487aed67ae15679f39600ec67a` (2005 bytes).

```python
"""Publication follow-up; source/public CSV read-only, malformed inputs synthetic."""
import csv, io, json, platform, tempfile, sys
from pathlib import Path
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root))
import validate_csnrrm_v2_2 as V
from test_validate_csnrrm_v2_2 import row, make_csv
print("Python",platform.python_version(),platform.platform())
with (root/"representative_observation_sample.csv").open(encoding="utf-8-sig",newline="") as f:
    public_rows=list(csv.DictReader(f,strict=True))
print("public CSV strict-parser record count:",len(public_rows))
print("public Validator issues with expected_count=585:",V.validate(root/"representative_observation_sample.csv",expected_count=585)["issue_counts"])
with tempfile.TemporaryDirectory(prefix="csnrrm-publication-") as d:
    rows=[row(i) for i in range(1,586)]
    p=make_csv(d,rows)
    clean=p.read_text().rstrip("\r\n")
    assert clean.endswith("public sample")
    # Add 100 CSV-looking lines to a synthetic fixture. An unterminated quote
    # makes the permissive parser absorb them into the final field.
    suffix=[]
    for i in range(586,686):
        buf=io.StringIO(newline="")
        csv.DictWriter(buf,fieldnames=V.FIELDS).writerow(row(i))
        suffix.append(buf.getvalue())
    raw=clean.removesuffix("public sample")+'"public sample\n'+''.join(suffix)
    p.write_text(raw,encoding="utf-8")
    r=V.validate(p,expected_count=585)
    try:
        list(csv.DictReader(io.StringIO(raw,newline=""),strict=True))
        strict="accepted"
    except csv.Error as e:strict=str(e)
    print("synthetic unterminated quote:",json.dumps({"appended_csv_looking_lines":100,"physical_data_line_count":len(raw.splitlines())-1,"parsed_record_count":r["record_count"],"expected_count":585,"issues":r["issue_counts"],"strict_parser":strict}))
    p=make_csv(d,[dict(row(1),observation_scope_note="synthetic\x00note")])
    print("synthetic NUL field:",json.dumps(V.validate(p,expected_count=1)["issue_counts"]))
```

### Actual Python 3.12.16 output

SHA-256: `1f4510ed1bfc46cd3ba914768275d0d67a2d577484ca980bf8dc56c4b2593d81` (377 bytes).

```text
Python 3.12.16 Linux-6.18.64-x86_64-with-glibc2.41
public CSV strict-parser record count: 585
public Validator issues with expected_count=585: {}
synthetic unterminated quote: {"appended_csv_looking_lines": 100, "physical_data_line_count": 685, "parsed_record_count": 585, "expected_count": 585, "issues": {}, "strict_parser": "unexpected end of data"}
synthetic NUL field: {}
```

### Actual Python 3.13.5 output

SHA-256: `524630122c19bc72afa050e827c894c7e6242e50c9675f5048041afc599553b1` (376 bytes).

```text
Python 3.13.5 Linux-6.18.64-x86_64-with-glibc2.41
public CSV strict-parser record count: 585
public Validator issues with expected_count=585: {}
synthetic unterminated quote: {"appended_csv_looking_lines": 100, "physical_data_line_count": 685, "parsed_record_count": 585, "expected_count": 585, "issues": {}, "strict_parser": "unexpected end of data"}
synthetic NUL field: {}
```

**Publication conclusion:** The versioned public-sample results reproduce; parser and output-safety defects remain unresolved. External use must respect the documented structural-only scope. Review findings are AI-generated and do not constitute independent human verification, certification or clinical evidence.
