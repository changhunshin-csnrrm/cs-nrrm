# CS-NRRM™ Validator v2.3.0

**Structural validation for longitudinal observation records**

> **Status: official v2.3.0 release package, prepared December 31, 2026.**
> It becomes the official release when the founder, Changhun Shin, publishes it in the [official repository](https://github.com/changhunshin-csnrrm/cs-nrrm). A copy found elsewhere does not show his approval.
> Validator v2.2 remains available and unchanged.

**한국어 요약:** v2.2의 비정상 CSV 처리, 결과 파일 덮어쓰기, 종료 코드, 빈 `--max-date` 문제를 고친 버전입니다. 시간 검증 로직은 v2.2와 같습니다. AI(Claude)가 개발하고 AI(ChatGPT)가 교차 검토했으며, 독립적인 사람 전문가의 검증, 공식 인증 또는 임상적 검증은 받지 않았습니다. v2.2와의 상세 비교는 [COMPARISON_REPORT_v2.2_v2.3.md](COMPARISON_REPORT_v2.2_v2.3.md)(한국어)에 있습니다.

Developer: Changhun Shin · Framework: CS-NRRM™ (Changhun Shin Natural Recovery Pattern Model)

[Release notes](RELEASE_NOTES_v2.3.0.md) · [Changelog](CHANGELOG.md) · [Technical review](TECHNICAL_REVIEW_v2.3.0.md) · [Development history](development_history/README.md)

## AI involvement

- **Claude (Anthropic)** wrote the v2.3.0 code changes, the new tests, the tools and these documents at the founder's request, and ran the Linux tests in `evidence/`. The same AI therefore wrote and checked the work.
- **ChatGPT (OpenAI)** cross-reviewed three release candidates. It found two defects in RC1, and confirmed the fixes in RC2 and RC3.
- **The founder** made the design decisions and ran the Windows tests.

None of this is independent human expert verification, formal certification or clinical validation.

## What it does

The validator checks the structure of the ten-column public CS-NRRM CSV: schema, identifiers, sequence, previous/next links, date and time format, chronological inversions, temporal overlap and exact ties. It writes a JSON report.

It is non-medical and non-clinical. It does not diagnose, recommend treatment, assess recovery or predict outcomes.

## Usage

Python 3.9 or later, standard library only.

```bash
python validate_csnrrm_v2_3.py INPUT.csv --expected-count 585 --output NEW_RESULT.json
```

| Option | Meaning |
|---|---|
| `--output` | New file to create. An existing path is always refused; there is no overwrite option. Default: `validation_result_v2_3.json` |
| `--expected-count` | Required number of records (1 or more) |
| `--max-date` | Optional cutoff, `YYYY-MM-DD`. An empty value is an error. Without this option, future dates are not checked |

| Exit code | Meaning |
|---:|---|
| 0 | No structural issues |
| 1 | Structural issues found, including malformed CSV; see the JSON |
| 2 | Invalid arguments, input file not found, or output path refused |
| 3 | File input/output failure. After a failed write, an incomplete new file may remain; it is not a valid result |
| 4 | Unexpected internal error; no validation conclusion |

Once the arguments are accepted, a closed or unwritable console does not change these codes. For code 2 see Limitations.

`warnings` is a new field in the JSON. A legally quoted line break inside a field gives an `embedded_line_break` warning on stderr and in the JSON. It does not change the exit code. On the console the record ID is shown in quotes with control and non-ASCII characters escaped; the JSON keeps the exact ID. Check such records: one field can contain text that looks like further records.

When a CSV cannot be parsed, the report contains `csv_parse_error` and `record_count` 0. As in v2.2, `schema` and `empty_dataset` issues then follow from the failed parse; fix the parse error first.

## Running the checks

Run these in this folder. The public CSV is not in this folder; the paths below assume that it is `validator/v2.3` in the repository, next to `v2.2`. Use new output names for each run.

```bash
python -m unittest
python validate_csnrrm_v2_3.py ../v2.2/representative_observation_sample.csv --expected-count 585 --output NEW_RESULT.json
python mutate_v2_3.py
python probe_v2_2_v2_3.py --output NEW_PROBES.json
python compare_v2_2_v2_3.py --csv ../v2.2/representative_observation_sample.csv --reference ../v2.2/validation_result_v2_2.json --output NEW_COMPARISON.json
```

## Recorded results

The code in this release is byte-identical to release candidate RC3, so the RC3 results apply to it. Logs are in `evidence/`.

| Check | Result |
|---|---|
| Linux, Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14, as root | 108 tests: 107 passed, 1 skipped, on each version |
| Linux, Python 3.13.18, as a normal user | 108 of 108 passed |
| Windows, one PC, run by the founder | 108 tests: 104 passed, 4 skipped, 0 failed ([log](evidence/17_rc3_windows_founder_run.log)) |
| ChatGPT, Linux, Python 3.12.16 and 3.13.5 | 108 of 108 passed on each ([report](cross_review/ChatGPT_RC3_Cross_Review_2026-12-31.md)) |
| Mutation testing, 105 selected mutants | 102 detected; 3 survived, judged equivalent ([evidence](MUTANT_EQUIVALENCE.md)) |
| Public CSV (Linux) | 585 records, 0 structural issues, 0 warnings |
| v2.2 result fields on the public CSV | Identical, apart from version, validator hash and runtime |
| 5,000 random well-formed synthetic datasets, v2.2 vs v2.3 | 0 differences |

The four tests skipped on Windows need Linux or POSIX features; they passed on Linux.

**Not verified:**

- macOS, network and FAT/exFAT drives, and very large files.
- Mutation testing, the public CSV and the v2.2 comparison on Windows.
- Any review by an independent human expert.
- Whether records are true, complete or match the private archive, and any clinical meaning. These are outside the validator's scope.

## Founder decisions, December 30, 2026

1. Legally quoted line breaks inside a field are allowed and reported as a warning.
2. No forced-overwrite option is added.
3. NUL characters remain rejected.

v2.3.0 keeps all three.

## Limitations

- A structural pass does not show that records are true, authentic or complete. Deleting and renumbering records can still pass when no expected count is given, and replacing records can pass even when it is.
- Metadata content is checked for presence, not meaning. Zero-width characters and formula-like text are accepted.
- A quotation mark in the middle of an unquoted field is kept as ordinary text, because Python's strict CSV mode allows it.
- All-pairs overlap counting is still quadratic in the number of records. It was not optimized or re-timed.
- Same-day midnight followed by an unknown time still counts as an ambiguous pair, by definition.
- After a failed or interrupted write, an incomplete new output file can remain. The validator never deletes files. Check the file, remove it yourself, or choose a new output name.
- Empty lines in the CSV are skipped without a warning, as in v2.2.
- If the arguments are refused (exit code 2) while stderr is closed or unwritable, the exit code can be 3, 4 or 120 instead, depending on the Python version and settings. Python's argument parser prints that message itself. Nothing is validated and no file is written.
- Mutation scores describe the selected mutants only. Agreement with v2.2 shows preserved behaviour, not correctness.

## Files

| File | Purpose |
|---|---|
| `validate_csnrrm_v2_3.py` | Validator |
| `test_validate_csnrrm_v2_3.py`, `test_v2_1_mutation_gaps.py`, `test_audit_new.py`, `test_audit_bug_repro.py` | 39 tests carried over from v2.2 |
| `test_claude_2026_11_24.py` | 16 tests proposed in the November 24 review |
| `test_v2_3_regressions.py` | 46 new regression tests |
| `test_mutation_runner.py` | 7 tests of the mutation runner's exit codes |
| `mutate_v2_3.py` | Mutation testing |
| `compare_v2_2_v2_3.py`, `probe_v2_2_v2_3.py` | Comparison with v2.2 |
| `reference_v2.2/` | Byte-identical copies of the v2.2 code, used for comparison only |
| `MUTANT_EQUIVALENCE.md`, `equivalence/` | Reasoning and executed comparison for the three surviving mutants |
| `cross_review/` | ChatGPT's reports on RC2 and RC3, and its probe script, unchanged |
| `evidence/` | Execution logs and result JSON. Logs 01 to 15 are RC3 (same code), 16 and 17 are the Windows runs of RC2 and RC3, 18 is this package |
| `development_history/` | Original RC2 and RC3 ZIP files and the hashes of all candidates |
| `RELEASE_NOTES_v2.3.0.md`, `CHANGELOG.md`, `TECHNICAL_REVIEW_v2.3.0.md`, `COMPARISON_REPORT_v2.2_v2.3.md` | Release documents |
| `.gitattributes` | Stops Git from changing line endings, so the hashes stay valid |
| `SHA256SUMS.txt` | Integrity values for every other file |

## Integrity

SHA-256 of `validate_csnrrm_v2_3.py`:

```text
5382b69d9e8c40851d94bf682ea45057c71e2e943681fa8f98872e00c5402ec7
```

```bash
sha256sum -c SHA256SUMS.txt
```

On Windows, compare single files with `certutil -hashfile FILE SHA256`. The hashes detect changes; they do not prove who made the files.

## Licence and references

The CS-NRRM™ proprietary licence in the official repository applies.

Website: https://www.cs-nrrm.com · GitHub: https://github.com/changhunshin-csnrrm/cs-nrrm · ORCID: 0009-0001-3805-3023
