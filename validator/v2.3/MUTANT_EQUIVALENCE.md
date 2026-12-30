# 생존 변이 3개의 동등성 판단 근거 / Evidence for the three surviving mutants

- 대상: `validate_csnrrm_v2_3.py`, SHA-256 `5382b69d9e8c40851d94bf682ea45057c71e2e943681fa8f98872e00c5402ec7`
- RC3에서 전체 대조를 다시 실행함. 세 변이가 속한 코드는 RC1, RC2와 같음
- 작성·실행: Claude(Anthropic), 2026-12-30. 코드를 쓴 AI가 직접 판단했으므로 독립 검증이 아님
- *An English version follows the Korean text.*

## 결론

X08, X20, X21은 **현재 v2.3.0 코드에서 동작을 바꾸지 않는 변이**로 판단합니다. 근거는 코드 분석과 실제 대조 실행 두 가지입니다. 기계로 검증한 형식 증명은 아닙니다. 주변 코드가 바뀌면 다시 판단해야 합니다.

## 변이별 근거

### X08: 필드가 문자열인지 확인하는 조건을 제거

| | 코드 |
|---|---|
| 원본 | `any(not isinstance(row.get(k), str) or not row.get(k, '').strip() for k in FIELDS)` |
| 변이 | `any(not (row.get(k) or '').strip() for k in FIELDS)` |

1. `DictReader`가 열 10개에 넣는 값은 문자열 또는 `None`뿐입니다. 열이 모자라거나 머리글에 없으면 `None`입니다. 남는 값의 목록은 `None`이라는 별도 키에 들어가며, 두 코드 모두 앞부분의 `None in row`로 따로 검사합니다.
2. 값이 `None`이면 두 코드 모두 누락으로 판정합니다.
3. 값이 문자열이면 두 코드 모두 공백을 뺀 내용이 비었는지만 봅니다.

**동등성이 깨지는 조건:** 필드에 문자열이나 `None`이 아닌 값이 들어오도록 CSV 읽기 방식을 바꾸는 경우.

### X20: `OverflowError` 처리를 제거

| | 코드 |
|---|---|
| 원본 | `except (ValueError, OverflowError) as exc:` |
| 변이 | `except ValueError as exc:` |

1. 이 구간에서 날짜 범위를 넘을 수 있는 계산은 하루 또는 한 해를 더하는 것뿐입니다.
2. `interval()`은 그 계산 전에 연도를 1~9998로 제한합니다. 가장 큰 결과도 9999-01-01이어서 Python의 한계(9999-12-31) 안에 있습니다.
3. 기준일 계산은 같은 날짜에 시각을 붙일 뿐이어서 범위를 넘지 않습니다.

**동등성이 깨지는 조건:** 연도 상한 9998을 풀거나 더 큰 기간을 더하는 경우.

### X21: 날짜 표기를 다시 확인하는 코드를 제거

| | 코드 |
|---|---|
| 원본 | `if f'{day.year:04d}-{day.month:02d}-{day.day:02d}' != date: raise ValueError('invalid canonical date')` |
| 변이 | 위 확인을 삭제 |

1. 바로 앞의 정규식이 ASCII 숫자로 된 `0000-00-00` 형태만 통과시킵니다.
2. 이어지는 `strptime`은 달력에 없는 날짜를 거부합니다.
3. 두 검사를 통과한 날짜를 같은 자릿수로 다시 쓰면 항상 원래 문자열과 같습니다. 따라서 이 확인이 오류를 내는 일은 없습니다.

**동등성이 깨지는 조건:** 정규식을 느슨하게 바꾸는 경우. 실제로 정규식을 느슨하게 만든 변이 X13은 이 확인이 받쳐 주며, 오류 문구의 차이로 테스트가 탐지합니다.

## 실제 대조 실행

원본과 변이를 같은 입력으로 실행해 결과값, 오류 종류, 오류 문구를 비교했습니다. Python 3.9~3.14의 여섯 버전에서 결과가 모두 같았습니다.

| 확인 | 입력 (버전마다) | 결과 |
|---|---|---|
| X21: `interval()`의 원본과 변이 비교 | 4,752,059개 | 차이 0 |
| X21: 삭제된 확인이 원본에서 오류를 낸 횟수 | 같은 입력 | 0 |
| X20: 원본에서 `OverflowError`가 발생한 횟수 | 같은 입력 | 0 |
| X08: 필드 값의 종류 | 무작위 CSV 20,000개 | 문자열과 `None`뿐 |
| 세 변이의 전체 보고서 비교 | 무작위 CSV 20,000개와 공개 CSV 585건 | 차이 0 |

4,752,059개는 네 자리 연도 전부(10,000), 실제 달력 날짜 전부(3,652,059), 9개 연도의 월·일 숫자 조합 전부(90,000), 시각 숫자 조합 전부(1,000,000)입니다. 무작위 CSV에는 짧은 행, 긴 행, 빈칸, 잘못된 머리글을 섞었습니다.

**확인하지 않은 범위:** 나머지 연도에서 달력에 없는 월·일 조합, 무작위 CSV에 없는 형태, Python 3.9~3.14 이외의 버전, Windows와 macOS. 이 범위의 판단은 위의 코드 분석에만 근거합니다.

## 이 코드를 남겨 두는 이유

세 부분은 지금은 결과에 영향이 없지만, 나중에 주변 코드가 바뀔 때 오류를 막는 안전장치입니다. 시간 검증 코드를 v2.2와 똑같이 유지한다는 원칙에 따라서도 삭제하지 않았습니다.

## 재현

```bash
python equivalence/verify_equivalent_mutants.py --output NEW.json --csv PATH/representative_observation_sample.csv
```

변이 정의는 `mutate_v2_3.py`에서 직접 읽습니다. 실행 결과는 `equivalence/result_python3.*.json`에 있습니다.

---

## English

**Conclusion.** X08, X20 and X21 are judged not to change the behaviour of the current v2.3.0 code, based on code analysis and executed comparison. This is not a machine-checked proof, and the AI that wrote the code made the judgement. Reassess it if the surrounding code changes.

| Mutant | Why it is equivalent | What would break the equivalence |
|---|---|---|
| **X08** removes the `isinstance(..., str)` guard | `DictReader` gives the ten columns only `str` or `None`; surplus values go under the separate key `None`, which both versions check first. Both flag `None`, and both apply the same `strip()` test to text. | A reader that puts other types in the fields |
| **X20** stops catching `OverflowError` | The only arithmetic that could overflow adds one day or one year, after years are limited to 1..9998. The largest result is 9999-01-01, within Python's range. The cutoff calculation only attaches a time to an existing date. | Raising the year limit, or adding longer periods |
| **X21** removes the canonical-date check | The ASCII `####-##-##` pattern and `strptime` run first. Any date that passes both formats back to the same text, so the check can never fail. | A looser pattern. Mutant X13 loosens it; this check then acts as the backstop, and a test detects X13 by its message |

**Executed comparison**, with the same result on Python 3.9 to 3.14 (Linux):

- `interval()`, original against X21: 4,752,059 inputs, 0 differences. In the original, the removed check never fired and `OverflowError` never occurred. The inputs were every four-digit year, every real calendar date, every month-day digit combination for nine years, and every `##:##:##` combination.
- Full reports, original against all three mutants: 20,000 random, mostly irregular CSV files and the public 585-record CSV, 0 differences. Field values were only `str` or `None`.

**Not executed:** impossible month-day combinations in the other years, file shapes outside the random generator, other Python versions, Windows and macOS. There the conclusion rests on the code analysis alone.

The three guards are kept as protection against future changes, and because the temporal code is deliberately identical to v2.2.
