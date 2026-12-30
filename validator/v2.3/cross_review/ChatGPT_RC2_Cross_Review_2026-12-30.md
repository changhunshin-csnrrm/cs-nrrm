# CS-NRRM Validator v2.3.0 RC2 — ChatGPT final candidate cross-review

**Review date:** 2026-12-30 KST  
**Founder:** Changhun Shin (신창훈)  
**Status:** AI-assisted technical cross-review completed for the stated Linux test scope and founder-executed Windows unit-test evidence reviewed; **PASS WITH LIMITATIONS.** Candidate remains unreleased pending founder approval. Windows/Python 3.13.17 unit tests: 99 passed, 3 expected skips, 0 failures; macOS execution not verified.

## 1. Scope and exact identity

This review directly reran the tests against disposable local copies of the user-supplied RC2 ZIP and frozen RC1 ZIP. Claude authored the candidate and tests; ChatGPT previously reviewed RC1 and identified R23-01 and R23-02. The same ChatGPT service now checks their remediation. This is not independent human review, formal certification, or clinical validation. The public sample and v2.2 reference files were taken from the preserved local copy from the earlier review, not a fresh GitHub download.

- RC2 ZIP SHA-256: `942e833a8cfec68b991829529f56c1b0564abbba583d102b4905fc624d89fc67`.
- RC2 validator SHA-256: `d51355c3c2bd9f410d6169ba4e147ae0c3776695d8423f407d44d16817dcb4b6`.
- Frozen RC1 ZIP SHA-256: `c6fc44a7041331dfe080080a9cd4645c99ca6d634c4d34149b96a9edf235e257`.
- Frozen RC1 validator SHA-256: `7e957079b50acd709aeb5ce967a38738e64a482785ac6e36550e86599cdc5aab`.
- Public CSV SHA-256: `745beb502ee5ed4641ce1b4226315b45973effec304ba965e9513ad7292dfa13`.
- v2.2 validator SHA-256: `d5f79ffbbfc648e1c1b8f3e8eda95b88290e68600edc7ccf1604eb71364b2e5d`.
- RC2 53/53 and RC1 48/48 manifest entries verified after review; original ZIP hashes and previously preserved public inputs remained unchanged.
- All six bundled v2.2 Python reference files matched the previously preserved v2.2 copies.
- Linux x86_64, non-root UID 1000, Python 3.12.16 and 3.13.5. Other Python versions were not independently rerun except supplied evidence review.

No GitHub file was modified, pushed, or published. No source files were edited in either extracted candidate. All generated outputs were kept in a separate review-evidence directory.

## 2. Results of actual execution (ChatGPT Linux runs and separately identified founder Windows run)

| Check | Result | Assessment |
|---|---|---|
| Python 3.12.16 full unittest suite | 102/102 passed, no skips | PASS |
| Python 3.13.5 full unittest suite | 102/102 passed, no skips | PASS |
| Windows, Python 3.13.17, founder-executed unittest suite (supplied log) | 102 collected; 99 passed, 3 expected POSIX/Linux-specific skips, 0 failures; 46.993 s | PASS within executed scope |
| Prior cross-review probe script on RC1 | 8/10; R23-01 and R23-02 fail | Prior defects reproduced |
| Same unchanged probe script on RC2 | 10/10 passed | Both fixes reproduced |
| Independent ordinal-based temporal oracle (included in the prior probe script) | 1,200 cases, 0 mismatches | PASS |
| Public CSV, expected count 585 | 585 records, 0 issues, 0 warnings | PASS |
| Public sample comparison vs v2.2 | No differing shared fields after excluding version, validator hash and runtime; warnings added in v2.3 | Preserved |
| v2.2 / v2.3 synthetic comparison | 5,000 cases, 0 mismatches | Preserved in tested cases |
| v2.2 / v2.3 behavior-probe program | All expected changes reproduced | PASS |
| Mutation suite, Python 3.12.16 | 97 total; 94 killed; 3 survived; 0 invalid, skipped or timed out; 0 unexpected | PASS within declared mutant scope |
| Equivalent-mutant replay (Python 3.12.16) | 4752059 interval inputs, 20000 irregular CSV cases and the public sample; 0 differences | PASS within scope |

The raw mutation detection rate is 94/97 (96.91%). It is not an unconditional 100% score. The three predefined survivors are X08, X20 and X21.

## 3. Remediation assessment

**R23-01 — conditional deletion after failed write: RESOLVED in tested scenario.** The old candidate deleted a replacement file after a simulated write failure. In RC2 the unrelated replacement remained intact, including its original bytes. The source diff removes unconditional path deletion, reports possible incomplete output, and re-raises the failure. The full CLI regression exercises failure exit 3, no false success message, and preservation of input and replacement. The POSIX file-size-limit regression also passed: an incomplete result remained, was identified as invalid, and a second attempt refused to overwrite it. The replacement operation was simulated in disposable synthetic files, not a claim to test all filesystem race conditions.

**R23-02 — raw control characters in warning ID: RESOLVED in tested scenario.** RC1 printed an injected newline and literal FAKE line. RC2 printed an escaped ID on one printable line; the exit remained 1 and the JSON retained the original ID. The new tests exercised LF, CR, CRLF, tab, escape, DEL, NEL, Unicode line separator and bidi override. Mutant C10 (unsafe deletion) and C33 (raw ID) were killed, as were C31–C35.

Source comparison by Python AST found only two changed function bodies: `write_new_file` and `run`. Both `interval` and `validate` were identical between frozen RC1 and RC2; the docstring was also updated. The two adjusted existing test expectations are consistent with the approved behavioral changes, not removal of the substantive checks.

Founder decisions preserved: legal quoted field line breaks are warning-only, existing output paths are refused without a forced overwrite option, and NUL is rejected.

## 4. Remaining limits and equivalent-mutant assessment

X08 (string type guard for expected CSV columns), X20 (defensive OverflowError handler) and X21 (canonical date backstop) survive as expected. Their source rationale in MUTANT_EQUIVALENCE.md is consistent with the current DictReader behavior, bounded date arithmetic and ASCII date pattern. The full supplied equivalence program was re-executed on Python 3.12.16: 4,752,059 interval inputs, 20,000 irregular synthetic CSVs and the public sample, with 0 differences, 0 overflow errors and 0 canonical backstop triggers. The other five Python-version equivalence logs in the ZIP are Claude-reported, not independently re-executed here. This is evidence about the current code and tested domain, not a formal proof of equivalence for all possible environments.

- MacOS execution, network filesystems, unusually large datasets, and independent human review are unverified here. Windows unit-test evidence was reviewed; the Windows mutation suite, public CSV reproduction and equivalence program were not rerun.
- A write failure may leave an incomplete output file, intentionally retained; do not treat it as a valid result. Use a fresh output filename for another run.
- Existing scope limits remain: the validator measures structural consistency, not truth, completeness, source authenticity, recovery or clinical meaning; all-pairs overlap counting remains quadratic.
- Passing finite tests and matching prior values does not establish absence of all bugs.
- No additional release-blocking defect was identified by this targeted review. That is not an exhaustive security audit.
- The bundled README statements that ChatGPT has not yet reviewed RC2 and Windows is unverified were correct before this review; update release documentation to distinguish Linux execution by ChatGPT from founder-executed Windows unit-test evidence only after approval. No candidate source change is required by these findings.

## 5. Recommendation

Preserve the exact RC2 ZIP and this report. The requested Windows smoke/regression run has now been completed by the founder and its full log reviewed. Report Windows compatibility only for the tested Windows/Python configuration and executed unit tests; retain the exact pass/skip counts. With the current Linux results and Windows unit-test evidence, proceed to the founder release decision rather than another code-edit cycle. Until authorized, do not modify the v2.2 folder, publish RC2, or alter the frozen ZIP. A subsequent official release should accurately identify Claude development and ChatGPT cross-review, preserve hashes and logs, and cite the review limits.

## 5A. Windows unit-test evidence — founder execution, reviewed by ChatGPT

On 2026-12-30 KST, Changhun Shin ran the RC2 unittest suite on his Windows PC. A screenshot shows Microsoft Windows version 10.0.26300.10253 and Python 3.13.17. The first screenshot shows `Ran 102 tests in 51.251s` and `OK (skipped=3)`. The separately executed logging run used `python -m unittest -v > windows_test.log 2>&1`. The actual supplied log states `Ran 102 tests in 46.993s` and `OK (skipped=3)`.

ChatGPT inspected the supplied log, counted 99 successful tests, 3 skips, no failures or errors, and compared all 102 test names with the Linux 3.12.16 review log: the sets match exactly. The two simulated concurrent-replacement regression tests and the warning escaping regression test passed on Windows. The three skips are explicitly reported:
- `test_p04_real_permission_errors`: requires POSIX permissions and a non-root user.
- `test_r23_01_failed_write_keeps_the_incomplete_file_and_says_so`: uses a POSIX file-size limit.
- `test_undecodable_input_name_still_gives_valid_json`: needs byte file names.

These three tests passed in the ChatGPT non-root Linux runs. Their Windows skips are intentional, not failures. The supplied Windows log is evidence of a founder-executed test, not an independent ChatGPT Windows execution. Windows and Python version are taken from the founder's screenshots; the log itself does not include them. The candidate archive attached by the founder matches the reviewed RC2 ZIP SHA-256, but the extracted validator on the Windows PC was not separately hashed there. No Windows mutation suite or public CSV run was evidenced.

## 6. Reproduction commands

In an extracted candidate folder, use new output paths and the hash-verified local public CSV. The following commands describe the executed workflow; substitute actual paths.
```sh
sha256sum -c SHA256SUMS.txt
python -m unittest -v
/usr/bin/python3.13 -m unittest -v
python cross_review/independent_probes.py /path/to/frozen-RC1
python cross_review/independent_probes.py /path/to/RC2
python validate_csnrrm_v2_3.py /path/to/representative_observation_sample.csv --expected-count 585 --output NEW_RESULT.json
python compare_v2_2_v2_3.py --csv /path/to/representative_observation_sample.csv --reference /path/to/validation_result_v2_2.json --output NEW_COMPARISON.json
python probe_v2_2_v2_3.py --output NEW_PROBES.json
python mutate_v2_3.py --json NEW_MUTATION.json
python equivalence/verify_equivalent_mutants.py --csv /path/to/representative_observation_sample.csv --output NEW_EQUIVALENCE.json
```

## 7. Captured evidence

The following are locally captured output files, not reconstructed logs. SHA-256 is computed over each original output file. The scripts were supplied by Claude or preserved unchanged from the previous ChatGPT cross-review as stated above.

### archive-hashes-after.txt
SHA-256: `e244fb110938f37af536d1ff9d79a2c3c21920db35981f6d8eac0a5c7c0de934` · 222 bytes

~~~text
942e833a8cfec68b991829529f56c1b0564abbba583d102b4905fc624d89fc67  upload/CS-NRRM_Validator_v2.3.0_RC2.zip
c6fc44a7041331dfe080080a9cd4645c99ca6d634c4d34149b96a9edf235e257  upload/CS-NRRM_Validator_v2.3.0_candidate (1).zip

~~~

### input-hashes.txt
SHA-256: `ad753d0b2e50401020a47c850c3ee94cd34c14232a160b84a3a95bab2ffef992` · 435 bytes

~~~text
745beb502ee5ed4641ce1b4226315b45973effec304ba965e9513ad7292dfa13  /workspace/scratch/cc4e814a6675/v22-repro-ODJEvu/representative_observation_sample.csv
b5417f43472a65e6a931edbdd5ad4cc11ce531c2a313a6e5acda415d0f295224  /workspace/scratch/cc4e814a6675/v22-repro-ODJEvu/validation_result_v2_2.json
d5f79ffbbfc648e1c1b8f3e8eda95b88290e68600edc7ccf1604eb71364b2e5d  /workspace/scratch/cc4e814a6675/v22-repro-ODJEvu/validate_csnrrm_v2_2.py

~~~

### manifest-after.log
SHA-256: `3e9356d105f2a97d15c6975cc4c6f91aa5c3b826ea57a03943840b34f5acc6c2` · 1,901 bytes

~~~text
CHANGELOG.md: OK
COMPARISON_REPORT_v2.2_v2.3.md: OK
MUTANT_EQUIVALENCE.md: OK
README.md: OK
compare_v2_2_v2_3.py: OK
cross_review/independent_probes.py: OK
equivalence/result_python3.10.json: OK
equivalence/result_python3.11.json: OK
equivalence/result_python3.12.json: OK
equivalence/result_python3.13.json: OK
equivalence/result_python3.14.json: OK
equivalence/result_python3.9.json: OK
equivalence/verify_equivalent_mutants.py: OK
evidence/01_tests_python3.13.18.log: OK
evidence/02_tests_python3.10.20.log: OK
evidence/02_tests_python3.11.15.log: OK
evidence/02_tests_python3.12.13.log: OK
evidence/02_tests_python3.13.14.log: OK
evidence/02_tests_python3.14.6.log: OK
evidence/02_tests_python3.9.25.log: OK
evidence/03_tests_nonroot_python3.13.18.log: OK
evidence/04_mutation.json: OK
evidence/04_mutation.log: OK
evidence/05_public_csv_585.log: OK
evidence/06_compare_v2_2_v2_3.json: OK
evidence/06_compare_v2_2_v2_3.log: OK
evidence/07_probes.json: OK
evidence/07_probes.log: OK
evidence/08_v2.2_baseline_tests.log: OK
evidence/09_v2.2_baseline_mutation.log: OK
evidence/10_unmodified_v2.2_tests_on_v2.3.log: OK
evidence/11_repository_unchanged.log: OK
evidence/12_rc2_regressions_on_rc1.log: OK
evidence/13_chatgpt_probes_on_rc1.log: OK
evidence/14_chatgpt_probes_on_rc2.log: OK
evidence/15_code_changes_rc1_to_rc2.diff: OK
evidence/validation_result_v2_3.json: OK
mutate_v2_3.py: OK
probe_v2_2_v2_3.py: OK
reference_v2.2/audit_bug_repro.py: OK
reference_v2.2/audit_new_tests.py: OK
reference_v2.2/mutate_v2_2_with_gaps.py: OK
reference_v2.2/test_v2_1_mutation_gaps.py: OK
reference_v2.2/test_validate_csnrrm_v2_2.py: OK
reference_v2.2/validate_csnrrm_v2_2.py: OK
test_audit_bug_repro.py: OK
test_audit_new.py: OK
test_claude_2026_11_24.py: OK
test_mutation_runner.py: OK
test_v2_1_mutation_gaps.py: OK
test_v2_3_regressions.py: OK
test_validate_csnrrm_v2_3.py: OK
validate_csnrrm_v2_3.py: OK

~~~

### rc1-manifest-after.log
SHA-256: `b3747e83168861c77fe71ecf9618ca3d6a13d9803443ceed6848668666b8f26a` · 1,690 bytes

~~~text
CHANGELOG.md: OK
COMPARISON_REPORT_v2.2_v2.3.md: OK
MUTANT_EQUIVALENCE.md: OK
README.md: OK
compare_v2_2_v2_3.py: OK
equivalence/result_python3.10.json: OK
equivalence/result_python3.11.json: OK
equivalence/result_python3.12.json: OK
equivalence/result_python3.13.json: OK
equivalence/result_python3.14.json: OK
equivalence/result_python3.9.json: OK
equivalence/verify_equivalent_mutants.py: OK
evidence/01_tests_python3.13.18.log: OK
evidence/02_tests_python3.10.20.log: OK
evidence/02_tests_python3.11.15.log: OK
evidence/02_tests_python3.12.13.log: OK
evidence/02_tests_python3.13.14.log: OK
evidence/02_tests_python3.14.6.log: OK
evidence/02_tests_python3.9.25.log: OK
evidence/03_tests_nonroot_python3.13.18.log: OK
evidence/04_mutation.json: OK
evidence/04_mutation.log: OK
evidence/05_public_csv_585.log: OK
evidence/06_compare_v2_2_v2_3.json: OK
evidence/06_compare_v2_2_v2_3.log: OK
evidence/07_probes.json: OK
evidence/07_probes.log: OK
evidence/08_v2.2_baseline_tests.log: OK
evidence/09_v2.2_baseline_mutation.log: OK
evidence/10_unmodified_v2.2_tests_on_v2.3.log: OK
evidence/11_repository_unchanged.log: OK
evidence/validation_result_v2_3.json: OK
mutate_v2_3.py: OK
probe_v2_2_v2_3.py: OK
reference_v2.2/audit_bug_repro.py: OK
reference_v2.2/audit_new_tests.py: OK
reference_v2.2/mutate_v2_2_with_gaps.py: OK
reference_v2.2/test_v2_1_mutation_gaps.py: OK
reference_v2.2/test_validate_csnrrm_v2_2.py: OK
reference_v2.2/validate_csnrrm_v2_2.py: OK
test_audit_bug_repro.py: OK
test_audit_new.py: OK
test_claude_2026_11_24.py: OK
test_mutation_runner.py: OK
test_v2_1_mutation_gaps.py: OK
test_v2_3_regressions.py: OK
test_validate_csnrrm_v2_3.py: OK
validate_csnrrm_v2_3.py: OK

~~~

### validator-source-diff.txt
SHA-256: `8aeeeaabebcdba0b23048cd13ab6af493e050d1dad3f5cb9ec42922b6b90fdf4` · 2,493 bytes

~~~text
--- /workspace/scratch/cc4e814a6675/rc2-review-vsERQw/CS-NRRM_Validator_v2.3.0_candidate/validate_csnrrm_v2_3.py	2026-12-30 13:19:16.000000000 +0900
+++ /workspace/scratch/cc4e814a6675/rc2-review-vsERQw/CS-NRRM_Validator_v2.3.0_RC2/validate_csnrrm_v2_3.py	2026-12-30 13:36:52.000000000 +0900
@@ -1,11 +1,12 @@
 #!/usr/bin/env python3
 """CS-NRRM public representative CSV structural validator v2.3.0 (Python 3.9+).
-Development candidate: not approved or released by the founder.
+Development candidate RC2: not approved or released by the founder.
 Read-only input; structural checks do not verify original archive or clinical claims.
 
 Exit codes: 0 no structural issues; 1 structural issues reported in the JSON;
 2 invalid arguments or refused output path; 3 file input/output failure;
-4 unexpected internal error. An existing output path is never overwritten.
+4 unexpected internal error. An existing output path is never overwritten
+and no file is ever deleted; after a failed write an incomplete new file may remain.
 """
 import argparse
 import csv
@@ -200,13 +201,18 @@
 
 
 def write_new_file(path, data):
-    """Create path exclusively and write data. Never replaces or follows an existing path."""
+    """Create path exclusively and write data. Never replaces, follows or deletes a path.
+
+    After a failed write the incomplete file is left in place: another program may have put its
+    own file at this path in the meantime, and deleting by path could remove that file (R23-01).
+    """
     handle = open(path, 'xb')  # exclusive creation: refuses hard links, symlinks and races
     try:
         with handle:
             handle.write(data)
     except BaseException:
-        os.unlink(path)  # remove only the incomplete file created above
+        print(f'error: writing failed; an incomplete file may remain at {ascii(str(path))}; '
+              'it is not a valid result', file=sys.stderr)
         raise
 
 
@@ -258,7 +264,8 @@
     except FileExistsError:
         parser.error('--output already exists; choose a new file name')
     for warning in result['warnings']:
-        print(f"warning: {warning['type']} in record {warning['id']}", file=sys.stderr)
+        # ascii() keeps text from the CSV on one printable line (R23-02); the JSON has the exact ID.
+        print(f"warning: {warning['type']} in record {ascii(warning['id'])}", file=sys.stderr)
     print_summary(result, args.output)
     return EXIT_ISSUES if result['issues'] else EXIT_OK
 

~~~

### tests-3.12.log
SHA-256: `1d5ea755334827c251868dbd93d75f93ebdace642c83eeb49a6242114d4b7182` · 12,672 bytes

~~~text
test_documented_range_includes_0001_to_0999 (test_audit_bug_repro.YearBelow1000.test_documented_range_includes_0001_to_0999) ... ok
test_bom_input_accepted (test_audit_new.GapClosers.test_bom_input_accepted) ... ok
test_cli_argument_guards (test_audit_new.GapClosers.test_cli_argument_guards) ... ok
test_day_interval_does_not_reach_next_midnight (test_audit_new.GapClosers.test_day_interval_does_not_reach_next_midnight) ... ok
test_input_regex_strictness (test_audit_new.GapClosers.test_input_regex_strictness) ... ok
test_invalid_timestamp_reported_through_validate (test_audit_new.GapClosers.test_invalid_timestamp_reported_through_validate) ... ok
test_lowercase_unknown_region_counted (test_audit_new.GapClosers.test_lowercase_unknown_region_counted) ... ok
test_max_date_boundaries (test_audit_new.GapClosers.test_max_date_boundaries) ... ok
test_oversize_field_reports_csv_parse_error (test_audit_new.GapClosers.test_oversize_field_reports_csv_parse_error) ... ok
test_whitespace_only_field_is_missing (test_audit_new.GapClosers.test_whitespace_only_field_is_missing) ... ok
test_nonadjacent_exact_tie_counted_globally_only (test_audit_new.TieSite2.test_nonadjacent_exact_tie_counted_globally_only) ... ok
test_point_vs_containing_day_is_overlap_not_exact_tie (test_audit_new.TieSite2.test_point_vs_containing_day_is_overlap_not_exact_tie) ... ok
test_two_identical_imprecise_intervals_are_not_exact_ties (test_audit_new.TieSite2.test_two_identical_imprecise_intervals_are_not_exact_ties) ... ok
test_year_zero_and_9999_report_validator_message (test_audit_new.YearBoundaryMessage.test_year_zero_and_9999_report_validator_message) ... ok
test_all_rows_invalid (test_claude_2026_11_24.InvalidTimestampNeighbours.test_all_rows_invalid) ... ok
test_invalid_first_and_last_rows (test_claude_2026_11_24.InvalidTimestampNeighbours.test_invalid_first_and_last_rows) ... ok
test_invalid_row_between_valid_rows_does_not_crash_and_is_isolated (test_claude_2026_11_24.InvalidTimestampNeighbours.test_invalid_row_between_valid_rows_does_not_crash_and_is_isolated) ... ok
test_inversion_across_invalid_row_still_reported (test_claude_2026_11_24.InvalidTimestampNeighbours.test_inversion_across_invalid_row_still_reported) ... ok
test_invalid_row_after_two_valid_rows (test_claude_2026_11_24.MoreNoneAndDigitCases.test_invalid_row_after_two_valid_rows) ... ok
test_mixed_ascii_and_non_ascii_digit_time_rejected (test_claude_2026_11_24.MoreNoneAndDigitCases.test_mixed_ascii_and_non_ascii_digit_time_rejected) ... ok
test_definite_inversion_is_not_counted_as_overlap (test_claude_2026_11_24.OverlapCountSemantics.test_definite_inversion_is_not_counted_as_overlap) ... ok
test_nonadjacent_inversion_not_counted_as_overlap (test_claude_2026_11_24.OverlapCountSemantics.test_nonadjacent_inversion_not_counted_as_overlap) ... ok
test_duplicate_id_payload (test_claude_2026_11_24.ReportContent.test_duplicate_id_payload) ... ok
test_issue_payloads (test_claude_2026_11_24.ReportContent.test_issue_payloads) ... ok
test_report_fields (test_claude_2026_11_24.ReportContent.test_report_fields) ... ok
test_extra_field (test_claude_2026_11_24.RowShape.test_extra_field) ... ok
test_short_row (test_claude_2026_11_24.RowShape.test_short_row) ... ok
test_non_ascii_digit_date_rejected_in_validate (test_claude_2026_11_24.UnicodeAndWhitespace.test_non_ascii_digit_date_rejected_in_validate) ... ok
test_non_ascii_digit_time_rejected (test_claude_2026_11_24.UnicodeAndWhitespace.test_non_ascii_digit_time_rejected) ... ok
test_year_only_count_ignores_non_ascii_digit_year (test_claude_2026_11_24.UnicodeAndWhitespace.test_year_only_count_ignores_non_ascii_digit_year) ... ok
test_broken_mutant_is_invalid_not_killed (test_mutation_runner.RunnerExitCodes.test_broken_mutant_is_invalid_not_killed) ... ok
test_failing_baseline_and_empty_selection_give_two (test_mutation_runner.RunnerExitCodes.test_failing_baseline_and_empty_selection_give_two) ... ok
test_hanging_mutant_is_a_timeout_not_killed (test_mutation_runner.RunnerExitCodes.test_hanging_mutant_is_a_timeout_not_killed) ... ok
test_json_report_is_never_overwritten (test_mutation_runner.RunnerExitCodes.test_json_report_is_never_overwritten) ... ok
test_killed_mutant_gives_zero_exit (test_mutation_runner.RunnerExitCodes.test_killed_mutant_gives_zero_exit) ... ok
test_p12_survivor_gives_nonzero_exit (test_mutation_runner.RunnerExitCodes.test_p12_survivor_gives_nonzero_exit) ... ok
test_skipped_mutant_gives_nonzero_exit (test_mutation_runner.RunnerExitCodes.test_skipped_mutant_gives_nonzero_exit) ... ok
test_equal_latest_start_keeps_first_witness (test_v2_1_mutation_gaps.MutationGapTests.test_equal_latest_start_keeps_first_witness) ... ok
test_nonadjacent_equal_boundary_is_not_inversion (test_v2_1_mutation_gaps.MutationGapTests.test_nonadjacent_equal_boundary_is_not_inversion) ... ok
test_unsupported_year_boundaries (test_v2_1_mutation_gaps.MutationGapTests.test_unsupported_year_boundaries) ... ok
test_r23_02_record_id_cannot_forge_or_control_console_lines (test_v2_3_regressions.ConsoleMessages.test_r23_02_record_id_cannot_forge_or_control_console_lines)
The ID is shown escaped on one printable line; the JSON keeps it exactly. ... ok
test_p05_empty_or_blank_max_date_is_rejected (test_v2_3_regressions.CutoffArgument.test_p05_empty_or_blank_max_date_is_rejected) ... ok
test_p11_cli_forwards_cutoff_to_validation (test_v2_3_regressions.CutoffArgument.test_p11_cli_forwards_cutoff_to_validation) ... ok
test_p15_no_cutoff_means_no_future_date_check (test_v2_3_regressions.CutoffArgument.test_p15_no_cutoff_means_no_future_date_check)
Documented scope limit, not a guarantee of plausible dates. ... ok
test_console_failure_after_saving_keeps_the_validation_exit_code (test_v2_3_regressions.ExitCodesAndErrors.test_console_failure_after_saving_keeps_the_validation_exit_code) ... ok
test_missing_input_is_a_usage_error (test_v2_3_regressions.ExitCodesAndErrors.test_missing_input_is_a_usage_error) ... ok
test_p04_missing_output_directory (test_v2_3_regressions.ExitCodesAndErrors.test_p04_missing_output_directory) ... ok
test_p04_read_failure (test_v2_3_regressions.ExitCodesAndErrors.test_p04_read_failure) ... ok
test_p04_real_permission_errors (test_v2_3_regressions.ExitCodesAndErrors.test_p04_real_permission_errors) ... ok
test_p14_console_encoding_cannot_fail_the_run (test_v2_3_regressions.ExitCodesAndErrors.test_p14_console_encoding_cannot_fail_the_run) ... ok
test_r23_01_failed_write_keeps_the_incomplete_file_and_says_so (test_v2_3_regressions.ExitCodesAndErrors.test_r23_01_failed_write_keeps_the_incomplete_file_and_says_so)
Changed in RC2: RC1 deleted the incomplete file by path, which was unsafe. ... ok
test_success_and_structural_issue (test_v2_3_regressions.ExitCodesAndErrors.test_success_and_structural_issue) ... ok
test_undecodable_input_name_still_gives_valid_json (test_v2_3_regressions.ExitCodesAndErrors.test_undecodable_input_name_still_gives_valid_json) ... ok
test_unexpected_error_is_not_reported_as_a_validation_result (test_v2_3_regressions.ExitCodesAndErrors.test_unexpected_error_is_not_reported_as_a_validation_result) ... ok
test_failure_to_create_the_file_does_not_mention_an_incomplete_file (test_v2_3_regressions.FailedWriteWithConcurrentReplacement.test_failure_to_create_the_file_does_not_mention_an_incomplete_file) ... ok
test_r23_01_replacement_file_survives (test_v2_3_regressions.FailedWriteWithConcurrentReplacement.test_r23_01_replacement_file_survives) ... ok
test_r23_01_whole_run_reports_failure_and_deletes_nothing (test_v2_3_regressions.FailedWriteWithConcurrentReplacement.test_r23_01_whole_run_reports_failure_and_deletes_nothing) ... ok
test_exact_bounds (test_v2_3_regressions.IntervalContract.test_exact_bounds) ... ok
test_non_ascii_date_gets_the_format_message (test_v2_3_regressions.IntervalContract.test_non_ascii_date_gets_the_format_message) ... ok
test_dangling_symlink_is_not_followed (test_v2_3_regressions.OutputSafety.test_dangling_symlink_is_not_followed) ... ok
test_existing_output_is_refused_before_validation_starts (test_v2_3_regressions.OutputSafety.test_existing_output_is_refused_before_validation_starts) ... ok
test_file_appearing_during_validation_is_preserved (test_v2_3_regressions.OutputSafety.test_file_appearing_during_validation_is_preserved) ... ok
test_p02_hard_link_to_input (test_v2_3_regressions.OutputSafety.test_p02_hard_link_to_input) ... ok
test_p02_input_given_as_symlink (test_v2_3_regressions.OutputSafety.test_p02_input_given_as_symlink) ... ok
test_p02_same_path (test_v2_3_regressions.OutputSafety.test_p02_same_path) ... ok
test_p02_symlink_to_input (test_v2_3_regressions.OutputSafety.test_p02_symlink_to_input) ... ok
test_p03_existing_directory_is_refused (test_v2_3_regressions.OutputSafety.test_p03_existing_directory_is_refused) ... ok
test_p03_existing_file_is_preserved (test_v2_3_regressions.OutputSafety.test_p03_existing_file_is_preserved) ... ok
test_second_run_with_default_name_is_refused (test_v2_3_regressions.OutputSafety.test_second_run_with_default_name_is_refused) ... ok
test_write_new_file_itself_is_exclusive (test_v2_3_regressions.OutputSafety.test_write_new_file_itself_is_exclusive) ... ok
test_error_in_first_record_points_after_the_header (test_v2_3_regressions.StrictParsing.test_error_in_first_record_points_after_the_header) ... ok
test_legal_line_break_in_field_is_a_warning_not_an_issue (test_v2_3_regressions.StrictParsing.test_legal_line_break_in_field_is_a_warning_not_an_issue) ... ok
test_malformed_header_is_rejected (test_v2_3_regressions.StrictParsing.test_malformed_header_is_rejected) ... ok
test_nul_is_rejected_on_every_python_version (test_v2_3_regressions.StrictParsing.test_nul_is_rejected_on_every_python_version) ... ok
test_p01_cli_reports_malformed_csv_as_validation_failure (test_v2_3_regressions.StrictParsing.test_p01_cli_reports_malformed_csv_as_validation_failure) ... ok
test_p01_hidden_lines_do_not_pass_the_expected_count (test_v2_3_regressions.StrictParsing.test_p01_hidden_lines_do_not_pass_the_expected_count) ... ok
test_p01_text_after_closing_quote_is_rejected (test_v2_3_regressions.StrictParsing.test_p01_text_after_closing_quote_is_rejected) ... ok
test_p01_unterminated_quote_is_rejected (test_v2_3_regressions.StrictParsing.test_p01_unterminated_quote_is_rejected) ... ok
test_valid_quoting_is_preserved (test_v2_3_regressions.StrictParsing.test_valid_quoting_is_preserved) ... ok
test_p09_main_block_is_last_in_every_test_file (test_v2_3_regressions.TestEntryPoints.test_p09_main_block_is_last_in_every_test_file) ... ok
test_adjacent_inversion (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_adjacent_inversion) ... ok
test_bad_dates (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_bad_dates) ... ok
test_cli (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_cli) ... ok
test_confidence (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_confidence) ... ok
test_count (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_count) ... ok
test_counts_unknown (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_counts_unknown) ... ok
test_duplicate (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_duplicate) ... ok
test_empty (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_empty) ... ok
test_id_sequence (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_id_sequence) ... ok
test_invalid_encoding (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_invalid_encoding) ... ok
test_max_date (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_max_date) ... ok
test_midnight_overlap_both_directions (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_midnight_overlap_both_directions) ... ok
test_missing_field (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_missing_field) ... ok
test_next_link (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_next_link) ... ok
test_nonadjacent_inversion (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_nonadjacent_inversion) ... ok
test_nonadjacent_witness_when_adjacent_is_peak (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_nonadjacent_witness_when_adjacent_is_peak) ... ok
test_previous_link (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_previous_link) ... ok
test_region_whitespace (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_region_whitespace) ... ok
test_schema (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_schema) ... ok
test_sequence_order (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_sequence_order) ... ok
test_ties (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_ties) ... ok
test_valid_and_hashes (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_valid_and_hashes) ... ok

----------------------------------------------------------------------
Ran 102 tests in 21.995s

OK

~~~

### tests-3.13.log
SHA-256: `8e384917a512c9c827568837f37ced6e31e50098787c653f21d345bab9dc4575` · 12,672 bytes

~~~text
test_documented_range_includes_0001_to_0999 (test_audit_bug_repro.YearBelow1000.test_documented_range_includes_0001_to_0999) ... ok
test_bom_input_accepted (test_audit_new.GapClosers.test_bom_input_accepted) ... ok
test_cli_argument_guards (test_audit_new.GapClosers.test_cli_argument_guards) ... ok
test_day_interval_does_not_reach_next_midnight (test_audit_new.GapClosers.test_day_interval_does_not_reach_next_midnight) ... ok
test_input_regex_strictness (test_audit_new.GapClosers.test_input_regex_strictness) ... ok
test_invalid_timestamp_reported_through_validate (test_audit_new.GapClosers.test_invalid_timestamp_reported_through_validate) ... ok
test_lowercase_unknown_region_counted (test_audit_new.GapClosers.test_lowercase_unknown_region_counted) ... ok
test_max_date_boundaries (test_audit_new.GapClosers.test_max_date_boundaries) ... ok
test_oversize_field_reports_csv_parse_error (test_audit_new.GapClosers.test_oversize_field_reports_csv_parse_error) ... ok
test_whitespace_only_field_is_missing (test_audit_new.GapClosers.test_whitespace_only_field_is_missing) ... ok
test_nonadjacent_exact_tie_counted_globally_only (test_audit_new.TieSite2.test_nonadjacent_exact_tie_counted_globally_only) ... ok
test_point_vs_containing_day_is_overlap_not_exact_tie (test_audit_new.TieSite2.test_point_vs_containing_day_is_overlap_not_exact_tie) ... ok
test_two_identical_imprecise_intervals_are_not_exact_ties (test_audit_new.TieSite2.test_two_identical_imprecise_intervals_are_not_exact_ties) ... ok
test_year_zero_and_9999_report_validator_message (test_audit_new.YearBoundaryMessage.test_year_zero_and_9999_report_validator_message) ... ok
test_all_rows_invalid (test_claude_2026_11_24.InvalidTimestampNeighbours.test_all_rows_invalid) ... ok
test_invalid_first_and_last_rows (test_claude_2026_11_24.InvalidTimestampNeighbours.test_invalid_first_and_last_rows) ... ok
test_invalid_row_between_valid_rows_does_not_crash_and_is_isolated (test_claude_2026_11_24.InvalidTimestampNeighbours.test_invalid_row_between_valid_rows_does_not_crash_and_is_isolated) ... ok
test_inversion_across_invalid_row_still_reported (test_claude_2026_11_24.InvalidTimestampNeighbours.test_inversion_across_invalid_row_still_reported) ... ok
test_invalid_row_after_two_valid_rows (test_claude_2026_11_24.MoreNoneAndDigitCases.test_invalid_row_after_two_valid_rows) ... ok
test_mixed_ascii_and_non_ascii_digit_time_rejected (test_claude_2026_11_24.MoreNoneAndDigitCases.test_mixed_ascii_and_non_ascii_digit_time_rejected) ... ok
test_definite_inversion_is_not_counted_as_overlap (test_claude_2026_11_24.OverlapCountSemantics.test_definite_inversion_is_not_counted_as_overlap) ... ok
test_nonadjacent_inversion_not_counted_as_overlap (test_claude_2026_11_24.OverlapCountSemantics.test_nonadjacent_inversion_not_counted_as_overlap) ... ok
test_duplicate_id_payload (test_claude_2026_11_24.ReportContent.test_duplicate_id_payload) ... ok
test_issue_payloads (test_claude_2026_11_24.ReportContent.test_issue_payloads) ... ok
test_report_fields (test_claude_2026_11_24.ReportContent.test_report_fields) ... ok
test_extra_field (test_claude_2026_11_24.RowShape.test_extra_field) ... ok
test_short_row (test_claude_2026_11_24.RowShape.test_short_row) ... ok
test_non_ascii_digit_date_rejected_in_validate (test_claude_2026_11_24.UnicodeAndWhitespace.test_non_ascii_digit_date_rejected_in_validate) ... ok
test_non_ascii_digit_time_rejected (test_claude_2026_11_24.UnicodeAndWhitespace.test_non_ascii_digit_time_rejected) ... ok
test_year_only_count_ignores_non_ascii_digit_year (test_claude_2026_11_24.UnicodeAndWhitespace.test_year_only_count_ignores_non_ascii_digit_year) ... ok
test_broken_mutant_is_invalid_not_killed (test_mutation_runner.RunnerExitCodes.test_broken_mutant_is_invalid_not_killed) ... ok
test_failing_baseline_and_empty_selection_give_two (test_mutation_runner.RunnerExitCodes.test_failing_baseline_and_empty_selection_give_two) ... ok
test_hanging_mutant_is_a_timeout_not_killed (test_mutation_runner.RunnerExitCodes.test_hanging_mutant_is_a_timeout_not_killed) ... ok
test_json_report_is_never_overwritten (test_mutation_runner.RunnerExitCodes.test_json_report_is_never_overwritten) ... ok
test_killed_mutant_gives_zero_exit (test_mutation_runner.RunnerExitCodes.test_killed_mutant_gives_zero_exit) ... ok
test_p12_survivor_gives_nonzero_exit (test_mutation_runner.RunnerExitCodes.test_p12_survivor_gives_nonzero_exit) ... ok
test_skipped_mutant_gives_nonzero_exit (test_mutation_runner.RunnerExitCodes.test_skipped_mutant_gives_nonzero_exit) ... ok
test_equal_latest_start_keeps_first_witness (test_v2_1_mutation_gaps.MutationGapTests.test_equal_latest_start_keeps_first_witness) ... ok
test_nonadjacent_equal_boundary_is_not_inversion (test_v2_1_mutation_gaps.MutationGapTests.test_nonadjacent_equal_boundary_is_not_inversion) ... ok
test_unsupported_year_boundaries (test_v2_1_mutation_gaps.MutationGapTests.test_unsupported_year_boundaries) ... ok
test_r23_02_record_id_cannot_forge_or_control_console_lines (test_v2_3_regressions.ConsoleMessages.test_r23_02_record_id_cannot_forge_or_control_console_lines)
The ID is shown escaped on one printable line; the JSON keeps it exactly. ... ok
test_p05_empty_or_blank_max_date_is_rejected (test_v2_3_regressions.CutoffArgument.test_p05_empty_or_blank_max_date_is_rejected) ... ok
test_p11_cli_forwards_cutoff_to_validation (test_v2_3_regressions.CutoffArgument.test_p11_cli_forwards_cutoff_to_validation) ... ok
test_p15_no_cutoff_means_no_future_date_check (test_v2_3_regressions.CutoffArgument.test_p15_no_cutoff_means_no_future_date_check)
Documented scope limit, not a guarantee of plausible dates. ... ok
test_console_failure_after_saving_keeps_the_validation_exit_code (test_v2_3_regressions.ExitCodesAndErrors.test_console_failure_after_saving_keeps_the_validation_exit_code) ... ok
test_missing_input_is_a_usage_error (test_v2_3_regressions.ExitCodesAndErrors.test_missing_input_is_a_usage_error) ... ok
test_p04_missing_output_directory (test_v2_3_regressions.ExitCodesAndErrors.test_p04_missing_output_directory) ... ok
test_p04_read_failure (test_v2_3_regressions.ExitCodesAndErrors.test_p04_read_failure) ... ok
test_p04_real_permission_errors (test_v2_3_regressions.ExitCodesAndErrors.test_p04_real_permission_errors) ... ok
test_p14_console_encoding_cannot_fail_the_run (test_v2_3_regressions.ExitCodesAndErrors.test_p14_console_encoding_cannot_fail_the_run) ... ok
test_r23_01_failed_write_keeps_the_incomplete_file_and_says_so (test_v2_3_regressions.ExitCodesAndErrors.test_r23_01_failed_write_keeps_the_incomplete_file_and_says_so)
Changed in RC2: RC1 deleted the incomplete file by path, which was unsafe. ... ok
test_success_and_structural_issue (test_v2_3_regressions.ExitCodesAndErrors.test_success_and_structural_issue) ... ok
test_undecodable_input_name_still_gives_valid_json (test_v2_3_regressions.ExitCodesAndErrors.test_undecodable_input_name_still_gives_valid_json) ... ok
test_unexpected_error_is_not_reported_as_a_validation_result (test_v2_3_regressions.ExitCodesAndErrors.test_unexpected_error_is_not_reported_as_a_validation_result) ... ok
test_failure_to_create_the_file_does_not_mention_an_incomplete_file (test_v2_3_regressions.FailedWriteWithConcurrentReplacement.test_failure_to_create_the_file_does_not_mention_an_incomplete_file) ... ok
test_r23_01_replacement_file_survives (test_v2_3_regressions.FailedWriteWithConcurrentReplacement.test_r23_01_replacement_file_survives) ... ok
test_r23_01_whole_run_reports_failure_and_deletes_nothing (test_v2_3_regressions.FailedWriteWithConcurrentReplacement.test_r23_01_whole_run_reports_failure_and_deletes_nothing) ... ok
test_exact_bounds (test_v2_3_regressions.IntervalContract.test_exact_bounds) ... ok
test_non_ascii_date_gets_the_format_message (test_v2_3_regressions.IntervalContract.test_non_ascii_date_gets_the_format_message) ... ok
test_dangling_symlink_is_not_followed (test_v2_3_regressions.OutputSafety.test_dangling_symlink_is_not_followed) ... ok
test_existing_output_is_refused_before_validation_starts (test_v2_3_regressions.OutputSafety.test_existing_output_is_refused_before_validation_starts) ... ok
test_file_appearing_during_validation_is_preserved (test_v2_3_regressions.OutputSafety.test_file_appearing_during_validation_is_preserved) ... ok
test_p02_hard_link_to_input (test_v2_3_regressions.OutputSafety.test_p02_hard_link_to_input) ... ok
test_p02_input_given_as_symlink (test_v2_3_regressions.OutputSafety.test_p02_input_given_as_symlink) ... ok
test_p02_same_path (test_v2_3_regressions.OutputSafety.test_p02_same_path) ... ok
test_p02_symlink_to_input (test_v2_3_regressions.OutputSafety.test_p02_symlink_to_input) ... ok
test_p03_existing_directory_is_refused (test_v2_3_regressions.OutputSafety.test_p03_existing_directory_is_refused) ... ok
test_p03_existing_file_is_preserved (test_v2_3_regressions.OutputSafety.test_p03_existing_file_is_preserved) ... ok
test_second_run_with_default_name_is_refused (test_v2_3_regressions.OutputSafety.test_second_run_with_default_name_is_refused) ... ok
test_write_new_file_itself_is_exclusive (test_v2_3_regressions.OutputSafety.test_write_new_file_itself_is_exclusive) ... ok
test_error_in_first_record_points_after_the_header (test_v2_3_regressions.StrictParsing.test_error_in_first_record_points_after_the_header) ... ok
test_legal_line_break_in_field_is_a_warning_not_an_issue (test_v2_3_regressions.StrictParsing.test_legal_line_break_in_field_is_a_warning_not_an_issue) ... ok
test_malformed_header_is_rejected (test_v2_3_regressions.StrictParsing.test_malformed_header_is_rejected) ... ok
test_nul_is_rejected_on_every_python_version (test_v2_3_regressions.StrictParsing.test_nul_is_rejected_on_every_python_version) ... ok
test_p01_cli_reports_malformed_csv_as_validation_failure (test_v2_3_regressions.StrictParsing.test_p01_cli_reports_malformed_csv_as_validation_failure) ... ok
test_p01_hidden_lines_do_not_pass_the_expected_count (test_v2_3_regressions.StrictParsing.test_p01_hidden_lines_do_not_pass_the_expected_count) ... ok
test_p01_text_after_closing_quote_is_rejected (test_v2_3_regressions.StrictParsing.test_p01_text_after_closing_quote_is_rejected) ... ok
test_p01_unterminated_quote_is_rejected (test_v2_3_regressions.StrictParsing.test_p01_unterminated_quote_is_rejected) ... ok
test_valid_quoting_is_preserved (test_v2_3_regressions.StrictParsing.test_valid_quoting_is_preserved) ... ok
test_p09_main_block_is_last_in_every_test_file (test_v2_3_regressions.TestEntryPoints.test_p09_main_block_is_last_in_every_test_file) ... ok
test_adjacent_inversion (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_adjacent_inversion) ... ok
test_bad_dates (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_bad_dates) ... ok
test_cli (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_cli) ... ok
test_confidence (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_confidence) ... ok
test_count (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_count) ... ok
test_counts_unknown (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_counts_unknown) ... ok
test_duplicate (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_duplicate) ... ok
test_empty (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_empty) ... ok
test_id_sequence (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_id_sequence) ... ok
test_invalid_encoding (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_invalid_encoding) ... ok
test_max_date (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_max_date) ... ok
test_midnight_overlap_both_directions (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_midnight_overlap_both_directions) ... ok
test_missing_field (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_missing_field) ... ok
test_next_link (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_next_link) ... ok
test_nonadjacent_inversion (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_nonadjacent_inversion) ... ok
test_nonadjacent_witness_when_adjacent_is_peak (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_nonadjacent_witness_when_adjacent_is_peak) ... ok
test_previous_link (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_previous_link) ... ok
test_region_whitespace (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_region_whitespace) ... ok
test_schema (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_schema) ... ok
test_sequence_order (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_sequence_order) ... ok
test_ties (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_ties) ... ok
test_valid_and_hashes (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_valid_and_hashes) ... ok

----------------------------------------------------------------------
Ran 102 tests in 45.118s

OK

~~~

### probes-rc1.json
SHA-256: `13cc49873a45a5d1258b095c20b4207d5cc375d545e64512db8179ef6e8bebba` · 1,636 bytes

~~~json
{
  "P01_585_plus_100_lines": {
    "exit": 1,
    "record_count": 0,
    "issue_counts": {
      "csv_parse_error": 1,
      "empty_dataset": 1,
      "schema": 1,
      "unexpected_record_count": 1
    },
    "passed": true
  },
  "P02_hardlink": {
    "exit": 2,
    "input_preserved": true,
    "passed": true
  },
  "P03_existing": {
    "exit": 2,
    "existing_preserved": true,
    "passed": true
  },
  "legal_multiline": {
    "exit": 0,
    "warnings": [
      {
        "type": "embedded_line_break",
        "id": "CSNRRM-OBS-0001"
      }
    ],
    "issue_counts": {},
    "passed": true
  },
  "nul": {
    "exit": 1,
    "issue_counts": {
      "csv_parse_error": 1,
      "empty_dataset": 1,
      "schema": 1
    },
    "passed": true
  },
  "P05_empty_cutoff": {
    "exit": 2,
    "passed": true
  },
  "P11_cutoff_forwarded": {
    "exit": 1,
    "issue_counts": {
      "date_after_max_date": 1
    },
    "passed": true
  },
  "new_concurrent_cleanup_race": {
    "simulated_error": "simulated disk write failure after concurrent replacement",
    "replacement_file_survived": false,
    "valuable_bytes_lost_from_original_and_destination": true,
    "original_created_file_exists_at_moved_path": true,
    "expected_safe": true,
    "passed": false
  },
  "new_warning_log_boundary": {
    "exit": 1,
    "issue_counts": {
      "id_sequence": 1
    },
    "stderr": "warning: embedded_line_break in record bad-id\nFAKE: message\n",
    "unescaped_injected_line": true,
    "passed": false
  },
  "independent_time_oracle": {
    "seed": 76130,
    "count": 1200,
    "mismatches": [],
    "passed": true
  }
}

~~~

### probes-rc2.json
SHA-256: `ff0a001679285f17c9e83e67610a5753b879d3c943e41fbc9c67fca8fd3050c9` · 1,638 bytes

~~~json
{
  "P01_585_plus_100_lines": {
    "exit": 1,
    "record_count": 0,
    "issue_counts": {
      "csv_parse_error": 1,
      "empty_dataset": 1,
      "schema": 1,
      "unexpected_record_count": 1
    },
    "passed": true
  },
  "P02_hardlink": {
    "exit": 2,
    "input_preserved": true,
    "passed": true
  },
  "P03_existing": {
    "exit": 2,
    "existing_preserved": true,
    "passed": true
  },
  "legal_multiline": {
    "exit": 0,
    "warnings": [
      {
        "type": "embedded_line_break",
        "id": "CSNRRM-OBS-0001"
      }
    ],
    "issue_counts": {},
    "passed": true
  },
  "nul": {
    "exit": 1,
    "issue_counts": {
      "csv_parse_error": 1,
      "empty_dataset": 1,
      "schema": 1
    },
    "passed": true
  },
  "P05_empty_cutoff": {
    "exit": 2,
    "passed": true
  },
  "P11_cutoff_forwarded": {
    "exit": 1,
    "issue_counts": {
      "date_after_max_date": 1
    },
    "passed": true
  },
  "new_concurrent_cleanup_race": {
    "simulated_error": "simulated disk write failure after concurrent replacement",
    "replacement_file_survived": true,
    "valuable_bytes_lost_from_original_and_destination": false,
    "original_created_file_exists_at_moved_path": true,
    "expected_safe": true,
    "passed": true
  },
  "new_warning_log_boundary": {
    "exit": 1,
    "issue_counts": {
      "id_sequence": 1
    },
    "stderr": "warning: embedded_line_break in record 'bad-id\\nFAKE: message'\n",
    "unescaped_injected_line": false,
    "passed": true
  },
  "independent_time_oracle": {
    "seed": 76130,
    "count": 1200,
    "mismatches": [],
    "passed": true
  }
}

~~~

### probes-rc2.stderr
SHA-256: `f2a98f3e8b6f66fdf03c7b56b8f7f56d1e5d6ce7fb7fbeac36389b68a8354b93` · 111 bytes

~~~text
error: writing failed; an incomplete file may remain at '/tmp/tmpcezhcxv6/race.json'; it is not a valid result

~~~

### validation.log
SHA-256: `fc7cab7704e6403c37cf0571235ff0d0623301ec8eee7f103e0c5347b6e6bbba` · 521 bytes

~~~text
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
Saved: /workspace/scratch/cc4e814a6675/rc2-review-vsERQw/review-evidence/validation_result_v2_3.json

~~~

### validation_result_v2_3.json
SHA-256: `38595ff0d302fb08fe5fbea1699c065221fbb592186831a91d63ff266b60022c` · 4,775 bytes

~~~json
{
  "validator_version": "2.3.0",
  "source_file": "representative_observation_sample.csv",
  "sha256": "745beb502ee5ed4641ce1b4226315b45973effec304ba965e9513ad7292dfa13",
  "validator_sha256": "d51355c3c2bd9f410d6169ba4e147ae0c3776695d8423f407d44d16817dcb4b6",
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
  "warnings": [],
  "interpretation": "Structural checks on this public CSV only. Row-derived IDs and links do not prove continuity in the private archive. Interval overlap is not an ordering error. No private-original, clinical, or ground-truth verification."
}

~~~

### comparison.json
SHA-256: `ec77ce3059ddc31661168f05df2f08fde70900f7b7f0d31e02f32f72ccb6ad6a` · 3,158 bytes

~~~json
{
  "runtime": {
    "python": "3.12.16",
    "platform": "Linux-6.18.64-x86_64-with-glibc2.41"
  },
  "sha256": {
    "v2.2": "d5f79ffbbfc648e1c1b8f3e8eda95b88290e68600edc7ccf1604eb71364b2e5d",
    "v2.3": "d51355c3c2bd9f410d6169ba4e147ae0c3776695d8423f407d44d16817dcb4b6",
    "public_csv": "745beb502ee5ed4641ce1b4226315b45973effec304ba965e9513ad7292dfa13"
  },
  "ignored_fields": [
    "runtime",
    "validator_sha256",
    "validator_version"
  ],
  "source": {
    "interval_function_identical": true,
    "record_checks_and_temporal_logic_identical": true
  },
  "public_csv": {
    "expected_count_585": {
      "record_count": [
        585,
        585
      ],
      "issue_total": [
        0,
        0
      ],
      "differing_v2.2_fields": [],
      "fields_only_in_v2.3": [
        "warnings"
      ],
      "v2.3_warnings": 0,
      "counts": {
        "v2.2": {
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
        "v2.3": {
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
        }
      }
    },
    "no_options": {
      "record_count": [
        585,
        585
      ],
      "issue_total": [
        0,
        0
      ],
      "differing_v2.2_fields": [],
      "fields_only_in_v2.3": [
        "warnings"
      ],
      "v2.3_warnings": 0
    },
    "max_date_2020-01-01": {
      "record_count": [
        585,
        585
      ],
      "issue_total": [
        299,
        299
      ],
      "differing_v2.2_fields": [],
      "fields_only_in_v2.3": [
        "warnings"
      ],
      "v2.3_warnings": 0
    }
  },
  "checked_in_reference_json": {
    "sha256": "b5417f43472a65e6a931edbdd5ad4cc11ce531c2a313a6e5acda415d0f295224",
    "differing_fields": []
  },
  "synthetic": {
    "seed": 20261230,
    "cases": 5000,
    "cases_without_issues": 107,
    "cases_per_issue_type": {
      "date_after_max_date": 1832,
      "date_interval_exceeds_max_date": 1100,
      "definite_chronological_inversion": 3985,
      "duplicate_id": 30,
      "id_sequence": 170,
      "invalid_confidence_level": 146,
      "invalid_timestamp": 1393,
      "missing_or_extra_field": 743,
      "next_link": 279,
      "nonadjacent_chronological_inversion": 3638,
      "noncanonical_region_whitespace": 4159,
      "previous_link": 285,
      "sequence_order": 166,
      "unexpected_record_count": 2288
    },
    "mismatch_count": 0,
    "mismatches": []
  },
  "behaviour_preserved": true
}

~~~

### behavior-probes.json
SHA-256: `390360a222b756b3397661c03d3fa3f58b91b2ca664d88a96f3356e87028bac6` · 3,851 bytes

~~~json
{
  "runtime": {
    "python": "3.12.16",
    "platform": "Linux-6.18.64-x86_64-with-glibc2.41"
  },
  "all_as_listed": true,
  "probes": {
    "control: valid CSV": {
      "v2.2": {
        "exit_code": 0,
        "traceback": false,
        "input_preserved": true,
        "issue_counts": {},
        "last_stderr_line": ""
      },
      "v2.3": {
        "exit_code": 0,
        "traceback": false,
        "input_preserved": true,
        "issue_counts": {},
        "last_stderr_line": ""
      }
    },
    "P01 unterminated quote hides 100 lines, expected count 1": {
      "v2.2": {
        "exit_code": 0,
        "traceback": false,
        "input_preserved": true,
        "issue_counts": {},
        "last_stderr_line": ""
      },
      "v2.3": {
        "exit_code": 1,
        "traceback": false,
        "input_preserved": true,
        "issue_counts": {
          "csv_parse_error": 1,
          "empty_dataset": 1,
          "schema": 1,
          "unexpected_record_count": 1
        },
        "last_stderr_line": ""
      }
    },
    "P02 output is a hard link to the input": {
      "v2.2": {
        "exit_code": 0,
        "traceback": false,
        "input_preserved": false,
        "last_stderr_line": ""
      },
      "v2.3": {
        "exit_code": 2,
        "traceback": false,
        "input_preserved": true,
        "last_stderr_line": "validate_csnrrm_v2_3.py: error: --output cannot overwrite input CSV (same file, including links)"
      }
    },
    "P03 output file already exists": {
      "v2.2": {
        "exit_code": 0,
        "traceback": false,
        "input_preserved": true,
        "existing_file_preserved": false,
        "last_stderr_line": ""
      },
      "v2.3": {
        "exit_code": 2,
        "traceback": false,
        "input_preserved": true,
        "existing_file_preserved": true,
        "last_stderr_line": "validate_csnrrm_v2_3.py: error: --output already exists; choose a new file name"
      }
    },
    "P04 output directory is missing": {
      "v2.2": {
        "exit_code": 1,
        "traceback": true,
        "input_preserved": true,
        "last_stderr_line": "FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/missing/out.json'"
      },
      "v2.3": {
        "exit_code": 3,
        "traceback": false,
        "input_preserved": true,
        "last_stderr_line": "error: output directory does not exist: <tmp>/missing"
      }
    },
    "P05 empty --max-date": {
      "v2.2": {
        "exit_code": 0,
        "traceback": false,
        "input_preserved": true,
        "issue_counts": {},
        "last_stderr_line": ""
      },
      "v2.3": {
        "exit_code": 2,
        "traceback": false,
        "input_preserved": true,
        "last_stderr_line": "validate_csnrrm_v2_3.py: error: --max-date must be a valid YYYY-MM-DD"
      }
    },
    "P11 cutoff earlier than the record (control)": {
      "v2.2": {
        "exit_code": 1,
        "traceback": false,
        "input_preserved": true,
        "issue_counts": {
          "date_after_max_date": 1
        },
        "last_stderr_line": ""
      },
      "v2.3": {
        "exit_code": 1,
        "traceback": false,
        "input_preserved": true,
        "issue_counts": {
          "date_after_max_date": 1
        },
        "last_stderr_line": ""
      }
    },
    "P14 non-ASCII output name on a cp1252 console": {
      "v2.2": {
        "exit_code": 1,
        "traceback": true,
        "input_preserved": true,
        "issue_counts": {},
        "last_stderr_line": "UnicodeEncodeError: 'charmap' codec can't encode characters in position 17-18: character maps to <undefined>"
      },
      "v2.3": {
        "exit_code": 0,
        "traceback": false,
        "input_preserved": true,
        "issue_counts": {},
        "last_stderr_line": ""
      }
    }
  }
}

~~~

### mutation.log
SHA-256: `45ba462d7ceadff4d2e3281a54ab5542c2707ab30896fa5a5a81e8ad73e5064b` · 10,856 bytes

~~~text
Baseline: PASS (95 tests passed)
ok  [A] KILLED   adjacent inversion > to >= -- failures=6; first: test_midnight_overlap_both_directions
ok  [A] KILLED   adjacent overlap inclusive to strict -- failures=1; first: test_midnight_overlap_both_directions
ok  [A] KILLED   nonadjacent > to >= -- failures=1; first: test_nonadjacent_equal_boundary_is_not_inversion
ok  [A] KILLED   nonadjacent candidate > to >= -- failures=1; first: test_equal_latest_start_keeps_first_witness
ok  [A] KILLED   global overlap inclusive to strict -- failures=4; first: test_midnight_overlap_both_directions
ok  [A] KILLED   drop previous_link check -- failures=1; first: test_previous_link
ok  [A] KILLED   drop next_link check -- failures=1; first: test_next_link
ok  [A] KILLED   drop sequence_order check -- failures=1; first: test_sequence_order
ok  [A] KILLED   drop id_sequence check -- failures=10; first: test_id_sequence
ok  [A] KILLED   drop duplicate_id check -- failures=2; first: test_duplicate
ok  [A] KILLED   drop schema check -- failures=1; first: test_schema
ok  [A] KILLED   drop max_date after check -- failures=3; first: test_max_date
ok  [A] KILLED   drop max_date interval straddle -- failures=1; first: test_max_date
ok  [A] KILLED   drop missing_or_extra_field -- failures=4; first: test_missing_field
ok  [A] KILLED   confidence set add unknown -- failures=1; first: test_confidence
ok  [A] KILLED   year range 1..9998 to 0..9999 -- failures=1; first: test_year_zero_and_9999_report_validator_message
ok  [A] KILLED   year-only requires unknown drop -- failures=1; first: test_bad_dates
ok  [A] KILLED   unknown_region case insensitive to sensitive -- errors=1; first: test_counts_unknown
ok  [A] KILLED   tie both sites to starts equal -- failures=3; first: test_midnight_overlap_both_directions
ok  [A] KILLED   drop empty_dataset -- failures=1; first: test_empty
ok  [A] KILLED   drop expected_count -- failures=2; first: test_cli
ok  [A] KILLED   drop confidence tally -- errors=1; first: test_valid_and_hashes
ok  [A] KILLED   drop year_only tally -- errors=1; first: test_counts_unknown
ok  [A] KILLED   drop unknown_time tally -- errors=1; first: test_counts_unknown
ok  [A] KILLED   replace csv sha256 -- failures=1; first: test_valid_and_hashes
ok  [A] KILLED   replace validator sha256 -- failures=1; first: test_valid_and_hashes
ok  [A] KILLED   drop ambiguous append -- failures=2; first: test_midnight_overlap_both_directions
ok  [A] KILLED   drop exact ties count -- failures=2; first: test_ties
ok  [A] KILLED   drop whitespace region check -- failures=1; first: test_region_whitespace
ok  [A] KILLED   drop invalid encoding issue -- failures=1; first: test_invalid_encoding
ok  [B] KILLED   X01 adjacent None-skip continue->pass -- errors=5; first: test_all_rows_invalid
ok  [B] KILLED   X02 nonadj candidate None guard removed -- errors=1; first: test_invalid_first_and_last_rows
ok  [B] KILLED   X03 nonadj bounds None guard removed -- errors=1; first: test_invalid_row_after_two_valid_rows
ok  [B] KILLED   X04 global a None skip removed -- errors=3; first: test_invalid_first_and_last_rows
ok  [B] KILLED   X05 global b None guard removed -- errors=4; first: test_invalid_first_and_last_rows
ok  [B] KILLED   X06 global overlap drops a[0]<=b[1] clause -- failures=2; first: test_definite_inversion_is_not_counted_as_overlap
ok  [B] KILLED   X07 global tie requires only a[0]==b[0] in tie-count -- failures=2; first: test_point_vs_containing_day_is_overlap_not_exact_tie
ok  [B] SURVIVED X08 short-row isinstance guard removed -- expected, equivalent: DictReader gives each of the ten columns a str or None, and both versions flag None and blank text.
ok  [B] KILLED   X09 extra-field detection (None in row) removed -- failures=1; first: test_extra_field
ok  [B] KILLED   X10 year-only count regex ASCII->\d -- failures=1; first: test_year_only_count_ignores_non_ascii_digit_year
ok  [B] KILLED   X11 year-only interval regex fullmatch->match -- failures=33, errors=3; first: test_documented_range_includes_0001_to_0999
ok  [B] KILLED   X12 time regex ASCII->\d -- failures=1; first: test_mixed_ascii_and_non_ascii_digit_time_rejected
ok  [B] KILLED   X13 date regex ASCII->\d (canonical check backstops) -- failures=1; first: test_non_ascii_date_gets_the_format_message
ok  [B] KILLED   X14 day end -1us -> -1s (equiv at 1s granularity?) -- failures=1; first: test_exact_bounds
ok  [B] KILLED   X15 year-only end -1us -> -1s -- failures=1; first: test_exact_bounds
ok  [B] KILLED   X16 report record_count -> 0 -- failures=1; first: test_report_fields
ok  [B] KILLED   X17 report ambiguous pair list -> [] -- failures=1; first: test_report_fields
ok  [B] KILLED   X18 report max_date param -> None -- failures=2; first: test_report_fields
ok  [B] KILLED   X19 report columns -> [] -- failures=1; first: test_report_fields
ok  [B] SURVIVED X20 except drops OverflowError (reachable?) -- expected, equivalent: Years are limited to 1..9998, so adding one day or one year cannot overflow; the branch is defensive.
ok  [B] SURVIVED X21 remove canonical-date backstop -- expected, equivalent: The ASCII ####-##-## pattern plus strptime already implies the canonical spelling.
ok  [B] KILLED   X22 cutoff end-of-day -> start-of-day -- failures=1; first: test_max_date_boundaries
ok  [B] KILLED   X23 interval invalid_timestamp detail dropped -- errors=1; first: test_issue_payloads
ok  [B] KILLED   X24 unknown_region startswith -> == -- errors=2; first: test_counts_unknown
ok  [B] KILLED   X25 exit code always 0 -- failures=13; first: test_cli
ok  [B] KILLED   X26 adjacent loop range start 1->2 -- failures=4; first: test_adjacent_inversion
ok  [B] KILLED   X27 nonadj threshold i>=2 -> i>=3 -- failures=4; first: test_nonadjacent_inversion
ok  [B] KILLED   X28 nonadj uses intervals[i-1] -- failures=2; first: test_nonadjacent_inversion
ok  [B] KILLED   X29 duplicate-id report id dropped -- failures=1; first: test_duplicate_id_payload
ok  [B] KILLED   X30 sequence_order compare str(i+1)->str(i) -- failures=22; first: test_cli
ok  [B] KILLED   X31 invalid_confidence value field dropped -- failures=1; first: test_issue_payloads
ok  [B] KILLED   X32 year-only requires unknown time: raise->pass -- failures=1; first: test_bad_dates
ok  [C] KILLED   C01 drop strict parsing -- failures=6; first: test_error_in_first_record_points_after_the_header
ok  [C] KILLED   C02 drop NUL rejection -- failures=1; first: test_nul_is_rejected_on_every_python_version
ok  [C] KILLED   C03 drop warning for LF -- failures=8; first: test_r23_02_record_id_cannot_forge_or_control_console_lines
ok  [C] KILLED   C04 drop warning for CR -- failures=2; first: test_legal_line_break_in_field_is_a_warning_not_an_issue
ok  [C] KILLED   C05 report no warnings -- failures=12; first: test_r23_02_record_id_cannot_forge_or_control_console_lines
ok  [C] KILLED   C06 parse error keeps partial rows -- failures=2; first: test_p01_hidden_lines_do_not_pass_the_expected_count
ok  [C] KILLED   C07 last-line tracking dropped -- failures=1; first: test_p01_hidden_lines_do_not_pass_the_expected_count
ok  [C] KILLED   C08 header line tracking dropped -- failures=1; first: test_error_in_first_record_points_after_the_header
ok  [C] KILLED   C09 exclusive create to overwrite -- failures=2; first: test_file_appearing_during_validation_is_preserved
ok  [C] KILLED   C10 delete by path after failed write (R23-01) -- failures=3, errors=1; first: test_r23_01_failed_write_keeps_the_incomplete_file_and_says_so
ok  [C] KILLED   C11 drop same-file check -- failures=3; first: test_p02_hard_link_to_input
ok  [C] KILLED   C12 same-file check back to path equality -- failures=1; first: test_p02_hard_link_to_input
ok  [C] KILLED   C13 drop early existing-output check -- failures=1; first: test_existing_output_is_refused_before_validation_starts
ok  [C] KILLED   C14 existing check follows links -- failures=1; first: test_existing_output_is_refused_before_validation_starts
ok  [C] KILLED   C15 drop missing-directory check -- failures=1; first: test_p04_missing_output_directory
ok  [C] KILLED   C16 empty max-date ignored again (P05) -- failures=2; first: test_p05_empty_or_blank_max_date_is_rejected
ok  [C] KILLED   C17 cutoff not forwarded (P11) -- failures=1; first: test_p11_cli_forwards_cutoff_to_validation
ok  [C] KILLED   C18 expected count not forwarded -- failures=1; first: test_cli
ok  [C] KILLED   C19 OSError handler returns 1 -- failures=5; first: test_p04_read_failure
ok  [C] KILLED   C20 missing directory returns 1 -- failures=1; first: test_p04_missing_output_directory
ok  [C] KILLED   C21 internal error returns 1 -- failures=1; first: test_unexpected_error_is_not_reported_as_a_validation_result
ok  [C] KILLED   C22 internal error returns 0 -- failures=1; first: test_unexpected_error_is_not_reported_as_a_validation_result
ok  [C] KILLED   C23 drop console encoding fallback -- failures=1; first: test_p14_console_encoding_cannot_fail_the_run
ok  [C] KILLED   C24 console failure not caught -- failures=1; first: test_console_failure_after_saving_keeps_the_validation_exit_code
ok  [C] KILLED   C25 file-name bytes crash JSON encoding -- failures=1; first: test_undecodable_input_name_still_gives_valid_json
ok  [C] KILLED   C26 late FileExistsError not handled -- failures=1; first: test_file_appearing_during_validation_is_preserved
ok  [C] KILLED   C27 warnings not printed -- failures=10; first: test_r23_02_record_id_cannot_forge_or_control_console_lines
ok  [C] KILLED   C28 noncanonical max-date accepted -- failures=1; first: test_cli_argument_guards
ok  [C] KILLED   C29 expected-count lower bound dropped -- failures=1; first: test_cli_argument_guards
ok  [C] KILLED   C30 missing input not refused -- failures=1; first: test_missing_input_is_a_usage_error
ok  [C] KILLED   C31 failed write swallowed -- failures=4; first: test_r23_01_failed_write_keeps_the_incomplete_file_and_says_so
ok  [C] KILLED   C32 incomplete file not mentioned -- failures=3; first: test_r23_01_failed_write_keeps_the_incomplete_file_and_says_so
ok  [C] KILLED   C33 record ID printed raw (R23-02) -- failures=10; first: test_r23_02_record_id_cannot_forge_or_control_console_lines
ok  [C] KILLED   C34 record ID escaped as JSON only -- failures=10; first: test_r23_02_record_id_cannot_forge_or_control_console_lines
ok  [C] KILLED   C35 warning ID altered in the JSON -- failures=12; first: test_r23_02_record_id_cannot_forge_or_control_console_lines
set A: mutants=30 killed=30 survived=0 timeout=0 invalid=0 skipped=0 declared_equivalent=0
set B: mutants=32 killed=29 survived=3 timeout=0 invalid=0 skipped=0 declared_equivalent=3
set C: mutants=35 killed=35 survived=0 timeout=0 invalid=0 skipped=0 declared_equivalent=0
set all: mutants=97 killed=94 survived=3 timeout=0 invalid=0 skipped=0 declared_equivalent=3
unexpected outcomes: 0; exit code 0

~~~

### equivalence-full-3.12.json
SHA-256: `3c5f86225bda56ad1ddb1421098e4f3fcfc861e40697bd0551949b34e18d9123` · 2,123 bytes

~~~json
{
  "python": "3.12.16",
  "platform": "Linux-6.18.64-x86_64-with-glibc2.41",
  "validator_sha256": "d51355c3c2bd9f410d6169ba4e147ae0c3776695d8423f407d44d16817dcb4b6",
  "mutants": {
    "X08": {
      "name": "X08 short-row isinstance guard removed",
      "original_text": "any(not isinstance(row.get(k), str) or not row.get(k, '').strip() for k in FIELDS)",
      "mutated_text": "any(not (row.get(k) or '').strip() for k in FIELDS)"
    },
    "X20": {
      "name": "X20 except drops OverflowError (reachable?)",
      "original_text": "except (ValueError, OverflowError) as exc:",
      "mutated_text": "except ValueError as exc:"
    },
    "X21": {
      "name": "X21 remove canonical-date backstop",
      "original_text": "    if f'{day.year:04d}-{day.month:02d}-{day.day:02d}' != date:\n        raise ValueError('invalid canonical date')\n",
      "mutated_text": ""
    }
  },
  "interval_inputs": {
    "all 4-digit years": 10000,
    "all real dates": 3652059,
    "all month-day spellings, 9 years": 90000,
    "all time spellings": 1000000
  },
  "interval_outcomes": {
    "ValueError: year outside supported range 0001..9998": 732,
    "accepted": 3750650,
    "ValueError: invalid calendar date": 87077,
    "ValueError: invalid clock time": 913600
  },
  "overflow_errors": 0,
  "canonical_backstop_triggered": 0,
  "random_csv_cases": 20000,
  "seed": 20261230,
  "field_value_types": {
    "str": 528514,
    "NoneType": 69536
  },
  "random_cases_per_issue_type": {
    "date_after_max_date": 5309,
    "date_interval_exceeds_max_date": 443,
    "definite_chronological_inversion": 1400,
    "duplicate_id": 426,
    "id_sequence": 4369,
    "invalid_confidence_level": 11403,
    "invalid_timestamp": 18001,
    "missing_or_extra_field": 17500,
    "next_link": 10960,
    "nonadjacent_chronological_inversion": 1183,
    "noncanonical_region_whitespace": 1863,
    "previous_link": 10535,
    "schema": 5916,
    "sequence_order": 7490
  },
  "public_csv_same_report": {
    "X08": true,
    "X20": true,
    "X21": true
  },
  "difference_count": 0,
  "differences": [],
  "no_difference": true
}

~~~


### Windows founder-run evidence: windows_test.log
SHA-256: `03e9b787a98e1695bc05f960c830ad65192314ace0d7804a0a27dca0db135bc6` · 12,910 bytes

~~~text
test_documented_range_includes_0001_to_0999 (test_audit_bug_repro.YearBelow1000.test_documented_range_includes_0001_to_0999) ... ok
test_bom_input_accepted (test_audit_new.GapClosers.test_bom_input_accepted) ... ok
test_cli_argument_guards (test_audit_new.GapClosers.test_cli_argument_guards) ... ok
test_day_interval_does_not_reach_next_midnight (test_audit_new.GapClosers.test_day_interval_does_not_reach_next_midnight) ... ok
test_input_regex_strictness (test_audit_new.GapClosers.test_input_regex_strictness) ... ok
test_invalid_timestamp_reported_through_validate (test_audit_new.GapClosers.test_invalid_timestamp_reported_through_validate) ... ok
test_lowercase_unknown_region_counted (test_audit_new.GapClosers.test_lowercase_unknown_region_counted) ... ok
test_max_date_boundaries (test_audit_new.GapClosers.test_max_date_boundaries) ... ok
test_oversize_field_reports_csv_parse_error (test_audit_new.GapClosers.test_oversize_field_reports_csv_parse_error) ... ok
test_whitespace_only_field_is_missing (test_audit_new.GapClosers.test_whitespace_only_field_is_missing) ... ok
test_nonadjacent_exact_tie_counted_globally_only (test_audit_new.TieSite2.test_nonadjacent_exact_tie_counted_globally_only) ... ok
test_point_vs_containing_day_is_overlap_not_exact_tie (test_audit_new.TieSite2.test_point_vs_containing_day_is_overlap_not_exact_tie) ... ok
test_two_identical_imprecise_intervals_are_not_exact_ties (test_audit_new.TieSite2.test_two_identical_imprecise_intervals_are_not_exact_ties) ... ok
test_year_zero_and_9999_report_validator_message (test_audit_new.YearBoundaryMessage.test_year_zero_and_9999_report_validator_message) ... ok
test_all_rows_invalid (test_claude_2026_11_24.InvalidTimestampNeighbours.test_all_rows_invalid) ... ok
test_invalid_first_and_last_rows (test_claude_2026_11_24.InvalidTimestampNeighbours.test_invalid_first_and_last_rows) ... ok
test_invalid_row_between_valid_rows_does_not_crash_and_is_isolated (test_claude_2026_11_24.InvalidTimestampNeighbours.test_invalid_row_between_valid_rows_does_not_crash_and_is_isolated) ... ok
test_inversion_across_invalid_row_still_reported (test_claude_2026_11_24.InvalidTimestampNeighbours.test_inversion_across_invalid_row_still_reported) ... ok
test_invalid_row_after_two_valid_rows (test_claude_2026_11_24.MoreNoneAndDigitCases.test_invalid_row_after_two_valid_rows) ... ok
test_mixed_ascii_and_non_ascii_digit_time_rejected (test_claude_2026_11_24.MoreNoneAndDigitCases.test_mixed_ascii_and_non_ascii_digit_time_rejected) ... ok
test_definite_inversion_is_not_counted_as_overlap (test_claude_2026_11_24.OverlapCountSemantics.test_definite_inversion_is_not_counted_as_overlap) ... ok
test_nonadjacent_inversion_not_counted_as_overlap (test_claude_2026_11_24.OverlapCountSemantics.test_nonadjacent_inversion_not_counted_as_overlap) ... ok
test_duplicate_id_payload (test_claude_2026_11_24.ReportContent.test_duplicate_id_payload) ... ok
test_issue_payloads (test_claude_2026_11_24.ReportContent.test_issue_payloads) ... ok
test_report_fields (test_claude_2026_11_24.ReportContent.test_report_fields) ... ok
test_extra_field (test_claude_2026_11_24.RowShape.test_extra_field) ... ok
test_short_row (test_claude_2026_11_24.RowShape.test_short_row) ... ok
test_non_ascii_digit_date_rejected_in_validate (test_claude_2026_11_24.UnicodeAndWhitespace.test_non_ascii_digit_date_rejected_in_validate) ... ok
test_non_ascii_digit_time_rejected (test_claude_2026_11_24.UnicodeAndWhitespace.test_non_ascii_digit_time_rejected) ... ok
test_year_only_count_ignores_non_ascii_digit_year (test_claude_2026_11_24.UnicodeAndWhitespace.test_year_only_count_ignores_non_ascii_digit_year) ... ok
test_broken_mutant_is_invalid_not_killed (test_mutation_runner.RunnerExitCodes.test_broken_mutant_is_invalid_not_killed) ... ok
test_failing_baseline_and_empty_selection_give_two (test_mutation_runner.RunnerExitCodes.test_failing_baseline_and_empty_selection_give_two) ... ok
test_hanging_mutant_is_a_timeout_not_killed (test_mutation_runner.RunnerExitCodes.test_hanging_mutant_is_a_timeout_not_killed) ... ok
test_json_report_is_never_overwritten (test_mutation_runner.RunnerExitCodes.test_json_report_is_never_overwritten) ... ok
test_killed_mutant_gives_zero_exit (test_mutation_runner.RunnerExitCodes.test_killed_mutant_gives_zero_exit) ... ok
test_p12_survivor_gives_nonzero_exit (test_mutation_runner.RunnerExitCodes.test_p12_survivor_gives_nonzero_exit) ... ok
test_skipped_mutant_gives_nonzero_exit (test_mutation_runner.RunnerExitCodes.test_skipped_mutant_gives_nonzero_exit) ... ok
test_equal_latest_start_keeps_first_witness (test_v2_1_mutation_gaps.MutationGapTests.test_equal_latest_start_keeps_first_witness) ... ok
test_nonadjacent_equal_boundary_is_not_inversion (test_v2_1_mutation_gaps.MutationGapTests.test_nonadjacent_equal_boundary_is_not_inversion) ... ok
test_unsupported_year_boundaries (test_v2_1_mutation_gaps.MutationGapTests.test_unsupported_year_boundaries) ... ok
test_r23_02_record_id_cannot_forge_or_control_console_lines (test_v2_3_regressions.ConsoleMessages.test_r23_02_record_id_cannot_forge_or_control_console_lines)
The ID is shown escaped on one printable line; the JSON keeps it exactly. ... ok
test_p05_empty_or_blank_max_date_is_rejected (test_v2_3_regressions.CutoffArgument.test_p05_empty_or_blank_max_date_is_rejected) ... ok
test_p11_cli_forwards_cutoff_to_validation (test_v2_3_regressions.CutoffArgument.test_p11_cli_forwards_cutoff_to_validation) ... ok
test_p15_no_cutoff_means_no_future_date_check (test_v2_3_regressions.CutoffArgument.test_p15_no_cutoff_means_no_future_date_check)
Documented scope limit, not a guarantee of plausible dates. ... ok
test_console_failure_after_saving_keeps_the_validation_exit_code (test_v2_3_regressions.ExitCodesAndErrors.test_console_failure_after_saving_keeps_the_validation_exit_code) ... ok
test_missing_input_is_a_usage_error (test_v2_3_regressions.ExitCodesAndErrors.test_missing_input_is_a_usage_error) ... ok
test_p04_missing_output_directory (test_v2_3_regressions.ExitCodesAndErrors.test_p04_missing_output_directory) ... ok
test_p04_read_failure (test_v2_3_regressions.ExitCodesAndErrors.test_p04_read_failure) ... ok
test_p04_real_permission_errors (test_v2_3_regressions.ExitCodesAndErrors.test_p04_real_permission_errors) ... skipped 'needs POSIX permissions and a non-root user'
test_p14_console_encoding_cannot_fail_the_run (test_v2_3_regressions.ExitCodesAndErrors.test_p14_console_encoding_cannot_fail_the_run) ... ok
test_r23_01_failed_write_keeps_the_incomplete_file_and_says_so (test_v2_3_regressions.ExitCodesAndErrors.test_r23_01_failed_write_keeps_the_incomplete_file_and_says_so)
Changed in RC2: RC1 deleted the incomplete file by path, which was unsafe. ... skipped 'uses a POSIX file-size limit'
test_success_and_structural_issue (test_v2_3_regressions.ExitCodesAndErrors.test_success_and_structural_issue) ... ok
test_undecodable_input_name_still_gives_valid_json (test_v2_3_regressions.ExitCodesAndErrors.test_undecodable_input_name_still_gives_valid_json) ... skipped 'needs byte file names'
test_unexpected_error_is_not_reported_as_a_validation_result (test_v2_3_regressions.ExitCodesAndErrors.test_unexpected_error_is_not_reported_as_a_validation_result) ... ok
test_failure_to_create_the_file_does_not_mention_an_incomplete_file (test_v2_3_regressions.FailedWriteWithConcurrentReplacement.test_failure_to_create_the_file_does_not_mention_an_incomplete_file) ... ok
test_r23_01_replacement_file_survives (test_v2_3_regressions.FailedWriteWithConcurrentReplacement.test_r23_01_replacement_file_survives) ... ok
test_r23_01_whole_run_reports_failure_and_deletes_nothing (test_v2_3_regressions.FailedWriteWithConcurrentReplacement.test_r23_01_whole_run_reports_failure_and_deletes_nothing) ... ok
test_exact_bounds (test_v2_3_regressions.IntervalContract.test_exact_bounds) ... ok
test_non_ascii_date_gets_the_format_message (test_v2_3_regressions.IntervalContract.test_non_ascii_date_gets_the_format_message) ... ok
test_dangling_symlink_is_not_followed (test_v2_3_regressions.OutputSafety.test_dangling_symlink_is_not_followed) ... ok
test_existing_output_is_refused_before_validation_starts (test_v2_3_regressions.OutputSafety.test_existing_output_is_refused_before_validation_starts) ... ok
test_file_appearing_during_validation_is_preserved (test_v2_3_regressions.OutputSafety.test_file_appearing_during_validation_is_preserved) ... ok
test_p02_hard_link_to_input (test_v2_3_regressions.OutputSafety.test_p02_hard_link_to_input) ... ok
test_p02_input_given_as_symlink (test_v2_3_regressions.OutputSafety.test_p02_input_given_as_symlink) ... ok
test_p02_same_path (test_v2_3_regressions.OutputSafety.test_p02_same_path) ... ok
test_p02_symlink_to_input (test_v2_3_regressions.OutputSafety.test_p02_symlink_to_input) ... ok
test_p03_existing_directory_is_refused (test_v2_3_regressions.OutputSafety.test_p03_existing_directory_is_refused) ... ok
test_p03_existing_file_is_preserved (test_v2_3_regressions.OutputSafety.test_p03_existing_file_is_preserved) ... ok
test_second_run_with_default_name_is_refused (test_v2_3_regressions.OutputSafety.test_second_run_with_default_name_is_refused) ... ok
test_write_new_file_itself_is_exclusive (test_v2_3_regressions.OutputSafety.test_write_new_file_itself_is_exclusive) ... ok
test_error_in_first_record_points_after_the_header (test_v2_3_regressions.StrictParsing.test_error_in_first_record_points_after_the_header) ... ok
test_legal_line_break_in_field_is_a_warning_not_an_issue (test_v2_3_regressions.StrictParsing.test_legal_line_break_in_field_is_a_warning_not_an_issue) ... ok
test_malformed_header_is_rejected (test_v2_3_regressions.StrictParsing.test_malformed_header_is_rejected) ... ok
test_nul_is_rejected_on_every_python_version (test_v2_3_regressions.StrictParsing.test_nul_is_rejected_on_every_python_version) ... ok
test_p01_cli_reports_malformed_csv_as_validation_failure (test_v2_3_regressions.StrictParsing.test_p01_cli_reports_malformed_csv_as_validation_failure) ... ok
test_p01_hidden_lines_do_not_pass_the_expected_count (test_v2_3_regressions.StrictParsing.test_p01_hidden_lines_do_not_pass_the_expected_count) ... ok
test_p01_text_after_closing_quote_is_rejected (test_v2_3_regressions.StrictParsing.test_p01_text_after_closing_quote_is_rejected) ... ok
test_p01_unterminated_quote_is_rejected (test_v2_3_regressions.StrictParsing.test_p01_unterminated_quote_is_rejected) ... ok
test_valid_quoting_is_preserved (test_v2_3_regressions.StrictParsing.test_valid_quoting_is_preserved) ... ok
test_p09_main_block_is_last_in_every_test_file (test_v2_3_regressions.TestEntryPoints.test_p09_main_block_is_last_in_every_test_file) ... ok
test_adjacent_inversion (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_adjacent_inversion) ... ok
test_bad_dates (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_bad_dates) ... ok
test_cli (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_cli) ... ok
test_confidence (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_confidence) ... ok
test_count (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_count) ... ok
test_counts_unknown (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_counts_unknown) ... ok
test_duplicate (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_duplicate) ... ok
test_empty (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_empty) ... ok
test_id_sequence (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_id_sequence) ... ok
test_invalid_encoding (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_invalid_encoding) ... ok
test_max_date (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_max_date) ... ok
test_midnight_overlap_both_directions (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_midnight_overlap_both_directions) ... ok
test_missing_field (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_missing_field) ... ok
test_next_link (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_next_link) ... ok
test_nonadjacent_inversion (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_nonadjacent_inversion) ... ok
test_nonadjacent_witness_when_adjacent_is_peak (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_nonadjacent_witness_when_adjacent_is_peak) ... ok
test_previous_link (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_previous_link) ... ok
test_region_whitespace (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_region_whitespace) ... ok
test_schema (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_schema) ... ok
test_sequence_order (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_sequence_order) ... ok
test_ties (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_ties) ... ok
test_valid_and_hashes (test_validate_csnrrm_v2_3.ValidatorV21Tests.test_valid_and_hashes) ... ok

----------------------------------------------------------------------
Ran 102 tests in 46.993s

OK (skipped=3)

~~~
