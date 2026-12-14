# CS-NRRM™ Validator v2.2 — External Reviews and Sample Checks

This directory preserves AI-assisted technical reviews and reproduction evidence for CS-NRRM™ Validator v2.2.

## Independent public sample check

[@nootxlm’s December 2026 check](nootxlm-2026-12-12/README.md) used a separate Python script on the public CSV. The founder’s AI-assisted run on synthetic inputs is documented separately within that report. The AI review evidence below concerns Validator v2.2.

## AI review sources

- Grok (2026-11-24): AI-reported technical review and reproduction results.
- Claude (2026-11-24): AI-reported technical review, additional tests, mutation tests, and locally reproduced Windows execution logs.

## AI review evidence boundaries

- AI-reported results are distinguished from locally executed test logs.
- The Windows test suite completed 55 tests successfully (39 existing tests plus 16 Claude-proposed tests).
- For Claude's 32 selected mutations, the existing suite detected 10; the expanded suite detected 26.
- Mutation detection is limited to the selected mutations and the runner's nonzero-exit criterion.
- These materials are not an independent certification or a medical/clinical validation.
- The original Validator v2.2 implementation remains unchanged.

See the dated reviewer subdirectories for original responses, code, and execution evidence.
