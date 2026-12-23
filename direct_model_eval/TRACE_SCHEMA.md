# Minimum process-trace schema

Each run should emit a JSONL trace with these fields:

- `run_id`, `item_id`, `item_statement_sha256`
- `model`, `effort`, `channel`, exact `harness_version` commit, and comparability cohort
- `seed`, `started_at`, `ended_at`, `wall_seconds`
- `budget`: max seconds, max turns, per-request token cap, total-token-cap policy, retry policy, and token visibility
- `goal_state`: remaining goals/gaps after each major step
- `event`: model output, tool call, tool result, checker feedback, reviewer feedback, stop
- `checker`: name, verdict, evidence, whether it checks the exact statement
- `stop_reason`: model voluntary stop / harness timeout / turn cap / checker failure / formalization failure / statement mismatch / invalid item / completed
- `artifacts`: relative filenames and SHA-256 hashes
- `raw_verdict`, `outcome_class`, and `final_status`: complete / partial / failed / invalid-item
- `harness_flags`: solver/reviewer session mode, `pause_after_final`, reference mode, and role models
- `item_target`: short-target approval/fingerprint status and hash, or `not_applicable`

Trace explains why a run stopped. It does not replace statement-fidelity audit.

Use `BENCHMARK_PROFILE.md` for the frozen flag set and raw-verdict mapping. Use `schemas/run-result.schema.json` for normalized run records.
