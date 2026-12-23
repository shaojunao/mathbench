# Task ledger

## Frozen direct-model items

- [x] `MB13-OWN-P043` — fresh complete-proof rerun delivered: exact closed form proved; first-run partial result superseded.
- [x] `MB14-OWN-P050` — exact closed form and complete proof delivered.
- [x] `MB15-T4S-P002` — complete Lean proof delivered.

## Harness readiness

- [x] Freeze the `35f9bcb` benchmark profile, flags, budgets, and outcome mapping.
- [x] Run the regression/comparability audit: 84 tests pass with 2 environmental skips; 155/450 short targets valid.
- [ ] Provision pinned Lean/Mathlib and precompile every selected short target before matched runs.
- [ ] Triage harness robustness findings: corrupt target rows, frozen-header compile loops, mixed citation/structure errors, and formalizer prompt formatting.

## Broad baseline

- [ ] Import the 30-item step-5 run: item IDs/version, model/effort/tool-loop/time/turn configuration, per-item result, latency, failure type, and trace/artifact references.
- [ ] QA all 30 statements and references before using them for model comparison.
- [ ] Run the same 30 items on the comparison models with matching budgets.
- [ ] Publish a per-item matrix and failure taxonomy.

## Authoring pilot

- [ ] Generate 50–60 candidate questions.
- [ ] Independent QA for validity, clarity, solvability, and target difficulty.
- [ ] Revise and re-check; target 15–25 accepted items.
- [ ] Hold out 20% from prompt and scoring tuning.
