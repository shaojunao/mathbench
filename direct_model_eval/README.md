# MathBench direct-model evaluation workspace

This directory is the shared, versioned record for the current MathBench direct-model capability tests. It is separate from the proof-harness implementation.

## Current status

| Item | Model / channel | Status | Report |
|---|---|---|---|
| `MB13-OWN-P043` | Kimi 3.2 high / direct Worker | Fresh rerun: exact closed form and complete proof; supersedes the first-run partial result. | [report](reports/MB13-OWN-P043-rerun.md) |
| `MB14-OWN-P050` | Kimi 3.2 high / direct Worker | Exact closed form and complete proof. | [report](reports/MB14-OWN-P050.md) |
| `MB15-T4S-P002` | Kimi 3.2 high / direct Worker | Complete Lean 4 proof and natural-language proof; standard axioms only. | [report](reports/MB15-T4S-P002.md) |
| Step-5 historical campaign | Step-5 / historical campaign | 22-record legacy partial cohort imported and audited; not profile-matched. | [legacy import](imports/step5-legacy-22/README.md) |

The direct Worker channel is an approved fallback because the proof-harness endpoint was unavailable. No official secret answer key was accessed. Numerical evidence is explicitly separated from exact proof in every report.

The three direct Worker reports above are the `agent-direct` cohort, not proof-harness `PASS` records. The Step-5 row is the separate legacy cohort described in its import README. At harness commit `35f9bcb`, `MB13-OWN-P043` and `MB14-OWN-P050` are short-answer items without approved entries in `data/short_targets/`; `MB15-T4S-P002` is a formal-proof item. Do not pool the direct Worker outcomes with target-enforced harness runs without a matched rerun.

## Contents

- `imports/step5-legacy-22/`: normalized 22-record Step-5 legacy partial cohort, source configuration, hashes, and audit/preflight reports. Artifact paths are repository-root-relative and reuse `evaluations/step5/` without duplicating raw traces.
- `reports/`: self-contained final reports with complete proof processes.
- `manifests/2026-12-22-kimi32-high.json`: machine-readable status and hashes.
- `FAILURE_TAXONOMY.md`: observed failure modes at a useful level of granularity.
- `QUESTION_QA.md`: statement-fidelity and pre-evaluation question QA gates.
- `TRACE_SCHEMA.md`: minimum trace fields needed to distinguish model, harness, checker, and item failures.
- `BENCHMARK_PROFILE.md`: frozen harness flags, budgets, status mapping, and comparability rules.
- `schemas/run-result.schema.json`: machine-readable normalized run record.
- `SCALING_PLAN.md`: proposed broad matrix and deep case-study scaling.
- `RELATED_WORK.md`: CAMEL-AI precedents and their limits.

## Immediate next steps

1. Obtain the eight omitted Step-5 campaign records and exact campaign configuration, then extend the legacy import to 30 items without inferring missing outcomes.
2. Complete statement-fidelity QA for the full 30-item set; trace integrity and statement-hash consistency are already verified for the 22 exported items, but they are not a mathematical fidelity proof.
3. Provision approved short targets for every selected short-answer item and precompile all selected targets. The seven available short targets and both formal headers in the 22-item export already compile.
4. Rerun all compared models, including step-5, on the same 30 items under matching budgets.
5. Keep a held-out subset for final validation.
