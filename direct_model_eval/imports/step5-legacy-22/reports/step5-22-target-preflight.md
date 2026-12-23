# Step-5 22-item target/header preflight (2026-12-24)

Compiled the seven approved short-answer target headers and the two formal-item headers from the 22-item export on pinned Lean `v4.34.0-rc1` + Mathlib `9b397f578e01b6d9c4f5d47fa72ed7a61447b76c`. Short targets were compiled as `import Mathlib` plus `short_target.header(row)`, matching `leanenv.header_for` behavior for bound items.

## Results

| Item | Type | Target status | Compile result | Seconds |
|---|---|---|---|---:|
| `MB13-OWN-P005` | short_answer | missing | not_compiled | — |
| `MB14-T4S-P017` | formal_proof | not_applicable | pass | 41.807 |
| `MB13-OWN-P077` | short_answer | approved | pass | 5.884 |
| `MB13-OWN-P064` | short_answer | missing | not_compiled | — |
| `MB13-OWN-P065` | short_answer | approved | pass | 5.325 |
| `MB13-OWN-P016` | short_answer | missing | not_compiled | — |
| `MB13-OWN-P047` | short_answer | missing | not_compiled | — |
| `MB15-OWN-P019` | short_answer | approved | pass | 5.565 |
| `MB15-OWN-P015` | short_answer | missing | not_compiled | — |
| `MB13-OWN-P073` | short_answer | missing | not_compiled | — |
| `MB15-OWN-P016` | short_answer | approved | pass | 5.239 |
| `MB15-OWN-P017` | short_answer | approved | pass | 5.19 |
| `MB14-OWN-P004` | short_answer | missing | not_compiled | — |
| `MB14-OWN-P056` | short_answer | missing | not_compiled | — |
| `MB15-T4S-P066` | formal_proof | not_applicable | pass | 7.856 |
| `MB14-OWN-P050` | short_answer | missing | not_compiled | — |
| `MB13-OWN-P083` | short_answer | approved | pass | 4.756 |
| `MB15-OWN-P010` | short_answer | missing | not_compiled | — |
| `MB13-OWN-P036` | short_answer | missing | not_compiled | — |
| `MB13-OWN-P043` | short_answer | missing | not_compiled | — |
| `MB14-OWN-P052` | short_answer | approved | pass | 5.01 |
| `MB13-OWN-P009` | short_answer | missing | not_compiled | — |

## Summary

- Approved short targets: **7/7 compile PASS**.
- Formal item headers: **2/2 compile PASS**.
- Missing approved short targets: **13/20**; not compiled and not benchmark-ready under the target-enforced profile.
- This verifies compilability of the current target headers only; it does not prove semantic fidelity to the natural-language statement and does not repair the historical campaign’s missing Lean grading.
- Detailed compiler logs are audit working evidence; this report records the verified results. Machine-readable per-item results (with exit codes, target hashes/digests, timing, and stdout/stderr digests) are in [step5-22-target-preflight.json](step5-22-target-preflight.json).

Context: preflight of the current short-target bank and formal headers accompanying the legacy cohort `step5-legacy-nl-review-22-export` ([runs.jsonl](../runs.jsonl), [items.jsonl](../items.jsonl)). Campaign-era target enforcement and historical toolchain versions are not established by this preflight.
