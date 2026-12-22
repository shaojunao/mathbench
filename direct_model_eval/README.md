# MathBench direct-model evaluation workspace

This directory is the shared, versioned record for the current MathBench direct-model capability tests. It is separate from the proof-harness implementation.

## Current status

| Item | Model / channel | Status | Report |
|---|---|---|---|
| `MB13-OWN-P043` | Kimi 3.2 high / direct Worker | First run: rigorously supported partial result. Fresh complete-proof rerun in progress. | [report](reports/MB13-OWN-P043.md) |
| `MB14-OWN-P050` | Kimi 3.2 high / direct Worker | Exact closed form and complete proof. | [report](reports/MB14-OWN-P050.md) |
| `MB15-T4S-P002` | Kimi 3.2 high / direct Worker | Complete Lean 4 proof and natural-language proof; standard axioms only. | [report](reports/MB15-T4S-P002.md) |

The direct Worker channel is an approved fallback because the proof-harness endpoint was unavailable. No official secret answer key was accessed. Numerical evidence is explicitly separated from exact proof in every report.

## Contents

- `reports/`: self-contained final reports with complete proof processes.
- `manifests/2026-12-22-kimi32-high.json`: machine-readable status and hashes.
- `FAILURE_TAXONOMY.md`: observed failure modes at a useful level of granularity.
- `QUESTION_QA.md`: statement-fidelity and pre-evaluation question QA gates.
- `TRACE_SCHEMA.md`: minimum trace fields needed to distinguish model, harness, checker, and item failures.
- `SCALING_PLAN.md`: proposed broad matrix and deep case-study scaling.
- `RELATED_WORK.md`: CAMEL-AI precedents and their limits.

## Immediate next steps

1. Complete the fresh `MB13-OWN-P043` proof run.
2. Ingest the 30-item step-5 baseline and normalize it to the same schema.
3. Freeze a QA'd item set and run other models under matching budgets.
4. Keep a held-out subset for final validation.
