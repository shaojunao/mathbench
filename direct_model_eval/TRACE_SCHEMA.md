# Minimum process-trace schema

Each run should emit a JSONL trace with these fields:

- `run_id`, `item_id`, `item_statement_sha256`
- `model`, `effort`, `channel`, exact `harness.commit`, and comparability cohort (`harness_version` is a legacy alias only)
- `seed`, `started_at`, `ended_at`, `wall_seconds`
- `budget`: max seconds, max turns, per-request token cap, total-token-cap policy, retry policy, and token visibility
- `goal_state`: remaining goals/gaps after each major step
- `event`: model output, tool call, tool result, checker feedback, reviewer feedback, stop
- `checker`: name, verdict, evidence, whether it checks the exact statement
- `stop_reason`: model voluntary stop / harness timeout / turn cap / checker failure / formalization failure / statement mismatch / invalid item / completed / unknown
- `artifacts`: filenames and SHA-256 hashes; normalized repository records use repository-root-relative paths unless the importing cohort explicitly documents another base
- `raw_verdict`, `outcome_class`, and `status`: complete / partial / failed / invalid-item (`final_status` in prose maps to `status`)
- `harness`: solver/reviewer session mode, `pause_after_final`, reference mode, role models, budgets, and toolchain
- `item`: item version, short-target approval/fingerprint status, target file hash, and target header digest, or `not_applicable`

Trace explains why a run stopped. It does not replace statement-fidelity audit.

Use `BENCHMARK_PROFILE.md` for the frozen flag set and raw-verdict mapping. Use `schemas/run-result.schema.json` for normalized run records.

Unknown legacy provenance may be recorded as `null` where the schema permits it; explain each gap in `metadata_gaps` rather than inventing a value.
