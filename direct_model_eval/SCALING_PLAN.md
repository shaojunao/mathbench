# Scaling plan

## Broad matrix

- Use the 30-item step-5 run as the initial frozen set, after question QA.
- Freeze `BENCHMARK_PROFILE.md` before matched runs: harness commit, flags, item/target versions, role models, budgets, and Lean environment.
- Import any older or unmatched step-5 run as a separate legacy cohort; do not pool it with profile runs.
- Run comparison models with matching budgets and tool access.
- Record per-item result, latency, stop reason, checker feedback, and failure type.
- Purpose: failure taxonomy and model comparison, not a precise leaderboard.

## Deep case studies

- Select 5–10 hard items.
- Allow 1–3 hours per item.
- Collect full traces and independent stepwise review.
- `MB13-OWN-P043` is the current deep case study.

## Later main table

Only after standardizing item validity, trace, checker, and cost: approximately 40 items × 4 models × 3 seeds = 480 runs.

## Authoring pilot

- Generate 50–60 candidates.
- Expected 15–25 accepted after QA.
- Hold out 20% from tuning.
- Do not call the loop positive until held-out metrics show improved independent acceptance, lower invalid/ambiguous rate, target difficulty calibration, and no regression.
