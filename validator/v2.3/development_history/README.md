# Development history of v2.3.0

These are preserved development records. **Do not use a release candidate in place of v2.3.0.** The status notes inside each ZIP describe the situation when it was made.

| Stage | Date | What changed | Record |
|---|---|---|---|
| v2.2.0 | 2026-11-24 | Previous published version; unchanged by this work | `validator/v2.2` in the repository |
| RC1 | 2026-12-30 | Fixes for the known v2.2 defects | Not included here; kept by the founder |
| RC2 | 2026-12-30 | R23-01 and R23-02, found by ChatGPT in RC1 | `CS-NRRM_Validator_v2.3.0_RC2.zip`, original file |
| RC3 | 2026-12-30 | E1 to E4, found by Claude in RC2 | `CS-NRRM_Validator_v2.3.0_RC3.zip`, original file |
| v2.3.0 | 2026-12-31 | Same code as RC3; documents and records completed | This package |

## SHA-256

| File | Value |
|---|---|
| RC1 ZIP | `c6fc44a7041331dfe080080a9cd4645c99ca6d634c4d34149b96a9edf235e257` |
| RC2 ZIP | `942e833a8cfec68b991829529f56c1b0564abbba583d102b4905fc624d89fc67` |
| RC3 ZIP | `f62ef77a9db4daf040d0e30983c3ebce00d419bbf310a8f138c0619d6f72ed1b` |
| v2.2.0 validator | `d5f79ffbbfc648e1c1b8f3e8eda95b88290e68600edc7ccf1604eb71364b2e5d` |
| RC1 validator | `7e957079b50acd709aeb5ce967a38738e64a482785ac6e36550e86599cdc5aab` |
| RC2 validator | `d51355c3c2bd9f410d6169ba4e147ae0c3776695d8423f407d44d16817dcb4b6` |
| RC3 validator and v2.3.0 validator | `5382b69d9e8c40851d94bf682ea45057c71e2e943681fa8f98872e00c5402ec7` |

The differences between candidates are recorded as diffs: RC1 to RC2 in `evidence/15_code_changes_rc1_to_rc2.diff` inside the RC2 ZIP, and RC2 to RC3 in [`../evidence/15_code_changes_rc2_to_rc3.diff`](../evidence/15_code_changes_rc2_to_rc3.diff).
