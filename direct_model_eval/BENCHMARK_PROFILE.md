# Frozen MathBench benchmark profile

## Purpose

This profile defines the minimum protocol that must be identical across models before results are pooled. A run that cannot be tied to this profile is reported as a separate cohort, not as a directly comparable score.

## Code and item baseline

- Harness commit: `35f9bcbe6820e01d0b1ce8e49286d50bc056320b`.
- Item bank: `data/items.json` at the same commit.
- Short-answer target bank: `data/short_targets/` at the same commit.
- Record the exact item ID, item `version`, and statement SHA-256 for every run. The statement hash uses UTF-8 `json.dumps(statement, sort_keys=True, ensure_ascii=False)` with default separators, matching `short_target.fingerprint`.
- For every short-answer item, record `target_sha256` (byte SHA-256 of the target JSON file), `target_digest` (`row["digest"]`, the SHA-256 of `header(row)`), and approval/fingerprint status.

Any change to the harness commit, item statement, target bank, prompts, role models, tool set, budgets, or environment creates a new profile and cohort.

## Validation status at `35f9bcb`

- Full `tests/` suite: 84 tests, 0 failures, 0 errors, 2 skipped Linux-isolation tests; exit 0. Unit tests mock Lean; they do not compile the real target bank.
- The initial regression audit did not exercise live Lean because its environment had no Lean/Lake/Mathlib. A subsequent Step-5 preflight compiled all seven available short-target headers and both formal-item headers on pinned Lean/Mathlib; see `imports/step5-legacy-22/reports/step5-22-target-preflight.md`. This does not compile the full target bank or prove semantic fidelity. At `35f9bcb`, both single and batch CLIs require `leanenv.available()` before creating a run, even for short-answer items. A pinned Lean/Mathlib environment is therefore a hard prerequisite for every profile run.
- Focused proof-flow suite: 41 tests passed, including all 21 `HarnessFlowTests`.
- Item bank: 700 items = 450 short-answer + 250 formal-proof.
- Short-target bank: 155 approved target files; all 155 match the item statement fingerprint and target digest; 0 stale/invalid/orphan targets.
- Short-target coverage: 155/450 = 34.44%; 295 short-answer items currently lack an approved target and are not ready for target-enforced benchmark runs. Coverage is skewed toward easier items (`dtier1` 66.10% vs `dtier5` 25.37%); dropping missing-target items post hoc biases difficulty and must not be done silently.
- `MB13-OWN-P043` and `MB14-OWN-P050` are among the short-answer items without approved targets; `MB15-T4S-P002` is formal-proof.

## Required flow

Use the no-reference proof harness with:

```text
--no-reference
--solver-session continue
--reviewer-session continue
--pause-after-final
```

Semantics:

- The solver reuses one conversation across drafts within an item.
- The reviewer reuses one conversation across drafts within an item.
- The final checker is a fresh independent context.
- The first final review terminates the item after ACCEPT, GAP, or REVIEW_INCOMPLETE; the batch then proceeds to the next item.
- Earlier non-final reviews may still request revisions.
- The formalizer defaults to the solver model unless `--formalizer` is explicitly set. Record the actual role models from `case.json`.

The equivalent batch command shape is:

```text
python scripts/proof/batch.py <batch> <item-id>... \
  --no-reference --model <solver-model> \
  --solver-session continue --reviewer-session continue \
  --pause-after-final [--checker <model>] [--effort <level>]
```

`batch.py` currently forwards solver/reviewer session flags, `--pause-after-final`, `--checker`, and `--effort`; it does not expose a separate `--formalizer` option. If an independent formalizer is required, use the single-item harness or extend the batch interface in a new committed profile.

## Budgets and request settings

At harness commit `35f9bcb`, the public code uses:

- `max_turns = 300` per item;
- `max_seconds = 7200` per item;
- `max_tokens = 64000` per non-coach request and `8192` per coach request;
- API timeout `950s` for non-coach clients and `90s` for the coach;
- `max_retries = 1` in the client configuration means 1 total attempt and 0 retries.

There is no total token cap across the run, but there is a per-request output cap. `--effort` applies to all roles and requires the Chat Completions protocol. These values must be recorded; they are not inferred from wall time.

## Short-answer eligibility

Commit `35f9bcb` enforces Lean-target grading after a short answer receives reviewer ACCEPT:

- A missing, stale, unapproved, or digest-mismatched target yields `LEAN_TARGET_PENDING`.
- An exact answer that the binder cannot translate yields the immediate terminal verdict `LEAN_ANSWER_UNSUPPORTED`; the solver is not asked to reformat an equivalent supported literal.
- Only a run that reaches final ACCEPT after Lean grading is `PASS`.
- `LEAN_TARGET_PENDING` and `LEAN_ANSWER_UNSUPPORTED` return immediately after natural-language ACCEPT; `--pause-after-final` does not govern them. `stats.json.status="completed"` only means the harness returned normally and must never be used as a pass indicator.

Therefore:

1. A short-answer item without a valid approved target is **not benchmark-ready** under this profile. Classify it as `status="invalid-item"`, `stop_reason="invalid_item"`, and `outcome_class="target_unavailable"` (optionally `failure_types=["harness_blocked"]`), not as a model mathematical failure.
2. `LEAN_ANSWER_UNSUPPORTED` is a grader/interface failure until the item and binder are shown to support the correct exact answer. Preserve the raw verdict and reason.
3. Direct Worker natural-language results remain useful evidence, but they are a separate cohort and must not be relabeled as proof-harness `PASS`.

## Status normalization

Always preserve `raw_verdict` from `status.json` and map it explicitly:

| Raw verdict | Normalized status | Stop reason | Outcome class | Notes |
|---|---|---|---|---|
| `PASS` | `complete` | `completed` | `pass` | Final ACCEPT after required grading. |
| `GAP` | `partial` | `checker_failure` | `final_gap_paused` | Final audit found a mathematical or coverage gap; retain report and draft. |
| `REVIEW_INCOMPLETE` | `failed` | `checker_failure` | `review_incomplete_paused` | Final review could not be validated; not evidence of mathematical inability. |
| `LEAN_TARGET_PENDING` | `invalid-item` | `invalid_item` | `target_unavailable` | Item lacks a valid approved short target. |
| `LEAN_ANSWER_UNSUPPORTED` | `failed` | `formalization_failure` | `answer_binding_unsupported` | Grader could not bind the submitted exact answer; inspect before attributing to the model. |
| `INVALID_PROBLEM` | `invalid-item` | `invalid_item` | `invalid_problem` | Statement/target/rules were rejected as invalid. |
| `INTERRUPTED` | `failed` | `harness_timeout`, `turn_cap`, or `unknown` | `budget_timeout` or `harness_or_api_error` | Use `status.json`, `stats.json`, elapsed time, turn count, and grade artifacts to distinguish. Use `unknown` for non-budget interruptions such as API, validation, or runtime errors. |

A `partial` result is not a success. Do not combine `complete`, `partial`, `failed`, and `invalid-item` into a single accuracy number without publishing all four counts. Keep `target_unavailable` and `answer_binding_unsupported` visible as non-mathematical outcome classes; never silently drop them or count them as mathematical errors.

`status.json` is authoritative for the per-item error type. Both wall-clock deadline exhaustion and the turn cap record `error="TimeoutError"`; distinguish them with `stats.json` budget fields (`turns_used` / `elapsed_seconds`). `batch.py` aborts the remaining queue on `ApiError` and on uncaught `KeyError`; when `batch.jsonl` lacks an `error` field, use the per-item `status.json`.

## Preflight and known limitations

- Preflight every selected short target with the real loader and a pinned Lean/Mathlib compile of `header(row)` before any model runs. Loader hash checks do not prove Lean compilability or semantic fidelity to the natural-language statement.
- Green unit tests are not sufficient: the suite mocks real target loading and Lean execution.
- Treat corrupt target rows, frozen-header compile errors, and mixed citation/structure review errors as harness/item failures. Inspect `grade*.json` and `final*.json` before attributing an `INTERRUPTED` run to the model.
- Do not use `stats.json.status="completed"` as a success flag; use `status.json.verdict` plus the outcome-class mapping above.

## Comparability rule for the 30-item step-5 baseline

The earlier step-5 run may predate `35f9bcb` and may not include mandatory short-answer Lean-target grading. If its harness commit or flags cannot be shown to match this profile:

- import it losslessly as a legacy cohort;
- do not pool its short-answer outcomes with profile runs;
- rerun all 30 items under this profile for a strict matched comparison;
- until then, report only per-item descriptive results and failure modes, not a model ranking.

Formal-proof items may still show useful descriptive differences, but a strict pooled comparison requires matching the harness commit, flags, role models, budgets, item versions, and Lean environment.

## Required run metadata

Each normalized record must include:

- `run_id`, `item_id`, `item_statement_sha256`, item version, target status, target file hash, and target header digest;
- model and effort for solver, reviewer, checker, coach, and formalizer;
- channel and exact harness commit (`harness.commit` is canonical; top-level `harness_version` is a legacy alias only);
- solver/reviewer session mode, `pause_after_final`, reference mode, and tool set;
- max seconds, max turns, per-request token cap, retry policy, and seed policy;
- start/end timestamps, wall time, turns, tool calls, and token usage when visible;
- raw verdict, normalized status, outcome class, stop reason, checker evidence, and failure types;
- Lean/Mathlib versions and compiler result when applicable;
- artifact paths, their path base, and SHA-256 hashes (the Step-5 legacy import uses repository-root-relative paths);
- comparability cohort and any unresolved metadata gaps.
