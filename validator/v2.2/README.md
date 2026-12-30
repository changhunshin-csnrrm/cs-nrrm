# CS-NRRM™ Validator v2.2

**Structural Validation for Longitudinal Observation Records**

Version: 2.2.0  
Release preparation date: November 24, 2026  
Developer: Changhun Shin  
Framework: CS-NRRM™ (Changhun Shin Natural Recovery Pattern Model)

## Overview

CS-NRRM™ Validator v2.2 is a Python-based structural validation tool for longitudinal observation records.

It is designed to check whether records preserve structural consistency across time, including chronology, continuity, observation identifiers, record relationships, temporal ambiguity, and selected provenance-related metadata.

The validator is non-medical and non-clinical. It does not diagnose conditions, recommend treatments, determine recovery effectiveness, or predict future health outcomes.

## Key Capabilities

- Validate CSV schema and required fields.
- Check observation identifiers and sequence order.
- Verify previous and next observation links.
- Detect chronological inversions and overlapping temporal intervals.
- Record temporal ambiguity and identical timestamps.
- Apply date-boundary validation rules.
- Report confidence and unknown-value counts.
- Generate structured JSON validation results.
- Calculate SHA-256 file-integrity references.

## Requirements

- Python 3.13 (tested with Python 3.13.17 on Windows).
- Python standard library.
- No additional Python packages required for the documented test commands.

## Files

| File | Purpose |
|---|---|
| `validate_csnrrm_v2_2.py` | Validator implementation |
| `test_validate_csnrrm_v2_2.py` | Main automated tests |
| `test_v2_1_mutation_gaps.py` | Additional mutation-gap tests |
| `audit_new_tests.py` | Additional audit regression tests |
| `audit_bug_repro.py` | Date-boundary regression test |
| `mutate_v2_2_with_gaps.py` | Mutation testing script |
| `representative_observation_sample.csv` | Public representative dataset |
| `validation_result_v2_2.json` | Representative validation output |
| `Final_Technical_Audit_v2.2.md` | Technical validation report |

## December 30, 2026 (KST) — AI-assisted reproduction and known issues

Three AI-assisted review sessions reported reproducing the documented tests and public sample results at revision `88b612aa54b2b662bbea68ba9f9368eb63a51c73`. Subsequent targeted execution by ChatGPT reproduced 39/39 automated tests, 30/30 predefined mutation detections, and 585 public records with zero reported structural issues.

**Known unresolved defects in v2.2 (not fixed in this documentation update):**

- P01 — Permissive CSV parsing can accept malformed quoting and hide additional physical lines in a field, even when the expected record count is specified. The public representative CSV itself was separately parsed in strict mode and retained 585 validly parsed records.
- P02 — A hard-linked output path can bypass the existing path guard and overwrite the underlying input file. Use disposable local copies, and always choose a new output path that is not an alias of the input or any existing file.

The 100% mutation score applies only to the 30 predefined mutations. A different November 24 mutation set yielded 10/32 detections using the existing 39 tests and 26/32 with the expanded 55-test suite. These separate results must not be combined.

These findings support reproducibility of the documented sample and tests, not exhaustive correctness, archive completeness, factual authenticity, independent human expert verification, formal certification, or clinical validation.

- [Multi-AI review synthesis](external-reviews/multi-ai-2026-12-30/CS-NRRM_Validator_v2.2_Public_Review_Synthesis_2026-12-30.md)
- [Issue reproduction report and execution evidence](external-reviews/multi-ai-2026-12-30/CS-NRRM_Validator_v2.2_Public_Issue_Reproduction_2026-12-30.md)

This documentation update was prepared with AI assistance. Validator source, tests, public CSV, and checked-in reference JSON remain unchanged.

## Quick Start

Run these commands only in a disposable local working copy, with backups of any valuable files. Do not run against the private archive.

### 1. Run the automated tests

```bash
python -m unittest -v test_validate_csnrrm_v2_2 test_v2_1_mutation_gaps audit_new_tests audit_bug_repro
```

**Reported result:** 39 tests passed.

### 2. Run mutation testing

```bash
python mutate_v2_2_with_gaps.py
```

**Observed result:**

```text
Baseline: PASS
mutants=30 killed=30 survived=0 skipped=0 score=100%
```

All 30 predefined, executed mutations were detected by the test suite.

The mutation score does not establish exhaustive software correctness.

### 3. Validate the representative dataset

Choose a new, unused output filename in the working copy (the example below assumes it does not exist). Do not use the checked-in reference JSON, an existing file, or an alias of the input.

```bash
python validate_csnrrm_v2_2.py representative_observation_sample.csv --expected-count 585 --output validation_result_v2_2_reproduced.json
```

**Reported results:**

- Total records: 585
- Structural validation issues: 0
- High-confidence records: 503
- Medium-confidence records: 48
- Low-confidence records: 34
- Temporally ambiguous adjacent pairs: 34
- All-record overlapping pairs, including ties: 432

These are structural validation results, not clinical findings.

## File Integrity

SHA-256 of `validate_csnrrm_v2_2.py`:

```text
d5f79ffbbfc648e1c1b8f3e8eda95b88290e68600edc7ccf1604eb71364b2e5d
```

SHA-256 of `representative_observation_sample.csv`:

```text
745beb502ee5ed4641ce1b4226315b45973effec304ba965e9513ad7292dfa13
```

Both reference values were confirmed using Windows `certutil` on November 24, 2026.

## Validation Status

| Validation | Reported Result |
|---|---|
| Automated tests | 39 passed |
| Mutation testing | 30/30 killed |
| Surviving mutants | 0 |
| Skipped mutants | 0 |
| Mutation score | 100% |
| Representative CSV | 585 records, 0 reported issues |
| Independent third-party certification | Not obtained |

These results document developer-executed technical testing within a defined scope.

External researchers are encouraged to independently inspect the source code, reproduce the tests, and report discrepancies.

### Independent sample check and founder reproduction

@nootxlm used a [separate script](https://discuss.huggingface.co/t/how-do-we-preserve-temporal-uncertainty-in-longitudinal-datasets/193259/10) to check 585 public records. The founder [reproduced two synthetic cases](https://discuss.huggingface.co/t/how-do-we-preserve-temporal-uncertainty-in-longitudinal-datasets/193259/9) with AI assistance using unchanged Validator v2.2.0. The external check did not test this validator. [Compare the results](external-reviews/nootxlm-2026-12-12/README.md).

## Data and Interpretation Boundaries

The representative CSV is distinct from the founder's original 12-year personal observation archive.

The validator checks structural properties of longitudinal records. It does not establish medical causation, clinical validity, or recovery outcomes.

The preservation of chronology, continuity, context, and provenance is the central purpose of the CS-NRRM™ framework.

## Licensing and Use

Use of this software and related materials is subject to the applicable license and official CS-NRRM™ usage policies.

Do not assume that public availability grants unrestricted commercial implementation, redistribution, or licensing rights.

Consult the official project repository and usage policy before reuse.

## Official References

**Website:** https://www.cs-nrrm.com

**GitHub:** https://github.com/changhunshin-csnrrm/cs-nrrm

**Founder:** Changhun Shin

**ORCID:** 0009-0001-3805-3023

---

*CS-NRRM™ observes time through continuity-preserved longitudinal records. Software validation results should not be interpreted as medical or clinical evidence.*
