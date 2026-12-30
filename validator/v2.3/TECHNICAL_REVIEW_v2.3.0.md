# CS-NRRM™ Validator v2.3.0 — Technical Review Report

- Report date: December 31, 2026 (KST)
- Written by: Claude (Anthropic), which also wrote the reviewed code. **This is not an independent review.**
- Reviewed code: `validate_csnrrm_v2_3.py`, SHA-256 `5382b69d9e8c40851d94bf682ea45057c71e2e943681fa8f98872e00c5402ec7`, identical to RC3

## 한국어 요약

- **판단:** 확인한 범위에서 공개를 막을 결함은 없으며, 정식 공개에 적합합니다. 공개 여부는 창시자가 결정합니다.
- **코드:** 정식판의 검증기와 테스트 코드는 RC3와 바이트 단위로 같습니다.
- **시험:** Linux에서 108개 테스트가 실패 없이 끝났습니다. Windows에서는 창시자가 실행해 104개 통과, 4개 건너뜀, 실패 0입니다.
- **변이 시험:** 선택한 105개 중 102개를 탐지했습니다. 정확도나 품질 점수가 아닙니다.
- **한계:** 개발과 검토를 모두 AI가 했습니다. 독립적인 사람 전문가의 검증, 공식 인증 또는 임상적 검증이 아닙니다.

## 1. Conclusion

No release-blocking defect is known within the tested scope, and v2.3.0 is suitable for release with the limitations stated below. The decision to publish is the founder's. Finite tests do not show that the software has no other defects.

## 2. Who did what

| Party | Role |
|---|---|
| Changhun Shin, founder | Requested the work, made the design decisions, ran the Windows tests, decides on release |
| Claude (Anthropic) | Wrote the code changes, tests, tools and documents; ran the Linux tests; found E1 to E4 |
| ChatGPT (OpenAI) | Cross-reviewed RC1, RC2 and RC3; found R23-01 and R23-02; confirmed the E1 to E4 fixes |

## 3. Defects and their status

| ID | Problem | Found in | Status |
|---|---|---|---|
| P01 | Malformed quoting could hide lines and still pass | v2.2 | Fixed |
| P02 | Output through a hard link could overwrite the input | v2.2 | Fixed |
| P03 | An existing output file was overwritten | v2.2 | Fixed: always refused |
| P04 | File errors looked like a validation failure | v2.2 | Fixed, with the exception in section 6 |
| P05 | An empty `--max-date` was ignored | v2.2 | Fixed |
| P14 | A console encoding error failed the run | v2.2 | Fixed |
| R23-01 | A failed write could delete another program's file | RC1 | Fixed in RC2 |
| R23-02 | A record ID could imitate a separate console message | RC1 | Fixed in RC2 |
| E1 to E4 | Wrong exit code when the console was closed or unwritable | RC2 | Fixed in RC3 |

P09 to P12 concern the tests and the mutation runner and are also fixed. P06, P08, P13, P15 and P07 (except NUL) concern scope, definitions or speed and were left unchanged. Details are in the [changelog](CHANGELOG.md).

## 4. Test results by source

### Run by Claude on Linux

| Check | Result | Log |
|---|---|---|
| 108 tests, Python 3.9 to 3.14, as root | 107 passed, 1 skipped on each version | `evidence/01`, `02` |
| 108 tests, Python 3.13.18, as a normal user | 108 passed | `evidence/03` |
| Mutation testing | 102 of 105 detected, 3 survived | `evidence/04` |
| Public CSV | 585 records, 0 issues, 0 warnings | `evidence/05` |
| Comparison with v2.2, 5,000 synthetic datasets | 0 differences | `evidence/06` |
| Exit codes E1 to E4 | All correct | `evidence/13` |
| Repeat of the main checks on this release package | Same results | `evidence/18` |

Logs 01 to 16 were recorded for RC3. They apply to v2.3.0 because the code is byte-identical. Log 16 is the Windows run of RC2.

### Run by the founder on Windows

| Candidate | Result | Log |
|---|---|---|
| RC3 | 108 tests: 104 passed, 4 skipped, 0 failed | `evidence/17` |
| RC2 | 102 tests: 99 passed, 3 skipped, 0 failed | `evidence/16` |

The four tests skipped for RC3 need `/dev/full` and a POSIX shell, POSIX permissions, a POSIX file-size limit, or byte file names. They passed on Linux. On Windows the corresponding failures were therefore only simulated, or not tested.

ChatGPT's reports record Windows version 10.0.26300.10253 from the founder's screenshots. Python 3.13.17 is recorded for the RC2 run only. The Python version and the validator hash on the PC were not separately recorded for the RC3 run.

### Reported by ChatGPT on Linux, for RC3

| Check | Result |
|---|---|
| 108 tests, Python 3.12.16 and 3.13.5 | 108 passed on each |
| ChatGPT's own exit-code program | 16 of 16 expected results on each version |
| Mutation testing | 102 of 105 detected, 3 survived |
| Public CSV and comparison with v2.2 | Same results as Claude's |

ChatGPT did not repeat the large equivalence comparison for RC3. The full report is in [`cross_review/`](cross_review/README.md).

## 5. Reading the mutation result

A mutation test makes small deliberate errors in the code and checks whether the tests notice them. 102 of 105 selected errors were noticed (97.14%). This measures the tests against that selection. It is not a measure of accuracy, and it is not comparable with the 30 of 30 reported for v2.2, which used a smaller selection.

The three survivors, X08, X20 and X21, are judged not to change behaviour. The reasons and an executed comparison on six Python versions are in [MUTANT_EQUIVALENCE.md](MUTANT_EQUIVALENCE.md). That is evidence for the current code, not a formal proof.

## 6. Known remaining issue

If arguments are refused while stderr is closed or unwritable, the exit code can be 3, 4 or 120 instead of 2, depending on the Python version and settings. Python's own argument parser causes this. Nothing is validated and no file is written. Both AI reviews judged it not release-blocking. Automation should not rely on receiving exactly 2 in that situation.

Other limits are listed in the [README](README.md#limitations).

## 7. Not verified

- macOS, network and FAT/exFAT drives, and very large files.
- Mutation testing, the public CSV, the v2.2 comparison and the equivalence comparison on Windows.
- Python versions outside 3.9 to 3.14.
- Any review by an independent human expert, and any formal certification.
- Whether records are true, complete or match the private archive, and any clinical meaning. These are outside the validator's scope.
