# CS-NRRM Validator v2.3.0 RC3 — ChatGPT targeted cross-review

**Linux review date:** 2026-12-30 KST; **Windows evidence review:** 2026-12-31 KST  
**Founder:** Changhun Shin (신창훈)  
**Status:** PASS WITH LIMITATIONS for the executed Linux scope and the separately founder-executed RC3 Windows unit-test scope. Public release preparation is suitable within those limits; RC3 remains unreleased pending founder approval. The RC2 Windows result is historical and separately labeled.

## 1. Scope and identity

Claude developed RC3 after identifying four console-related exit-code errors in RC2; ChatGPT reproduced all four in an earlier session with unbuffered output. ChatGPT now directly examines the user-supplied RC3 ZIP and previous preserved RC2 in isolated local copies, re-executes the full tests and targeted probes and compares the previous v2.2 behavior. This is AI-assisted technical review, not independent human review, a formal certification, clinical validation, or an exhaustive security audit.

- RC3 ZIP SHA-256: `f62ef77a9db4daf040d0e30983c3ebce00d419bbf310a8f138c0619d6f72ed1b`.
- RC3 validator SHA-256: `5382b69d9e8c40851d94bf682ea45057c71e2e943681fa8f98872e00c5402ec7`.
- RC2 ZIP SHA-256: `942e833a8cfec68b991829529f56c1b0564abbba583d102b4905fc624d89fc67`.
- RC2 validator SHA-256: `d51355c3c2bd9f410d6169ba4e147ae0c3776695d8423f407d44d16817dcb4b6`.
- Public 585-record CSV SHA-256: `745beb502ee5ed4641ce1b4226315b45973effec304ba965e9513ad7292dfa13`.
- The separately attached RC3 CHANGELOG and SHA256SUMS files are byte-identical to the copies within the ZIP. RC2 and RC3 each have 53/53 verified manifest files.
- The RC2 Windows log embedded in RC3 is byte-identical to the founder's previously supplied RC2 log. The separate founder-executed RC3 Windows log has now been reviewed (see Section 5A); it is not a ChatGPT-executed Windows test.
- Python 3.12.16 and 3.13.5 on Linux x86_64, non-root. Other version-specific execution records supplied by Claude were not rerun by ChatGPT in this review.
- Previous public CSV, reference JSON, and v2.2 code were taken from the hash-verified local copy from the earlier review, not retrieved afresh from GitHub. No GitHub or candidate source modifications, commits, pushes or publications were made.

## 2. Executed results

| Test | Direct result |
|---|---|
| Python 3.12.16 full suite | 108/108 passed, zero skips |
| Python 3.13.5 full suite | 108/108 passed, zero skips |
| Windows, founder-executed RC3 unit tests (supplied log) | 108 collected; 104 passed; 4 expected OS-specific skips; 0 failures; 30.748 s |
| Independent targeted console tests (Python 3.12.16) | 16/16 RC3 expected outcomes, 1/16 RC2, excluding the separately documented invalid-argument control |
| Independent targeted console tests (Python 3.13.5) | 16/16 RC3 expected outcomes, 1/16 RC2, excluding the separately documented invalid-argument control |
| Earlier independent probe program | 10/10, including R23-01 and R23-02 |
| Ordinal-based temporal oracle within earlier probe | 1,200 cases, zero mismatches |
| Public sample | 585 records, 0 issues, 0 warnings |
| Comparison against v2.2 | 5,000 synthetic datasets, zero mismatches; no differing shared public-sample result fields other than version, hash, runtime; warnings added in v2.3 |
| Earlier behavioral probes comparing with v2.2 | All expected results |
| Mutation suite, Python 3.12.16 | 105 selected mutants; 102 killed; 3 expected survivors; 0 invalid, skipped, timed out or unexpected |

Raw mutation detection rate is 102/105 (97.14%), not an accuracy measure or unconditional 100% guarantee. The 3 prior survivor definitions X08, X20 and X21 and the functions that they target are unchanged. The prior RC2 ChatGPT full equivalence execution (4,752,059 interval inputs and 20,000 irregular CSVs, plus public sample, zero differences) was preserved in the earlier report; Claude supplied RC3 equivalence results as evidence. **ChatGPT did not rerun the full multi-million-input equivalence sweep for RC3.** The unchanged functions and mutant definitions support continuity of the previously assessed rationale, not formal equivalence proof.

## 3. Exit-code findings E1–E4

Independent whole-process probes, using disposable synthetic CSV, actual closed Linux file descriptors and the Linux /dev/full device, ran under both buffered and unbuffered modes on both tested Python versions.

| Finding | RC2 default / unbuffered | RC3 default / unbuffered | Expected | Assessment |
|---|---|---|---|---|
| E1 valid CSV, stdout closed | 4 / 4 | 0 / 0 | 0 | Resolved |
| E2 valid CSV with line-break warning, stderr unwritable | 120 / 1 | 0 / 0 | 0 | Resolved |
| E3 valid CSV, both streams unwritable | 120 / 1 | 0 / 0 | 0 | Resolved |
| E4 output parent missing, stderr unwritable | 120 / 1 | 3 / 3 | 3 | Resolved |

The independent program also exercised invalid CSV under broken output streams (return 1), both streams closed, and missing output parent with stderr closed. All 16 expected scenarios per Python version pass on RC3, with original input bytes preserved and expected JSON presence, issue and warning content. These are controlled Linux simulations, not universal filesystem or console guarantees.

The four findings were first reported by Claude, then independently reproduced by ChatGPT in unbuffered mode (1 for E2–E4); this review verifies Claude's correction that buffered mode can return 120.

**Disclosed residual limitation, not an additional release blocker within the stated scope:** refused arguments with stderr unwritable. Reproduced with empty --max-date and stderr at /dev/full: RC3 returned 120 in default buffered mode and 2 in unbuffered mode, on both Python versions. No JSON was produced. The README already discloses that the argument-parser failure can produce a non-2 exit in such conditions. Automation should not assume every malformed argument will return precisely 2 when the console is broken. No claim that all command-line errors are fixed is made.

## 4. Code-change and prior regression assessment

AST comparison with the frozen RC2 found functions added or changed: `print_message` (new), `write_new_file`, `print_summary`, `run`, and `main`. `interval` and `validate` are identical. The validator docstring now refers to the README for approval/release status, permitting release-status documentation changes without changing the validator source hash. The updates handle unavailable console streams and preserve valid exit codes after argument acceptance in the executed scenarios.

The earlier R23-01 and R23-02 simulations still pass; existing output paths are refused, legitimate embedded field line breaks are warned, and NUL is rejected. The v2.2 behavior comparison reproduced the intentionally improved behaviors and preserved the tested shared results.

## 5. Recommendation and limits

No new release-blocking concern was identified by this **targeted** review. The explicitly disclosed invalid-argument console edge case should remain in release documentation. Do not iterate to RC4 merely to remove a clearly disclosed limitation outside the authorized E1–E4 scope. The requested RC3 Windows unit-test run has now been completed by the founder and its full log reviewed: 104 passed, 4 expected skips, 0 failures. Keep RC2 Windows evidence distinctly labeled as RC2. The RC3 Windows result is for that PC and executed tests only; it is not evidence of Windows mutation/public-sample/equivalence execution or all-platform support. Proceed to founder approval and release-document preparation without changing the reviewed validator source.

Preserve the immutable RC3 ZIP and the prior candidates. For release preparation, update approval and review status in README/CHANGELOG, include the final review and Windows evidence, and recalculate manifests for the final package. Preserve the reviewed validator source byte-for-byte, unless a new change is separately reviewed. Do not publish or modify v2.2 until the founder authorizes release. macOS, network drives, very large data, human review, provenance, facts and clinical meaning remain unverified or outside scope.

## 5A. Founder-executed RC3 Windows test — full log reviewed

The founder supplied a screenshot showing Windows version 10.0.26300.10253, the RC3 folder, and the completed command `python -m unittest -v > windows_test_rc3.log 2>&1`. The supplied log itself records `Ran 108 tests in 30.748s`, followed by `OK (skipped=4)`. All 108 unique test names match the ChatGPT Linux Python 3.12.16 run exactly; 104 status lines report success, four report intentional skips, and there are no failures or errors. This is a successful founder-executed Windows unit-test run, not an independently executed ChatGPT Windows test.

Four expected skips:
- `test_e1_to_e4_with_real_streams`: needs /dev/full and a POSIX shell.
- `test_p04_real_permission_errors`: needs POSIX permissions and a non-root user.
- `test_r23_01_failed_write_keeps_the_incomplete_file_and_says_so`: uses a POSIX file-size limit.
- `test_undecodable_input_name_still_gives_valid_json`: needs byte file names.

All four passed on Linux. The five remaining new console/exit-code regression tests and the simulated replacement and warning-escaping regressions passed on Windows. Linux-specific real-stream and file-limit scenarios therefore remain supported by the Linux tests, not directly reproduced as those same OS-specific scenarios on Windows.

The earlier RC2 Windows screenshot reported Python 3.13.17. The RC3 screenshot and unittest log do not separately reconfirm the Python version or the extracted Windows validator SHA-256. The supplied RC3 archive was hash-verified during the Linux review. No Windows mutation, public CSV, or equivalence execution is claimed. The supplied log's original bytes appear below.

## 6. Recorded evidence

These are directly captured files from the present review, including the independent test script. SHA-256 is calculated over each original output. The mutation score includes the selected mutants and expected survivors, not a universal quality metric.

### hashes-after.txt
SHA-256: `fc8991024cd831fd59da06df7b36931e134e887af75560c76c07217cc9761755` · 551 bytes

~~~text
f62ef77a9db4daf040d0e30983c3ebce00d419bbf310a8f138c0619d6f72ed1b  upload/CS-NRRM_Validator_v2.3.0_RC3.zip
942e833a8cfec68b991829529f56c1b0564abbba583d102b4905fc624d89fc67  upload/CS-NRRM_Validator_v2.3.0_RC2.zip
745beb502ee5ed4641ce1b4226315b45973effec304ba965e9513ad7292dfa13  v22-repro-ODJEvu/representative_observation_sample.csv
b5417f43472a65e6a931edbdd5ad4cc11ce531c2a313a6e5acda415d0f295224  v22-repro-ODJEvu/validation_result_v2_2.json
d5f79ffbbfc648e1c1b8f3e8eda95b88290e68600edc7ccf1604eb71364b2e5d  v22-repro-ODJEvu/validate_csnrrm_v2_2.py

~~~

### manifest-rc2.log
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

### manifest-rc3.log
SHA-256: `1b87bd216f60a6c5202a31a5631d044c563245d42ec9d20802945a1cc9b106c1` · 1,905 bytes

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
evidence/12_rc3_regressions_on_rc2.log: OK
evidence/13_exit_codes_rc2_vs_rc3.log: OK
evidence/14_chatgpt_probes_on_rc3.log: OK
evidence/15_code_changes_rc2_to_rc3.diff: OK
evidence/16_rc2_windows_founder_run.log: OK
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

### source-diff.txt
SHA-256: `61dade968ee45f2bd7d0dcaed124d3101482f45f7837c317d81183162061551c` · 4,395 bytes

~~~text
--- /workspace/scratch/cc4e814a6675/rc3-review-FmPAAL/CS-NRRM_Validator_v2.3.0_RC2/validate_csnrrm_v2_3.py	2026-12-30 13:36:52.000000000 +0900
+++ /workspace/scratch/cc4e814a6675/rc3-review-FmPAAL/CS-NRRM_Validator_v2.3.0_RC3/validate_csnrrm_v2_3.py	2026-12-30 14:20:16.000000000 +0900
@@ -1,12 +1,13 @@
 #!/usr/bin/env python3
 """CS-NRRM public representative CSV structural validator v2.3.0 (Python 3.9+).
-Development candidate RC2: not approved or released by the founder.
+Release status: see README.md. The version number alone does not show founder approval.
 Read-only input; structural checks do not verify original archive or clinical claims.
 
 Exit codes: 0 no structural issues; 1 structural issues reported in the JSON;
 2 invalid arguments or refused output path; 3 file input/output failure;
 4 unexpected internal error. An existing output path is never overwritten
 and no file is ever deleted; after a failed write an incomplete new file may remain.
+Once the arguments are accepted, a closed or unwritable console does not change these codes.
 """
 import argparse
 import csv
@@ -200,6 +201,16 @@
     }
 
 
+def print_message(message):
+    """Print to stderr. A closed or unwritable stderr must not change the exit code."""
+    if sys.stderr is None:  # closed before start; print() would fall back to stdout
+        return
+    try:
+        print(message, file=sys.stderr, flush=True)
+    except (OSError, ValueError):
+        sys.stderr = open(os.devnull, 'w')  # avoid a second failure at interpreter shutdown
+
+
 def write_new_file(path, data):
     """Create path exclusively and write data. Never replaces, follows or deletes a path.
 
@@ -211,13 +222,15 @@
         with handle:
             handle.write(data)
     except BaseException:
-        print(f'error: writing failed; an incomplete file may remain at {ascii(str(path))}; '
-              'it is not a valid result', file=sys.stderr)
+        print_message(f'error: writing failed; an incomplete file may remain at {ascii(str(path))}; '
+                      'it is not a valid result')
         raise
 
 
 def print_summary(result, output):
     """Console output only. The JSON is already saved, so a console failure is not fatal."""
+    if sys.stdout is None:  # closed before start
+        return
     try:
         if hasattr(sys.stdout, 'reconfigure'):
             sys.stdout.reconfigure(errors='backslashreplace')
@@ -225,7 +238,7 @@
         print('Saved:', output)
         sys.stdout.flush()
     except (OSError, ValueError) as exc:
-        print(f'warning: result saved, but console output failed: {exc}', file=sys.stderr)
+        print_message(f'warning: result saved, but console output failed: {exc}')
         sys.stdout = open(os.devnull, 'w')  # avoid a second failure at interpreter shutdown
 
 
@@ -254,7 +267,7 @@
     if os.path.lexists(args.output):
         parser.error('--output already exists; choose a new file name')
     if not args.output.parent.is_dir():
-        print(f'error: output directory does not exist: {args.output.parent}', file=sys.stderr)
+        print_message(f'error: output directory does not exist: {args.output.parent}')
         return EXIT_IO
     result = validate(args.csv_file, args.expected_count, max_date)
     text = json.dumps(result, indent=2, ensure_ascii=False) + '\n'
@@ -265,7 +278,7 @@
         parser.error('--output already exists; choose a new file name')
     for warning in result['warnings']:
         # ascii() keeps text from the CSV on one printable line (R23-02); the JSON has the exact ID.
-        print(f"warning: {warning['type']} in record {ascii(warning['id'])}", file=sys.stderr)
+        print_message(f"warning: {warning['type']} in record {ascii(warning['id'])}")
     print_summary(result, args.output)
     return EXIT_ISSUES if result['issues'] else EXIT_OK
 
@@ -274,11 +287,10 @@
     try:
         return run(argv)
     except OSError as exc:
-        print(f'error: file input/output failed: {exc}', file=sys.stderr)
+        print_message(f'error: file input/output failed: {exc}')
         return EXIT_IO
     except Exception:
-        traceback.print_exc()
-        print('error: unexpected internal error; no validation conclusion', file=sys.stderr)
+        print_message(traceback.format_exc() + 'error: unexpected internal error; no validation conclusion')
         return EXIT_INTERNAL
 
 

~~~

### tests-3.12.log
SHA-256: `6e26f88fc0e462a98391048b9b1c31fb111edcdde4784e97f8d07e98f5e639e3` · 13,590 bytes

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
test_e1_closed_stdout (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e1_closed_stdout) ... ok
test_e1_to_e4_with_real_streams (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e1_to_e4_with_real_streams)
Whole processes, so failures at interpreter shutdown are covered too. ... ok
test_e2_warning_on_unwritable_stderr (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e2_warning_on_unwritable_stderr) ... ok
test_e3_no_writable_console_at_all (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e3_no_writable_console_at_all) ... ok
test_e4_failed_write_on_unwritable_stderr_keeps_the_original_error (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e4_failed_write_on_unwritable_stderr_keeps_the_original_error) ... ok
test_e4_file_and_internal_errors_on_unwritable_stderr (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e4_file_and_internal_errors_on_unwritable_stderr) ... ok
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
Ran 108 tests in 34.370s

OK

~~~

### tests-3.13.log
SHA-256: `8c89b2559bf6170512a0d1fa635afb2173e39f67ad635e26a6162d54bc0cef1a` · 13,590 bytes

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
test_e1_closed_stdout (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e1_closed_stdout) ... ok
test_e1_to_e4_with_real_streams (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e1_to_e4_with_real_streams)
Whole processes, so failures at interpreter shutdown are covered too. ... ok
test_e2_warning_on_unwritable_stderr (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e2_warning_on_unwritable_stderr) ... ok
test_e3_no_writable_console_at_all (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e3_no_writable_console_at_all) ... ok
test_e4_failed_write_on_unwritable_stderr_keeps_the_original_error (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e4_failed_write_on_unwritable_stderr_keeps_the_original_error) ... ok
test_e4_file_and_internal_errors_on_unwritable_stderr (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e4_file_and_internal_errors_on_unwritable_stderr) ... ok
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
Ran 108 tests in 50.633s

OK

~~~

### independent_exit_probe.py
SHA-256: `a196f14fd1cd05f477b34cb29d49d77c3a3df7480365c212a3d607ea52816fba` · 3,146 bytes

~~~python
import csv, json, os, pathlib, subprocess, sys, tempfile, hashlib, ast
root=pathlib.Path(sys.argv[1]); revisions={x:root/f'CS-NRRM_Validator_v2.3.0_{x}'/'validate_csnrrm_v2_3.py' for x in ('RC2','RC3')}
def ast_funcs(path): return {n.name:ast.dump(n,include_attributes=False) for n in ast.parse(path.read_text()).body if isinstance(n,ast.FunctionDef)}
f2,f3=(ast_funcs(revisions[x]) for x in ('RC2','RC3'))
assert f2['validate']==f3['validate'] and f2['interval']==f3['interval']
result={'python':sys.version,'source_hashes':{x:hashlib.sha256(p.read_bytes()).hexdigest() for x,p in revisions.items()},'changed_functions':[k for k in f3 if f3[k]!=f2.get(k)],'cases':[]}
tests=[
 ('E1', 'good','closed','pipe',False,0),
 ('E2','warn','pipe','full',False,0),
 ('E3','good','full','full',False,0),
 ('E4','good','pipe','full',True,3),
 ('E1 with issues','bad','closed','pipe',False,1),
 ('E3 with issues','bad','full','full',False,1),
 ('E3 both streams closed','warn','closed','closed',False,0),
 ('E4 stderr closed','good','full','closed',True,3),
 ('refused arguments, stderr unwritable','good','pipe','full',False,2),
]
with tempfile.TemporaryDirectory() as tmp:
 d=pathlib.Path(tmp)
 for kind in ('good','warn','bad'):
  with (d/f'{kind}.csv').open('w',newline='',encoding='utf-8') as f:
   w=csv.writer(f);w.writerow(['observation_id','observation_date','observation_time','sequence_order','anatomical_region','previous_observation_id','next_observation_id','source_type','confidence_level','observation_scope_note'])
   w.writerow(['CSNRRM-OBS-0001' if kind!='bad' else 'bad-id','2025-01-01','12:00:00','1','region','none','none','test','high','line1\nline2' if kind=='warn' else 'plain'])
 for rev,p in revisions.items():
  for unbuffered in (False, True):
   for i,(name,kind,stdout,stderr,missing,expected) in enumerate(tests):
    output=d/(f'{rev}-{unbuffered}-{i}.json' if not missing else f'missing-{rev}-{i}/result.json')
    input=d/f'{kind}.csv'; orig=input.read_bytes()
    env=dict(os.environ);env.pop('PYTHONUNBUFFERED',None)
    if unbuffered: env['PYTHONUNBUFFERED']='1'
    def setup():
     for fd,mode in ((1,stdout),(2,stderr)):
      if mode=='closed': os.close(fd)
    command=[sys.executable,str(p),str(input),'--output',str(output)]
    if name.startswith('refused'): command.extend(['--max-date',''])
    with open('/dev/full','wb') as full:
     proc=subprocess.run(command,stdout=full if stdout=='full' else subprocess.PIPE,stderr=full if stderr=='full' else subprocess.PIPE,preexec_fn=setup,env=env)
    data=json.loads(output.read_bytes()) if output.exists() else None
    expected_output=not missing and not name.startswith('refused')
    record={'revision':rev,'unbuffered':unbuffered,'case':name,'exit':proc.returncode,'expected':expected,'result_exists':data is not None,'expected_result_exists':expected_output,'issues':len(data['issues']) if data else None,'warnings':len(data['warnings']) if data else None,'input_preserved':input.read_bytes()==orig,'matches_expected':proc.returncode==expected and ((data is not None)==expected_output)}
    result['cases'].append(record)
print(json.dumps(result,indent=2))

~~~

### independent_exit_probe_3.12.json
SHA-256: `a4c5e866f8fc197edb53958b6d5000cdd9e9be2a265275fe1433341bfb068123` · 11,377 bytes

~~~json
{
  "python": "3.12.16 (main, Dec  8 2026, 22:30:23) [Clang 23.1.3 ]",
  "source_hashes": {
    "RC2": "d51355c3c2bd9f410d6169ba4e147ae0c3776695d8423f407d44d16817dcb4b6",
    "RC3": "5382b69d9e8c40851d94bf682ea45057c71e2e943681fa8f98872e00c5402ec7"
  },
  "changed_functions": [
    "print_message",
    "write_new_file",
    "print_summary",
    "run",
    "main"
  ],
  "cases": [
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "E1",
      "exit": 4,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "E2",
      "exit": 120,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 1,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "E3",
      "exit": 120,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "E4",
      "exit": 120,
      "expected": 3,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "E1 with issues",
      "exit": 4,
      "expected": 1,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 1,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "E3 with issues",
      "exit": 120,
      "expected": 1,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 1,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "E3 both streams closed",
      "exit": 4,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 1,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "E4 stderr closed",
      "exit": 120,
      "expected": 3,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "refused arguments, stderr unwritable",
      "exit": 120,
      "expected": 2,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "E1",
      "exit": 4,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "E2",
      "exit": 1,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 1,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "E3",
      "exit": 1,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "E4",
      "exit": 1,
      "expected": 3,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "E1 with issues",
      "exit": 4,
      "expected": 1,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 1,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "E3 with issues",
      "exit": 1,
      "expected": 1,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 1,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "E3 both streams closed",
      "exit": 4,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 1,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "E4 stderr closed",
      "exit": 1,
      "expected": 3,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "refused arguments, stderr unwritable",
      "exit": 2,
      "expected": 2,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "E1",
      "exit": 0,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "E2",
      "exit": 0,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 1,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "E3",
      "exit": 0,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "E4",
      "exit": 3,
      "expected": 3,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "E1 with issues",
      "exit": 1,
      "expected": 1,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 1,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "E3 with issues",
      "exit": 1,
      "expected": 1,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 1,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "E3 both streams closed",
      "exit": 0,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 1,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "E4 stderr closed",
      "exit": 3,
      "expected": 3,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "refused arguments, stderr unwritable",
      "exit": 120,
      "expected": 2,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "E1",
      "exit": 0,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "E2",
      "exit": 0,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 1,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "E3",
      "exit": 0,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "E4",
      "exit": 3,
      "expected": 3,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "E1 with issues",
      "exit": 1,
      "expected": 1,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 1,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "E3 with issues",
      "exit": 1,
      "expected": 1,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 1,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "E3 both streams closed",
      "exit": 0,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 1,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "E4 stderr closed",
      "exit": 3,
      "expected": 3,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "refused arguments, stderr unwritable",
      "exit": 2,
      "expected": 2,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": true
    }
  ]
}

~~~

### independent_exit_probe_3.13.json
SHA-256: `9fb809c6fea563a32ffe1d14d9a4ade7db86ed3e170f36dd6852109eb0b03be7` · 11,373 bytes

~~~json
{
  "python": "3.13.5 (main, Aug 10 2026, 12:06:59) [GCC 14.2.0]",
  "source_hashes": {
    "RC2": "d51355c3c2bd9f410d6169ba4e147ae0c3776695d8423f407d44d16817dcb4b6",
    "RC3": "5382b69d9e8c40851d94bf682ea45057c71e2e943681fa8f98872e00c5402ec7"
  },
  "changed_functions": [
    "print_message",
    "write_new_file",
    "print_summary",
    "run",
    "main"
  ],
  "cases": [
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "E1",
      "exit": 4,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "E2",
      "exit": 120,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 1,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "E3",
      "exit": 120,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "E4",
      "exit": 120,
      "expected": 3,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "E1 with issues",
      "exit": 4,
      "expected": 1,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 1,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "E3 with issues",
      "exit": 120,
      "expected": 1,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 1,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "E3 both streams closed",
      "exit": 4,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 1,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "E4 stderr closed",
      "exit": 120,
      "expected": 3,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": false,
      "case": "refused arguments, stderr unwritable",
      "exit": 120,
      "expected": 2,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "E1",
      "exit": 4,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "E2",
      "exit": 1,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 1,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "E3",
      "exit": 1,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "E4",
      "exit": 1,
      "expected": 3,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "E1 with issues",
      "exit": 4,
      "expected": 1,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 1,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "E3 with issues",
      "exit": 1,
      "expected": 1,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 1,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "E3 both streams closed",
      "exit": 4,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 1,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "E4 stderr closed",
      "exit": 1,
      "expected": 3,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC2",
      "unbuffered": true,
      "case": "refused arguments, stderr unwritable",
      "exit": 2,
      "expected": 2,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "E1",
      "exit": 0,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "E2",
      "exit": 0,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 1,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "E3",
      "exit": 0,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "E4",
      "exit": 3,
      "expected": 3,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "E1 with issues",
      "exit": 1,
      "expected": 1,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 1,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "E3 with issues",
      "exit": 1,
      "expected": 1,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 1,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "E3 both streams closed",
      "exit": 0,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 1,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "E4 stderr closed",
      "exit": 3,
      "expected": 3,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": false,
      "case": "refused arguments, stderr unwritable",
      "exit": 120,
      "expected": 2,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": false
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "E1",
      "exit": 0,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "E2",
      "exit": 0,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 1,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "E3",
      "exit": 0,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "E4",
      "exit": 3,
      "expected": 3,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "E1 with issues",
      "exit": 1,
      "expected": 1,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 1,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "E3 with issues",
      "exit": 1,
      "expected": 1,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 1,
      "warnings": 0,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "E3 both streams closed",
      "exit": 0,
      "expected": 0,
      "result_exists": true,
      "expected_result_exists": true,
      "issues": 0,
      "warnings": 1,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "E4 stderr closed",
      "exit": 3,
      "expected": 3,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": true
    },
    {
      "revision": "RC3",
      "unbuffered": true,
      "case": "refused arguments, stderr unwritable",
      "exit": 2,
      "expected": 2,
      "result_exists": false,
      "expected_result_exists": false,
      "issues": null,
      "warnings": null,
      "input_preserved": true,
      "matches_expected": true
    }
  ]
}

~~~

### probes-rc3.json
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

### probes-rc3.stderr
SHA-256: `4cd75f471d0eb40038d626b361a85d8da3dbea244b4f256f98936f71e5870e6e` · 111 bytes

~~~text
error: writing failed; an incomplete file may remain at '/tmp/tmpnl4ehq75/race.json'; it is not a valid result

~~~

### validation.log
SHA-256: `8bb88e62dd83e06d0316e465c6095818456e835e16bcea997e92b75b7f2dc529` · 521 bytes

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
Saved: /workspace/scratch/cc4e814a6675/rc3-review-FmPAAL/review-evidence/validation_result_v2_3.json

~~~

### validation_result_v2_3.json
SHA-256: `c02344dd481ed3f6f128e2f2d9d3a67ebd4b4a8b9f4f315bbb545aae0338b763` · 4,775 bytes

~~~json
{
  "validator_version": "2.3.0",
  "source_file": "representative_observation_sample.csv",
  "sha256": "745beb502ee5ed4641ce1b4226315b45973effec304ba965e9513ad7292dfa13",
  "validator_sha256": "5382b69d9e8c40851d94bf682ea45057c71e2e943681fa8f98872e00c5402ec7",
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
SHA-256: `6ca0dc21220251731c7d07101250eb06b3b598dfcb3aaf32dd3b7775282bf6e7` · 3,158 bytes

~~~json
{
  "runtime": {
    "python": "3.12.16",
    "platform": "Linux-6.18.64-x86_64-with-glibc2.41"
  },
  "sha256": {
    "v2.2": "d5f79ffbbfc648e1c1b8f3e8eda95b88290e68600edc7ccf1604eb71364b2e5d",
    "v2.3": "5382b69d9e8c40851d94bf682ea45057c71e2e943681fa8f98872e00c5402ec7",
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
SHA-256: `72c2b6c90bea39c45098d706e17adb4eda33eb9163aaea9f301c7565c80f08a5` · 11,794 bytes

~~~text
Baseline: PASS (101 tests passed)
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
ok  [B] KILLED   X11 year-only interval regex fullmatch->match -- failures=49, errors=3; first: test_documented_range_includes_0001_to_0999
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
ok  [B] KILLED   X25 exit code always 0 -- failures=21; first: test_cli
ok  [B] KILLED   X26 adjacent loop range start 1->2 -- failures=4; first: test_adjacent_inversion
ok  [B] KILLED   X27 nonadj threshold i>=2 -> i>=3 -- failures=4; first: test_nonadjacent_inversion
ok  [B] KILLED   X28 nonadj uses intervals[i-1] -- failures=2; first: test_nonadjacent_inversion
ok  [B] KILLED   X29 duplicate-id report id dropped -- failures=1; first: test_duplicate_id_payload
ok  [B] KILLED   X30 sequence_order compare str(i+1)->str(i) -- failures=38; first: test_cli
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
ok  [C] KILLED   C19 OSError handler returns 1 -- failures=7; first: test_e4_file_and_internal_errors_on_unwritable_stderr
ok  [C] KILLED   C20 missing directory returns 1 -- failures=7; first: test_e1_to_e4_with_real_streams
ok  [C] KILLED   C21 internal error returns 1 -- failures=3; first: test_e4_file_and_internal_errors_on_unwritable_stderr
ok  [C] KILLED   C22 internal error returns 0 -- failures=3; first: test_e4_file_and_internal_errors_on_unwritable_stderr
ok  [C] KILLED   C23 drop console encoding fallback -- failures=1; first: test_p14_console_encoding_cannot_fail_the_run
ok  [C] KILLED   C24 console failure not caught -- failures=11; first: test_e1_to_e4_with_real_streams
ok  [C] KILLED   C25 file-name bytes crash JSON encoding -- failures=1; first: test_undecodable_input_name_still_gives_valid_json
ok  [C] KILLED   C26 late FileExistsError not handled -- failures=1; first: test_file_appearing_during_validation_is_preserved
ok  [C] KILLED   C27 warnings not printed -- failures=10; first: test_r23_02_record_id_cannot_forge_or_control_console_lines
ok  [C] KILLED   C28 noncanonical max-date accepted -- failures=1; first: test_cli_argument_guards
ok  [C] KILLED   C29 expected-count lower bound dropped -- failures=1; first: test_cli_argument_guards
ok  [C] KILLED   C30 missing input not refused -- failures=1; first: test_missing_input_is_a_usage_error
ok  [C] KILLED   C31 failed write swallowed -- failures=5; first: test_e4_failed_write_on_unwritable_stderr_keeps_the_original_error
ok  [C] KILLED   C32 incomplete file not mentioned -- failures=3; first: test_r23_01_failed_write_keeps_the_incomplete_file_and_says_so
ok  [C] KILLED   C33 record ID printed raw (R23-02) -- failures=10; first: test_r23_02_record_id_cannot_forge_or_control_console_lines
ok  [C] KILLED   C34 record ID escaped as JSON only -- failures=10; first: test_r23_02_record_id_cannot_forge_or_control_console_lines
ok  [C] KILLED   C35 warning ID altered in the JSON -- failures=12; first: test_r23_02_record_id_cannot_forge_or_control_console_lines
ok  [C] KILLED   C36 closed stdout not handled (E1) -- failures=11; first: test_e1_closed_stdout
ok  [C] KILLED   C37 stderr failure not caught (E2, E3, E4) -- failures=7, errors=6; first: test_e2_warning_on_unwritable_stderr
ok  [C] KILLED   C38 failed stderr not replaced -- failures=4; first: test_e1_to_e4_with_real_streams
ok  [C] KILLED   C39 closed stderr falls back to stdout -- failures=2; first: test_e1_to_e4_with_real_streams
ok  [C] KILLED   C40 warning printed directly (E2) -- failures=5; first: test_e1_to_e4_with_real_streams
ok  [C] KILLED   C41 console failure notice printed directly (E3) -- failures=9; first: test_e1_to_e4_with_real_streams
ok  [C] KILLED   C42 file error printed directly (E4) -- failures=1, errors=1; first: test_e4_file_and_internal_errors_on_unwritable_stderr
ok  [C] KILLED   C43 internal error printed directly (E4) -- failures=1, errors=1; first: test_e4_file_and_internal_errors_on_unwritable_stderr
set A: mutants=30 killed=30 survived=0 timeout=0 invalid=0 skipped=0 declared_equivalent=0
set B: mutants=32 killed=29 survived=3 timeout=0 invalid=0 skipped=0 declared_equivalent=3
set C: mutants=43 killed=43 survived=0 timeout=0 invalid=0 skipped=0 declared_equivalent=0
set all: mutants=105 killed=102 survived=3 timeout=0 invalid=0 skipped=0 declared_equivalent=3
unexpected outcomes: 0; exit code 0

~~~


### Windows founder-run evidence: windows_test_rc3.log
SHA-256: `00070798a7011fe11bcb2b3783a5dc196b2cf30311a4a37902b81d3d5b484501` · 13,876 bytes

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
test_e1_closed_stdout (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e1_closed_stdout) ... ok
test_e1_to_e4_with_real_streams (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e1_to_e4_with_real_streams)
Whole processes, so failures at interpreter shutdown are covered too. ... skipped 'needs /dev/full and a POSIX shell'
test_e2_warning_on_unwritable_stderr (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e2_warning_on_unwritable_stderr) ... ok
test_e3_no_writable_console_at_all (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e3_no_writable_console_at_all) ... ok
test_e4_failed_write_on_unwritable_stderr_keeps_the_original_error (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e4_failed_write_on_unwritable_stderr_keeps_the_original_error) ... ok
test_e4_file_and_internal_errors_on_unwritable_stderr (test_v2_3_regressions.ConsoleCannotChangeExitCode.test_e4_file_and_internal_errors_on_unwritable_stderr) ... ok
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
Ran 108 tests in 30.748s

OK (skipped=4)

~~~
