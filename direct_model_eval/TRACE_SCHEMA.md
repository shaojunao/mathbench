# Minimum process-trace schema

Each run should emit a JSONL trace with these fields:

- `run_id`, `item_id`, `item_statement_sha256`
- `model`, `effort`, `channel`, `harness_version`
- `seed`, `started_at`, `ended_at`, `wall_seconds`
- `budget`: max seconds, max turns, token visibility
- `goal_state`: remaining goals/gaps after each major step
- `event`: model output, tool call, tool result, checker feedback, reviewer feedback, stop
- `checker`: name, verdict, evidence, whether it checks the exact statement
- `stop_reason`: model voluntary stop / harness timeout / turn cap / checker failure / formalization failure / statement mismatch / invalid item / completed
- `artifacts`: relative filenames and SHA-256 hashes
- `final_status`: complete / partial / failed / invalid-item

Trace explains why a run stopped. It does not replace statement-fidelity audit.
