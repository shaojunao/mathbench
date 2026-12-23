# Step-5 22-item legacy import (`step5-legacy-nl-review-22-export`)

Normalized schema-validated import of the published Step-5 final-review trace export for the legacy cohort **`step5-legacy-nl-review-22-export`**.

## Comparability warning — read before using

- **Partial legacy cohort, 22/30 exported records.** Only the 22 items with a completed final checker report are present. Campaign positions **`11,12,13,22,25,28,29,30`** (8 positions) are missing; their item IDs, outcomes, and stop reasons are unknown and were **not** inferred.
- **Not a complete baseline and not profile-matched.** This is **not a complete 30-item baseline** and **not a matched comparison set** for the frozen `35f9bcb` profile. Historical short answers predate mandatory Lean-target verification and configurable cross-draft sessions.
- **No pooled accuracy or ranking.** Do **not** pool these short-answer outcomes with `35f9bcb` proof-harness runs, relabel historical `ACCEPT` as profile `PASS`, or compute pooled accuracy / model capability rankings from this cohort. Report per-item descriptive results and failure modes only.
- **Complete-baseline prerequisites:** obtaining the eight omitted records plus the exact campaign configuration (and, for a strict matched comparison, a rerun of all 30 items under the frozen `35f9bcb` profile with approved short targets) is required.

## Outcomes, exceptions, and target coverage at a glance

- **Campaign outcomes (`legacy.campaign_outcome` from `index.outcome`):** 16 `ACCEPT` / 2 `PASS` / 4 `GAP`.
- **Checker verdicts (`raw_verdict` and `checker.verdict` from `checker.json.verdict`):** 17 `ACCEPT` / 5 `GAP` (no checker `PASS`).
- **Special cases:**
  - `MB14-T4S-P017`: original checker `GAP` preserved in `raw_verdict` and `checker.verdict`, while campaign `outcome` was adjudicated `PASS` via recompilation (`recheck.json` plus an independent post-export Lean recompilation). Top-level `adjudication` and `legacy.campaign_outcome` record the adjudicated `PASS` separately; `status`/`outcome_class` use `partial` / `final_gap_paused` only as the closest schema class for the original checker state.
  - `MB15-T4S-P066`: checker `ACCEPT` preserved in `raw_verdict`/`checker.verdict`; checker `ACCEPT` plus successful Lean grading maps to `status="complete"`, `outcome_class="pass"` (`legacy.campaign_outcome = "PASS"`), still inside this legacy cohort.
  - `MB13-OWN-P043`: historical `ACCEPT` retained verbatim despite an unmatched closing parenthesis in the preserved final expression; flagged `failure_types=["answer_format_anomaly"]` and not clean correctness evidence without separate adjudication.
- **16 historical short-answer `ACCEPT` records:** `status="complete"` means only that the exported campaign record completed (`outcome_class="unknown"`, `legacy.target_enforced=false`), **not** a `35f9bcb` proof-harness `PASS`. Four short-answer `GAP` records use `status="partial"`, `stop_reason="checker_failure"`, `outcome_class="unknown"`.
- **Short-target coverage (current bank):** **7/20** exported short-answer items have approved targets and **13/20 lack approved targets** (11 of the 16 short-answer `ACCEPT` records lack approved targets); 2 formal items are `not_applicable`. Short targets were not enforced in these historical runs.
- **Artifact paths and layout:** all artifact/reference paths in the JSON files are **repository-root-relative** (`evaluations/step5/...`) and point to the existing tracked export tree. Raw trace files are **not duplicated** in this import directory. Unknown campaign provenance fields are `null` with explicit reasons in `metadata_gaps`, `legacy.null_field_reasons`, and `config.json`.

## Files

- [config.json](config.json) — known provenance, repository layout (`artifact_path_base = repository-root`), explicit `null` + reasons for unknown campaign settings, omitted-position records.
- [items.jsonl](items.jsonl) — exact public statements, canonical statement SHA-256, version/type, target status/hash/digest, submission and related artifact paths/hashes.
- [runs.jsonl](runs.jsonl) — 22 schema-valid normalized records in campaign index order with repository-root-relative artifact paths.
- [summary.json](summary.json) — descriptive counts (no accuracy/ranking), per-item retained metrics/token visibility, omitted positions, comparability caveats, and validation results.
- [import_report.md](import_report.md) — source-to-record mapping, transformations, hash and schema checks, assumptions, unresolved gaps, and leak-scan report.
- [SHA256SUMS](SHA256SUMS) — repository-root-relative SHA-256 manifest covering all 10 non-manifest files in this import directory plus all 71 files under `evaluations/step5/` (81 entries).

Audit and verification reports:

- [reports/step5-22-trace-audit.md](reports/step5-22-trace-audit.md) — public trace export integrity and comparability audit condensation.
- [reports/step5-22-target-preflight.md](reports/step5-22-target-preflight.md) — short-target and formal-header Lean preflight compile results.
- [reports/step5-22-target-preflight.json](reports/step5-22-target-preflight.json) — machine-readable per-item preflight results accompanying the preflight report.
- [reports/step5-22-lean-rechecks.md](reports/step5-22-lean-rechecks.md) — independent post-export Lean recompilation results for the two formal items.
- Raw trace export already tracked in the repository: [evaluations/step5/](../../../evaluations/step5/).

## Verification from the repository root

Run from the repository root (`sha256sum` resolves all paths in the manifest relative to the repository root; expected: 81 files `OK`, exit code 0):

```bash
sha256sum -c direct_model_eval/imports/step5-legacy-22/SHA256SUMS
```

Optional JSON Schema validation (Draft 2020-12; requires `direct_model_eval/schemas/run-result.schema.json` from branch `direct-model-eval-baseline` or a merged workspace containing `direct_model_eval/`, and Python `jsonschema`):

```bash
python - <<'PY'
import json
from pathlib import Path
from jsonschema import Draft202012Validator
root = Path('.')
schema = json.loads((root / 'direct_model_eval/schemas/run-result.schema.json').read_text(encoding='utf-8'))
v = Draft202012Validator(schema)
lines = (root / 'direct_model_eval/imports/step5-legacy-22/runs.jsonl').read_text(encoding='utf-8').splitlines()
assert len(lines) == 22
for i, line in enumerate(lines, 1):
    v.validate(json.loads(line))
print('22/22 records valid against Draft 2020-12 schema')
PY
```
