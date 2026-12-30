# CS-NRRM™ Validator v2.2 — External Reviews and Sample Checks

This directory preserves AI-assisted technical reviews and reproduction evidence for CS-NRRM™ Validator v2.2.

## Independent public sample check

[@nootxlm’s December 2026 check](nootxlm-2026-12-12/README.md) used a separate Python script on the public CSV. The founder’s AI-assisted run on synthetic inputs is documented separately within that report. The AI review evidence below concerns Validator v2.2.

## Separate external Validator review — December 14, 2026 (UTC)

[@nootxlm's public forum report](https://discuss.huggingface.co/t/how-do-we-preserve-temporal-uncertainty-in-longitudinal-datasets/193259/19) describes a later assessment of Validator v2.2.0 itself at revision `b3468e263fc0b9d03a65c265474193c9e0ef8b2a`, using synthetic records only. This is distinct from the December 11–12 public CSV check with the contributor's own script.

### Reviewer-reported findings

- The reviewer reported that the validator file matched the published hash and the existing suite passed 39/39 on Python 3.12.3.
- The reviewer described 15 additional behavioral cases and three scale sizes. The original scripts and execution logs for this later review are not reproduced in this summary.
- The reviewer noted that interval overlap and an indeterminate order are counted together in the ambiguity metric, even in some cases where an inversion is impossible.
- Month precision, timezone-suffixed times and leap seconds are outside the tested implementation's supported precision set.
- Certain provenance metadata checks establish field presence rather than semantic correctness; reporting denominators can include invalid records.
- The all-pairs overlap calculation has quadratic growth, which places a limitation on scaling to substantially larger datasets.

These are the reviewer's reported observations, not results independently reproduced for this documentation update. This preliminary external assessment is not certification of the software or independent scientific validation of the private archive. No validator implementation changes are proposed here.

## AI review sources

- Grok (2026-11-24): AI-reported technical review and reproduction results.
- Claude (2026-11-24): AI-reported technical review, additional tests, mutation tests, and locally reproduced Windows execution logs.

## Multi-AI technical review and targeted reproduction — December 30, 2026 (KST)

- [Multi-AI review and scoped reproduction evidence](multi-ai-2026-12-30/CS-NRRM_Validator_v2.2_Public_Review_Synthesis_2026-12-30.md)
- [Targeted issue reproduction report, including execution logs and code](multi-ai-2026-12-30/CS-NRRM_Validator_v2.2_Public_Issue_Reproduction_2026-12-30.md)

The documented automated tests, predefined mutation set and public 585-record CSV results were reproduced at the pinned Validator v2.2 revision in AI-assisted sessions and a subsequent AI-performed local execution. The supplied validation JSON objects matched except for runtime metadata. This supports scoped reproducibility, not independent correctness or human expert certification. A separate historical 32-mutation set detected only 10/32 with the existing test suite (26/32 with additional tests).

Targeted synthetic probes confirmed unresolved CSV parsing and hard-link output safety defects, among other limitations. The unmodified public CSV was separately parsed in strict mode and contained 585 records. v2.2 source and data remain unchanged. Use a disposable working copy and a fresh, distinct output path; see the reports for scope and cautionary instructions. No clinical or private-archive validity is established.

## AI review evidence boundaries

- AI-reported results are distinguished from locally executed test logs.
- The Windows test suite completed 55 tests successfully (39 existing tests plus 16 Claude-proposed tests).
- For Claude's 32 selected mutations, the existing suite detected 10; the expanded suite detected 26.
- Mutation detection is limited to the selected mutations and the runner's nonzero-exit criterion.
- These materials are not an independent certification or a medical/clinical validation.
- The original Validator v2.2 implementation remains unchanged.

See the dated reviewer subdirectories for original responses, code, and execution evidence.
