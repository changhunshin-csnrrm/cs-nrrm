# AI cross-review records

Both reports were written by ChatGPT and are kept exactly as received. They describe release candidates at the time of review. They are AI-assisted reviews, not independent human review, certification or clinical validation.

| File | Reviewed | Result stated in the report |
|---|---|---|
| [ChatGPT_RC2_Cross_Review_2026-12-30.md](ChatGPT_RC2_Cross_Review_2026-12-30.md) | RC2 | "PASS WITH LIMITATIONS". It did not find the exit-code errors E1 to E4, which Claude found in RC2 afterwards |
| [ChatGPT_RC3_Cross_Review_2026-12-31.md](ChatGPT_RC3_Cross_Review_2026-12-31.md) | RC3, whose code is the v2.3.0 code | "PASS WITH LIMITATIONS"; E1 to E4 confirmed as resolved |
| [independent_probes.py](independent_probes.py) | | ChatGPT's probe script, extracted unchanged from its RC1 report |

In these reports, "independent" means that ChatGPT wrote its own test program. It does not mean independent human verification.
