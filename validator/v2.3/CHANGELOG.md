# Changelog — CS-NRRM™ Validator

## 2.3.0 — release package prepared December 31, 2026

- **Code:** the validator, tests and tools are byte-identical to RC3. No code changed after RC3.
- **Windows:** the founder ran the RC3 tests: 108 tests, 104 passed, 4 expected skips, 0 failed.
- **Cross-review:** ChatGPT reviewed RC3 ("PASS WITH LIMITATIONS"), confirmed the fixes for E1 to E4, and found no new release-blocking problem.
- **Documents:** README and comparison report updated for release; release notes, technical review report, ChatGPT's RC2 and RC3 reports, development history and `.gitattributes` added.

The entries below record the changes since v2.2.0 by candidate.

## 2.3.0 RC3 — development candidate, December 30, 2026 (preserved; its code became 2.3.0)

Fixes four exit-code errors found in Claude's final review of RC2. The founder reports that ChatGPT reproduced them. In E1 to E3 the JSON was saved completely; only the exit code was wrong. The version string stays `2.3.0`.

| | Situation | RC2 | RC3 |
|---|---|---|---|
| **E1** | stdout closed, valid data | 4 | 0 |
| **E2** | Line-break warning, stderr unwritable | 120 or 1 | 0 |
| **E3** | stdout and stderr both unwritable, valid data | 120 or 1 | 0 |
| **E4** | Missing output folder, stderr unwritable | 120 or 1 | 3 |

RC2 gave 120 in Python's default mode and 1 with `PYTHONUNBUFFERED` set. The final review reported only 1, because its environment had that variable set.

- **Fix:** console messages go through one function, `print_message()`, that cannot change the exit code. `print_summary()` accepts a closed stdout.
- With stderr closed, messages are now dropped; RC2 printed them to stdout.
- The RC2 statements under P04 and P14 below were therefore not true in these four cases. They hold for RC3 once the arguments are accepted; for refused arguments see Limitations in the README.
- `validate()` and `interval()` are unchanged from RC2, and so are every check and JSON field.
- The validator's header no longer names a candidate. It refers to the README, so approval need not change the validator's hash.
- Tests: 6 added, 108 in total. All 6 fail on the RC2 code.
- Mutants: 8 added (C36 to C43), 105 in total. C10, C24 and C31 target the moved code with the same meaning.
- Documentation: Windows and cross-review results for RC2 added; two existing limitations described (empty lines, exit code 2 without a console).

ChatGPT's review of RC2: `CS-NRRM_Validator_v2.3.0_RC2_Final_Cross_Review_With_Windows_2026-12-30.md`, SHA-256 `1c09e789cb50c1394b0257eb3d17817abee9e9d8e21ec79a2ee902dee3e5cae9`.

## 2.3.0 RC2 — development candidate, December 30, 2026 (preserved, not released)

Fixes the two findings of the ChatGPT cross-review of RC1. The version string stays `2.3.0`.

- **R23-01** After a failed write, the validator no longer deletes the output file by path. If another program had replaced that file in the meantime, RC1 could delete the replacement. **Behaviour change:** an incomplete new file can now remain. The run exits with code 3 and says the file is not a valid result.
- **R23-02** Record IDs in console warnings are escaped onto one printable line, so an ID can no longer imitate a separate message. IDs now appear in quotes. The JSON keeps the exact ID.
- Tests: 4 added, 102 in total. The test that expected the incomplete file to be deleted now expects it to be kept and reported. The line-break warning test expects the quoted ID.
- Mutants: 5 added, 97 in total. C10 is redefined: the deletion that RC1 performed is now the mutant.
- `validate()`, and therefore every check and JSON field, is unchanged from RC1.

## 2.3.0 RC1 — development candidate, December 30, 2026 (preserved, not released)

Prepared with AI (Claude) at the founder's request. Finding IDs refer to the December 30, 2026 reproduction report.

Candidate frozen on December 30, 2026. The founder confirmed three behaviours (line breaks in fields give a warning, no forced overwrite, NUL rejected); no code changed. Evidence for the three surviving mutants was added in `MUTANT_EQUIVALENCE.md`. Publication waits for external cross-review.

### Fixed

- **P01** Malformed quoting is rejected as `csv_parse_error`, with the physical line where the last complete record ended.
- **P02** Output through a hard link or symbolic link to the input is refused.
- **P04** File errors return exit code 3 with a short message. Unexpected errors return 4. Neither can be mistaken for a validation failure (1).
- **P05** An empty `--max-date` is an error.
- **P14** Characters the console cannot show are escaped. A console failure after the JSON is saved no longer changes the exit code.
- A failed write removes its own incomplete output file. (Reversed in RC2, see R23-01.)
- Input file names that are not valid UTF-8 no longer break the JSON output.

### Changed — check scripts that call the validator

- **P03** An existing output path is never overwritten, so repeated runs need a new `--output` name. There is no override option.
- The default output name is `validation_result_v2_3.json`.
- NUL characters are rejected on every Python version. Under v2.2, Python 3.11 and later accepted them.
- `csv_parse_error` details now include a line number.
- The JSON has one new field, `warnings`, which reports line breaks inside fields. All v2.2 fields remain.
- The JSON file always uses LF line endings.

### Tests

- **P09** `unittest.main()` is last in every test file, and a test enforces this. `python -m unittest` now finds all tests.
- **P10** The outdated "expected to FAIL on Linux" note is corrected.
- **P11** A command-line test covers forwarding of `--max-date`.
- **P12** The mutation runner exits nonzero for survivors, skips, timeouts and invalid mutants. It no longer counts a mutant that fails to load as detected.
- Added the 16 tests proposed in the November 24 review, 36 regression tests and 7 runner tests: 98 in total.
- One v2.2 test, `test_cli`, was adapted because it reused an output file. Its assertions are unchanged.

### Unchanged

- `interval()`, all record checks and all temporal logic are identical to v2.2 (compared as syntax trees).
- **P06, P07 (except NUL), P08, P13, P15** are scope, definition or performance topics and were left as they are.
- The non-medical, structural scope.

## 2.2.0 — November 24, 2026

Published version; see `validator/v2.2` in the repository. Not modified by this work.
