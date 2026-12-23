# Task ledger

## Frozen direct-model items

- [x] `MB13-OWN-P043` — fresh complete-proof rerun delivered: exact closed form proved; first-run partial result superseded.
- [x] `MB14-OWN-P050` — exact closed form and complete proof delivered.
- [x] `MB15-T4S-P002` — complete Lean proof delivered.

## Harness readiness

- [x] Freeze the `35f9bcb` benchmark profile, flags, budgets, and outcome mapping.
- [x] Run the regression/comparability audit: 84 tests pass with 2 environmental skips; 155/450 short targets valid.
- [x] Audit the 22 published Step-5 traces: 12,086 events, 24/24 content digests, 22/22 problem hashes, 12,110/12,110 strict JSON/JSONL parses, and 0 confirmed leaks.
- [x] Import the 22 exported Step-5 records as `step5-legacy-nl-review-22-export`, preserving raw verdicts, P017 adjudication, P043 anomaly, and unknown provenance.
- [x] Precompile the seven approved short targets and both formal headers in the 22-item export on pinned Lean/Mathlib: 9/9 pass.
- [ ] Precompile every selected short target in the pinned Lean/Mathlib runtime before matched runs; 13/20 exported short-answer items still lack approved targets.
- [ ] Triage harness robustness findings: corrupt target rows, frozen-header compile loops, mixed citation/structure errors, and formalizer prompt formatting.

## Broad baseline

- [x] Import the 22 available Step-5 records with item/version, evidenced model and role fields, per-item results, retained-event metrics, failure annotations, and repository-relative artifact hashes.
- [ ] Obtain the eight omitted campaign records (positions 11, 12, 13, 22, 25, 28, 29, 30) and exact campaign configuration; extend the import to 30 items without inferring missing outcomes.
- [x] Verify published trace integrity and statement-text/hash consistency for the 22 exported items.
- [ ] QA all 30 statements and references for mathematical fidelity before using them for model comparison.
- [ ] Run the same 30 items on the comparison models with matching budgets.
- [ ] Publish a per-item matrix and failure taxonomy.

## Authoring pilot

- [ ] Generate 50–60 candidate questions.
- [ ] Independent QA for validity, clarity, solvability, and target difficulty.
- [ ] Revise and re-check; target 15–25 accepted items.
- [ ] Hold out 20% from prompt and scoring tuning.
