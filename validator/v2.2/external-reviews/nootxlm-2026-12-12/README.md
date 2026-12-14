# Independent structural check of the CS-NRRM™ public observation sample

On December 11, 2026 (UTC), Hugging Face contributor [@nootxlm reported an independent check](https://discuss.huggingface.co/t/how-do-we-preserve-temporal-uncertainty-in-longitudinal-datasets/193259/6) of the public CSV. On December 12 the contributor shared the [Python script and console output](https://discuss.huggingface.co/t/how-do-we-preserve-temporal-uncertainty-in-longitudinal-datasets/193259/10). This page summarizes those reported results. The script remains at its original source.

## Input and method

- Dataset — [CS-NRRM™ Public Observation Sample, pinned CSV](https://huggingface.co/datasets/changhunshin/cs-nrrm-observation-sample/resolve/053c7a29815f3000b20aa0ae18f97fb692a7e1ba/representative_observation_sample.csv)
- Hugging Face dataset revision — `053c7a29815f3000b20aa0ae18f97fb692a7e1ba`
- File — `representative_observation_sample.csv`
- Tool — `validate_temporal_structure.py`, a separate standard-library Python script by @nootxlm

The contributor’s script checks file order, sorts records by sequence and compares both neighbor links with the expected IDs. It represents an incomplete date as a range. A chronological conflict occurs when the current range ends before the latest lower bound seen so far. This prefix-maximum check can detect conflicts across intervening records without assigning a missing date.

## Reported public CSV results

| Check | Result |
| --- | --- |
| Records and identifiers | 585 rows and 585 distinct IDs |
| Sequence and file order | 1–585 exactly once each, already in order |
| Previous and next links | 584 adjacent pairs, no link errors |
| Date precision | 34 year-only records at positions 1–34 and 551 day-level records |
| First day-level record | Position 35, 2015-05-21 |
| Time fields | 36 unknown and 549 clock values, no malformed times |
| Date conflicts | 0 adjacent and 0 prefix-maximum conflicts |
| Overall result | PASS, exit code 0 |

## Two synthetic cases, two separate runs

On December 12, Changhun Shin [reported an AI-assisted reproduction](https://discuss.huggingface.co/t/how-do-we-preserve-temporal-uncertainty-in-longitudinal-datasets/193259/9) with unchanged CS-NRRM™ Validator v2.2.0. @nootxlm reported the same inputs separately using the external script’s `--fixtures` option. The examples are synthetic and separate from the 585 records.

| Input in recorded order | @nootxlm’s separate script | Founder’s Validator v2.2.0 run |
| --- | --- | --- |
| `2013-11-01 → 2013 → 2013-02-01` | Adjacent comparisons missed the reversal. Prefix maximum flagged row 3. | FAIL as expected, one `nonadjacent_chronological_inversion` between rows 1 and 3, exit 1 |
| `2013 → 2013` | Both checks accepted the sequence. | PASS, zero issues, exit 0 |

The external fixture run exited with code 0 because both results matched expectations. The founder’s exit codes describe each input separately. Accepting two year-only entries leaves their exact dates and elapsed time unknown.

## Scope

The independent evidence concerns the internal consistency of this public sample at the specified revision. It cannot establish the accuracy of the underlying observations or the completeness of the private archive. The contributor did not independently test Validator v2.2.0 in this exercise. The founder’s reproduction is a separate, AI-assisted test.

Neither result certifies the framework or supports clinical interpretation, treatment claims, causal conclusions, predictions or population-level generalization. CS-NRRM™ remains non-medical and non-clinical.

[External reviews](../README.md) · [Validator documentation](../../README.md) · [Project chronology](../../../../CHRONOLOGY.md)
