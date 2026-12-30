# CS-NRRM Validator v2.2 — Multi-AI Review and Scoped Reproduction Evidence

**Review and publication-preparation date:** 2026-12-30 (KST)  
**Founder/developer:** Changhun Shin  
**Preparation and review disclosure:** AI-generated synthesis and targeted execution by ChatGPT, incorporating submitted reports from other AI services. No independent human expert review or certification is claimed.  
**Reviewed revision:** `88b612aa54b2b662bbea68ba9f9368eb63a51c73`  
**Scope:** Non-medical structural validation software, the documented tests, and public representative CSV only.  
**Source:** https://github.com/changhunshin-csnrrm/cs-nrrm/tree/88b612aa54b2b662bbea68ba9f9368eb63a51c73/validator/v2.2

## 1. Summary and known limitations

Three AI services (Claude, Grok and ChatGPT) reported reproducing the existing test suite and public 585-record sample at the pinned revision. A subsequent ChatGPT execution in a separate local workspace directly reproduced 39 passing tests, 30/30 predefined mutation kills, and zero reported structural issues in the 585-record sample. Comparison of the three supplied result JSON objects found identical values in every field except runtime metadata.

**Known, unresolved findings in v2.2:**

- Permissive CSV parsing can accept malformed quoting and can absorb additional physical lines into one quoted field while the expected-record-count check still passes. In a disposable synthetic case with 585 expected rows and 100 appended CSV-looking lines, v2.2 reported 585 parsed records and zero issues, while a strict parser rejected the malformed input. The original public CSV was separately parsed with strict mode and contained 585 syntactically parseable records; the public-sample baseline was unchanged.
- A hard-linked output path can bypass the resolved-path equality guard and overwrite the underlying input file. This was reproduced only on disposable synthetic files, not on the public data.
- The existing suite detects 30 of its own 30 predefined mutations, but a **different** 32-mutation set preserved from November 24 was detected only **10/32** by the existing 39 tests (22 survivors). The expanded 55-test suite detected 26/32 (6 survivors). These separate mutation sets cannot be treated as one score or a proof of correctness.

The existing source remains unchanged; these defects are not represented as fixed. They warrant caution when using v2.2 with arbitrary inputs or output paths. A structural PASS does not establish source authenticity, factual correctness, completeness of the private archive, medical effectiveness or clinical validity. Identical deterministic outputs for the same code and input support **reproducibility**, not independent correctness. Targeted robustness probes did not comprehensively test the time-order algorithm.

## 2. Evidence categories

| Category | Scope and status |
|---|---|
| AI document/access responses | Gemini, Google AI Mode, Perplexity reported limited access; no code execution established. |
| AI-reported execution | Claude, Grok, ChatGPT supplied reports that describe runs. Execution histories were not independently authenticated. |
| Direct targeted execution by ChatGPT | The local pinned-file reproduction and 15 probes are documented with execution logs and code in the companion [issue reproduction report](CS-NRRM_Validator_v2.2_Public_Issue_Reproduction_2026-12-30.md). |
| Subsequent AI review and reexecution | Grok reviewed the two reports and recommended wording/limitations changes. Claude separately reported re-running the baseline and all 15 probes with the same classifications, and an additional 3,000-case temporal comparison without mismatch. These are Claude-reported observations, not authenticated independent execution records. |
| External contributor's earlier review | @nootxlm's December 11–12 separate CSV check and December 14 Validator assessment are distinct; see Section 4. |
| Independent human expert verification or formal certification | Not established by this evidence. |

ChatGPT participated in the initial technical review (separate session), synthesis and targeted execution, and prepared this public-facing document. Claude had also read an earlier Claude review in the initial December 30 session. The same model families were used for subsequent document review; none of these repetitions is an independent human peer review. This is not a controlled comparison of AI products.

## 3. Documented results

| Metric | Developer record | Claude (reported) | Grok (reported) | ChatGPT (reported; later direct reproduction also matched) |
|---|---:|---:|---:|---:|
| Automated tests passed | 39/39 | 39/39 | 39/39 | 39/39 |
| Predefined mutations killed | 30/30 | 30/30 | 30/30 | 30/30 |
| Survivors / skips in that set | 0/0 | 0/0 | 0/0 | 0/0 |
| Public records | 585 | 585 | 585 | 585 |
| Structural issues | 0 | 0 | 0 | 0 |
| High / medium / low confidence | 503/48/34 | 503/48/34 | 503/48/34 | 503/48/34 |
| Ambiguous adjacent pairs | 34 | 34 | 34 | 34 |
| All overlaps including ties | 432 | 432 | 432 | 432 |
| Adjacent / all exact ties | 2/3 | 2/3 | 2/3 | 2/3 |
| Unknown region / time | 49/36 | 49/36 | 49/36 | 49/36 |
| Year-only dates | 34 | 34 | 34 | 34 |

Runtime: the developer documented Windows/Python 3.13.17. The three submitted JSON objects recorded Linux/Python 3.13.18 (Claude), 3.12.3 (Grok), and 3.12.16 (ChatGPT). The later ChatGPT targeted execution used Linux/Python 3.12.16. The original Windows environment was not independently rerun in these December 30 AI sessions. Claude reported passing the 39-test suite with multiple Python versions under Linux; this is not exhaustive cross-platform validation.

### Directly compared artifacts

The three supplied parsed JSON objects had the same 14 top-level keys and equal values in 13 fields (including nested counts, the complete pair lists, parameters and the two principal input hashes). Only runtime differed. The equality claim is semantic JSON comparison, not byte-for-byte equality across differing runtimes.

- CSV SHA-256: `745beb502ee5ed4641ce1b4226315b45973effec304ba965e9513ad7292dfa13`
- Validator SHA-256: `d5f79ffbbfc648e1c1b8f3e8eda95b88290e68600edc7ccf1604eb71364b2e5d`
- Claude ZIP: 24/24 manifest-listed member hashes matched; archive integrity check passed.
- ChatGPT follow-up Markdown: all five embedded artifact blocks matched their declared lengths and hashes.
- Grok: the first complete unit-test log was unavailable; the supplied log was the later re-run (0.523 s versus first reported 0.365 s). Both were reported as 39 passing tests.
- Claude follow-up logs likewise explicitly describe complete reruns; ChatGPT distinguishes original preserved logs and a subsequent repeat log.

These checks establish internal consistency of the supplied artifacts, not authenticated provenance of AI execution histories. The raw AI provider artifacts are not distributed with this two-document publication version; readers cannot independently inspect those artifacts unless they are separately supplied. The companion reproduction report embeds the actual logs and executable code from the later ChatGPT run, so readers can rerun that documented procedure on the pinned public source.

## 4. Previously documented external and AI reviews (important context)

**November 24 — Claude and Windows reproduction.** The project's [preserved November external-review README](https://github.com/changhunshin-csnrrm/cs-nrrm/blob/88b612aa54b2b662bbea68ba9f9368eb63a51c73/validator/v2.2/external-reviews/claude-2026-11-24/README.md) documents 55 passing tests (39 existing plus 16 proposed), and separately records 10 killed / 22 survived / 0 skipped of 32 selected mutations using the existing suite, versus 26 killed / 6 survived / 0 skipped with the additional tests. See the [baseline Windows log](https://github.com/changhunshin-csnrrm/cs-nrrm/blob/88b612aa54b2b662bbea68ba9f9368eb63a51c73/validator/v2.2/external-reviews/claude-2026-11-24/claude-mutants-baseline-windows.txt) and [expanded Windows log](https://github.com/changhunshin-csnrrm/cs-nrrm/blob/88b612aa54b2b662bbea68ba9f9368eb63a51c73/validator/v2.2/external-reviews/claude-2026-11-24/claude-mutants-extended-windows.txt). Both the 30/30 and the 10/32 results use selected mutation sets; any nonzero test exit may count as a kill. The surviving mutations have not all been established as equivalent. The November report already discussed arbitrary metadata and control characters, direct audit-module execution, stale Linux documentation and quadratic overlap scaling (revisited as P07, P09, P10 and P13).

**December 11–12 — public CSV structural check.** [@nootxlm's separate script and scope](https://github.com/changhunshin-csnrrm/cs-nrrm/blob/88b612aa54b2b662bbea68ba9f9368eb63a51c73/validator/v2.2/external-reviews/nootxlm-2026-12-12/README.md) concerned the public CSV, not execution of Validator v2.2 itself during that check.

**December 14 — separate external Validator review.** The [external-review index](https://github.com/changhunshin-csnrrm/cs-nrrm/blob/88b612aa54b2b662bbea68ba9f9368eb63a51c73/validator/v2.2/external-reviews/README.md) references @nootxlm's [forum report](https://discuss.huggingface.co/t/how-do-we-preserve-temporal-uncertainty-in-longitudinal-datasets/193259/19) at revision b3468e263fc0b9d03a65c265474193c9e0ef8b2a on synthetic records. The contributor reported 39/39 tests, 15 behavioral cases and three scale sizes, and noted ambiguity, supported date/time precision, metadata presence versus semantics and quadratic scaling. These overlap P07, P08 and P13 in the December 30 work. The current synthesis verified the repository documentation, not the external reviewer's identity, expert qualifications, or independently rerun the original forum experiments. This is not a claim of human expert certification.

## 5. Additional work and issue reproduction

- Claude's 5,000-case comparison reported no mismatches but reused the Validator's interval parser. It therefore does not independently verify date parsing. Its reported 85% coverage figure combined statements and branches and excluded CLI subprocesses.
- ChatGPT's 843 tested synthetic arrays (343 enumerated three-record combinations and 500 randomized sequences) compared temporal metrics to a separate integer-microsecond reference calculation, reusing project CSV fixtures. No discrepancy was reported in the exercised comparisons, not proof for all input formats or possible sequences.
- Claude's subsequent document review reported an additional 3,000-case comparison and matching P01–P15 results; no standalone execution artifacts for that follow-up were provided to the synthesis session. None of these experiments can be combined into one independent test count.

Targeted reproduction was completed in the separate ChatGPT working copy. See [the companion report, including logs and trial code](CS-NRRM_Validator_v2.2_Public_Issue_Reproduction_2026-12-30.md). Of 15 probes, eight reproduced defects or test/operational gaps, three scope limitations, two definition/documentation notes and two observed behaviors. These are not eight defects in the chronological algorithm. The two priority issues are P01 and P02 described in Section 1. Additional work confirmed the expanded P01 case and strict parsing of the original public data on Python 3.12.16 and 3.13.5.

The same-count replacement case also shows why row count and renumbered internal links do not establish completeness of an external archive. The fixed expected-count setting does catch a simple deletion that changes the parsed row count, but not every alteration that preserves that count. P01's malformed-record behavior is a distinct parser defect, not a failure of row-count comparison on well-formed CSV.

## 6. Practical cautions and next steps

- Treat arbitrary external CSV inputs cautiously until strict CSV parsing and related regression tests are addressed.
- Avoid using any output path that could be the input itself or an alias, existing valuable output or the checked-in reference JSON. Use a new, explicitly named output in an isolated local working copy. The existing README command targets `validation_result_v2_2.json`, so its documented invocation may overwrite the reference artifact in a writable checkout; prefer a new filename.
- Subsequent implementation work should address file identity and output safety, explicit empty cutoff rejection, I/O errors and test coverage. A formal severity score was not assigned. The high-priority designation reflects the risk of silent acceptance or data loss, not the frequency of occurrence. Hard links are a specific local-filesystem precondition.
- The provided reproduction script uses disposable temporary directories. **Never run an unmodified historical capture script from another environment:** scripts may contain absolute paths or destructive cleanup of working directories. The original Claude capture ZIP is not distributed here. Review paths and commands before any execution; reproduce only in an expendable working copy with backups. Do not run these probes on original/private records.
- No changes to Validator v2.2, its existing README, or GitHub files were made during these reviews. A future version would require separate regression tests and approval.

**Public interpretation:** The documented unit tests, predefined mutations and public 585-record CSV result are reproducible within the stated scope, supported by AI-reported runs and a later AI-performed local execution. JSON consistency supports reproduction of the same deterministic output, not overall correctness. Additional probes confirmed unresolved robustness issues, particularly permissive CSV quoting and output-path handling. These results are neither independent human validation nor certification, and establish no medical, clinical or factual claim about the original archive.
