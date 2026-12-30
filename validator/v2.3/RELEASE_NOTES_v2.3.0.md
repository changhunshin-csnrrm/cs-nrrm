# CS-NRRM™ Validator v2.3.0 — Release Notes

Prepared December 31, 2026 · Developer: Changhun Shin · Previous version: v2.2.0

This version fixes how the validator handles malformed CSV files, output files and exit codes. The temporal validation logic is the same as in v2.2.

**한국어 요약:** 비정상 CSV 처리, 결과 파일 보호, 종료 코드를 개선한 버전입니다. 시간 검증 로직은 v2.2와 같고, 공개 CSV 585건의 핵심 결과도 같습니다. AI(Claude)가 개발하고 AI(ChatGPT)가 교차 검토했으며, 독립적인 사람 전문가의 검증, 공식 인증 또는 임상적 검증은 받지 않았습니다.

## Fixed

- **Malformed quoting is reported.** v2.2 could accept a broken quotation mark that hid further lines, even with an expected record count (P01).
- **The input file is protected.** v2.2 could overwrite it through a hard link (P02).
- **Exit codes are distinct.** File errors return 3 and unexpected errors return 4, so neither looks like a validation failure (1). One rare exception is listed under Known limitations.
- **An empty `--max-date` is an error** instead of being ignored.
- **Console problems no longer change the result**, for example a character the console cannot show.

## Changed: check scripts that call the validator

- An existing output file is always refused. Use a new `--output` name for each run; there is no overwrite option.
- The default output name is `validation_result_v2_3.json`.
- NUL characters are rejected on every Python version.
- The JSON has one new field, `warnings`, for line breaks inside quoted fields. All v2.2 fields remain.
- After a failed write, an incomplete new file can remain. The run returns 3 and says that the file is not a valid result.

## Test results

| Check | Result |
|---|---|
| Linux, Python 3.9 to 3.14 | 108 tests; none failed |
| Windows, one PC, run by the founder | 108 tests: 104 passed, 4 skipped as Linux- or POSIX-only, 0 failed |
| Mutation testing | 102 of 105 selected mutants detected; 3 survived and are judged equivalent |
| Public CSV (Linux) | 585 records, 0 structural issues, 0 warnings |
| Comparison with v2.2 | 0 differences in 5,000 synthetic datasets |

The mutation figure describes the selected mutants only. It is not an accuracy or quality score.

## Known limitations

- If arguments are refused while the error stream cannot be written, the exit code can be 3, 4 or 120 instead of 2. Nothing is validated and no file is written.
- Empty lines in the CSV are skipped without a warning, as in v2.2.
- Processing time grows with the square of the number of records.

The full list is in the [README](README.md#limitations).

## Not verified

- macOS, network and FAT/exFAT drives, and very large files.
- Mutation testing, the public CSV and the v2.2 comparison on Windows.
- Any review by an independent human expert.
- Whether records are true, complete or match the private archive, and any clinical meaning. These are outside the validator's scope.

## AI involvement

Claude (Anthropic) wrote the code changes, tests and documents and ran tests. ChatGPT (OpenAI) cross-reviewed RC1, RC2 and RC3. The founder made the design decisions and ran the Windows tests. This is not independent human verification, formal certification or clinical validation.

## Integrity

SHA-256 of `validate_csnrrm_v2_3.py`:

```text
5382b69d9e8c40851d94bf682ea45057c71e2e943681fa8f98872e00c5402ec7
```

`SHA256SUMS.txt` lists every other file. More detail: [README](README.md) · [Changelog](CHANGELOG.md) · [Technical review](TECHNICAL_REVIEW_v2.3.0.md)
