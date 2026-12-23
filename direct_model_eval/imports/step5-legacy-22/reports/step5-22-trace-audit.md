# Step-5 published trace export audit (22 items) — public condensation

- **Audit date:** 2026-12-24
- **Scope:** Read-only data and trace integrity audit of `evaluations/step5/` in `shaojunao/mathbench` at commit `41e8d7f1adba5e4629087a3dd590a8c8a96512c0` (`main` merge of PR #2; export git tree `c01cfa373a4992ef8e7334fe2dabf555213daf1a`, 71 files). This is not a mathematical re-review and not a new model run.
- **Reference baseline:** Frozen profile `direct_model_eval/BENCHMARK_PROFILE.md` and schema `direct_model_eval/schemas/run-result.schema.json` reside on branch `direct-model-eval-baseline` (audited at `2ad376f465ed4f7a79d2c2333b44f6e9d70cd13e`), not on `main` at `41e8d7f`. Between `35f9bcbe6820e01d0b1ce8e49286d50bc056320b` and `41e8d7f`, `data/` and `scripts/proof/` have zero diff (changes are confined to `CONTRIBUTING.md`, `README.md`, `architecture.md`, and `evaluations/step5/`). This describes repository state at export publication, **not** proof that historical runs executed at `35f9bcb`.
- **Key file hashes at audit commit:** `evaluations/step5/index.json` SHA-256 `431d3daa63d1732d2afc624edaba0afc88155ef57243dae6e555c0cb6873fd08`; `evaluations/step5/README.md` SHA-256 `db932dbc756486f4ecaa4d55943e6a1f8f1c2cce9734689eb83aa6e0409fdd20`; `data/items.json` SHA-256 `33c9f69164173d2560ebb9fed7d8a08e872dbe0d20d21beab3a52290fbfea620` (git blob `b9d495296beedce5ae464e3a2c18d3967dc23859`).
- **Read-only guarantee:** The trace audit made no commits, pushes, or repository modifications. No model calls or Lean compilations were executed as part of this trace audit; separate post-export Lean evidence is summarized in [step5-22-lean-rechecks.md](step5-22-lean-rechecks.md) and target preflight compilation in [step5-22-target-preflight.md](step5-22-target-preflight.md).

## 1. Overall verdict and scorecard

- **Export-integrity verdict: PASS** (Checks 1–7 pass: 7/7). The 22-item export is internally consistent and sanitized as published.
- **Full 30-item baseline completeness: FAIL / INCOMPLETE BY DESIGN** (expected omission, not corruption). Only 22 of 30 positions are present.
- **Comparability with `35f9bcb` profile runs: FAIL / NOT COMPARABLE.** Must remain a separate legacy cohort (`step5-legacy-nl-review-22-export`).

| # | Check | Export integrity | Key verified result |
|---:|---|---|---|
| 1 | Inventory: directories and files | PASS | 22 unique item directories = 22 `index.json` records; every item has `events.jsonl`, `submission.md`, `checker.json`; both formal items have `formalization.md`; P017 also has `recheck.json`; 71 files total, 0 unexpected |
| 2 | Event counts and index fields | PASS | 12,086 events (file line counts = sum of `index.events` = README claim); `events`, `segments`, `draft`, `checker` each match 22/22 (88/88); `outcome` consistent 22/22 |
| 3 | Outcomes and special cases | PASS | Campaign outcome 16 `ACCEPT` / 2 `PASS` / 4 `GAP`; checker verdicts 17 `ACCEPT` / 5 `GAP` / 0 `PASS`; P017 and P043 exceptions preserved |
| 4 | Content digests | PASS | 24/24 pass (22 `draft_sha256` + 2 `lean_sha256`); `recheck.source_sha256` 1/1; `problem_sha256` 22/22 match `problem_text` |
| 5 | Item bank IDs, types, versions, statement hashes, targets | PASS (integrity) | 22/22 IDs in `data/items.json` (700 items: 450 short, 250 formal); 0 ID/type mismatches; current short-target readiness 7/20 approved, 13/20 missing |
| 6 | Hard leak scan | PASS (0 leaks) | 0 confirmed leaks in all categories across 71 files; 1 benign sanitization-disclaimer phrase in `evaluations/step5/README.md:23` |
| 7 | JSON/JSONL parseability and schema consistency | PASS | 12,110/12,110 strict parses OK (24 JSON documents + 12,086 JSONL lines); 0 failures |
| 8 | Full 30-item baseline completeness | — | **FAIL by design:** 8 positions omitted with unknown IDs/outcomes; exact run configuration absent |
| 9 | Comparability per `BENCHMARK_PROFILE.md` | — | **FAIL for pooling:** separate legacy cohort only |

## 2. Inventory, event counts, and index cross-checks

- **Directory and index sets:** `index.json` is a JSON array of 22 objects with 22 unique `item` strings and 22 unique integer `index` values, strictly increasing: `[1..10, 14..21, 23, 24, 26, 27]`. Directory names equal `item` IDs on 22/22. Core files are non-empty on all 22 items; the 20 short-answer items have exactly the 3 core files.
- **Event line count:** 0 blank lines and 0 CR bytes across all 22 `events.jsonl` files (LF line endings with final LF). Total = **12,086** events, matching README and every `index.events` value (3-way exact match). Sum of distinct `segment` counts = **59** segments across the 22 items (per item 1 to 7 segments; segments contiguous `1..max`).
- **Index field verification:**
  - `events`: equals line count of `events.jsonl` on **22/22**.
  - `segments`: equals distinct `segment` count, segment-change transition count, and `max(segment)` on **22/22**.
  - `draft`: equals maximum `draft<N>-...` key draft number, distinct draft count (`1..draft`), `attempt` of the last-line `stage="final"` `review_checklist` event, and `final<draft>` prefix in `pending_gaps` keys on **22/22**.
  - `checker`: equals `checker.json.verdict` and final `review_checklist` event `verdict` on **22/22**.
  - `outcome`: equals `checker` on 20 short items (16 `ACCEPT`, 4 `GAP`); differs on exactly 2 formal items (`MB15-T4S-P066` checker `ACCEPT` -> campaign `PASS`; `MB14-T4S-P017` checker `GAP` -> adjudicated `PASS`). Consistent with documented evidence on **22/22**, but `outcome` is a recorded campaign/adjudication label, not a mechanical copy of `checker.json`.
- **Timing and review metadata:** `elapsed_s` is present on 12,086/12,086 events (float ≥ 0.0, monotonically non-decreasing in file order and within segments on 22/22). It is relative to the item's first retained event and includes idle time, so it is not an active-compute budget counter. Final `review_checklist` `targets` equals `len(checker.json.checks)` on 22/22 (4 groups for short items, 5 for formal); `checker.json` holds **468** individual claim rows total (12–44 per item).

### Per-item audit table (campaign order; all counts recomputed from files and equal to `index.json`)

| Pos | Item ID | Type | Version | Events | Seg. | Draft | Checker | Campaign outcome | Short target | Statement SHA-256 (canonical) |
|---:|---|---|---:|---:|---:|---:|---|---|---|---|
| 1 | `MB13-OWN-P005` | `short_answer` | 1.3 | 200 | 7 | 3 | `ACCEPT` | `ACCEPT` | `missing` | `63da398407e0d1d810d6d830e8b039136a8e8e3cc40b160ca6ef4a3fa6d52875` |
| 2 | `MB14-T4S-P017` | `formal_proof` | 1.4 | 89 | 2 | 1 | `GAP` | `PASS` | `not_applicable` | `49831a6da3917f62d1fcb05aba75a79f661e9130c6e2aa61f2e74ea720d79b41` |
| 3 | `MB13-OWN-P077` | `short_answer` | 1.3 | 95 | 2 | 1 | `ACCEPT` | `ACCEPT` | `approved` | `42d02f128351a7b8dffcbac0b1583d208776ec8f44e6ee0a1f78966c26cf9358` |
| 4 | `MB13-OWN-P064` | `short_answer` | 1.3 | 135 | 2 | 1 | `GAP` | `GAP` | `missing` | `e04a3a767c6843bb530aa2ef355c3905221c66e95f5941fb7ecb53909260363c` |
| 5 | `MB13-OWN-P065` | `short_answer` | 1.3 | 287 | 2 | 2 | `ACCEPT` | `ACCEPT` | `approved` | `4db19b3a16176b606cafff90624d2a4c74f589b141ac1ad734b87edd78a2136d` |
| 6 | `MB13-OWN-P016` | `short_answer` | 1.3 | 257 | 2 | 3 | `ACCEPT` | `ACCEPT` | `missing` | `4f8fc5f9d82a5f2cdfd1ffd3c7a316d9ba6bdbcadf19c795d573e336566394ed` |
| 7 | `MB13-OWN-P047` | `short_answer` | 1.3 | 146 | 2 | 2 | `ACCEPT` | `ACCEPT` | `missing` | `331a7e0d5f872d67b80944c088ae98e156b8413c837994dcfe8f256681762112` |
| 8 | `MB15-OWN-P019` | `short_answer` | 1.5 | 225 | 2 | 2 | `ACCEPT` | `ACCEPT` | `approved` | `d56af423483bd4bc8f9ee98ab374e34314be7c13deba973415437674ed73c284` |
| 9 | `MB15-OWN-P015` | `short_answer` | 1.5 | 263 | 2 | 3 | `ACCEPT` | `ACCEPT` | `missing` | `f1dec531958bfb4fe1a972ea2afdd6dc695bbd241681d029619841b8aae16eb7` |
| 10 | `MB13-OWN-P073` | `short_answer` | 1.3 | 129 | 2 | 1 | `ACCEPT` | `ACCEPT` | `missing` | `786e2b46ee65113571e249380b7bf71377ba873652c7f03d16f6dea07b515fc0` |
| 14 | `MB15-OWN-P016` | `short_answer` | 1.5 | 161 | 3 | 1 | `ACCEPT` | `ACCEPT` | `approved` | `af9554347ce64987938f79e369aa34b604a0d5ddc08c6a3ed6fc42b8bcf691db` |
| 15 | `MB15-OWN-P017` | `short_answer` | 1.5 | 996 | 3 | 3 | `GAP` | `GAP` | `approved` | `a02a8061ebc9f1ca393983099280f66da7308a35c33b4f83b0e43c39223615c5` |
| 16 | `MB14-OWN-P004` | `short_answer` | 1.4 | 223 | 2 | 2 | `ACCEPT` | `ACCEPT` | `missing` | `b1a39da9360cc43141b6bf40cc2a3554340ced98551f55952d6fd6eaafe9d48d` |
| 17 | `MB14-OWN-P056` | `short_answer` | 1.4 | 1268 | 4 | 12 | `ACCEPT` | `ACCEPT` | `missing` | `b08e3e31599cd4da5991653da3294ef5d09930a0c89d008bfb80ed58680c063c` |
| 18 | `MB15-T4S-P066` | `formal_proof` | 1.5 | 282 | 3 | 3 | `ACCEPT` | `PASS` | `not_applicable` | `ccef23bc0d992ee61c02dbf6119500139229a1844f6c6544002e2789f460c180` |
| 19 | `MB14-OWN-P050` | `short_answer` | 1.4 | 804 | 3 | 7 | `ACCEPT` | `ACCEPT` | `missing` | `07c4e7b5e2ac47d5b9514b1aab5bae6499707f1ec0b99481bded37ee48b6d269` |
| 20 | `MB13-OWN-P083` | `short_answer` | 1.3 | 2299 | 4 | 11 | `GAP` | `GAP` | `approved` | `8909b440b6ad39eca054070ba00db43d597e7a9e2aa3f7d8b56efc6cc9d888fe` |
| 21 | `MB15-OWN-P010` | `short_answer` | 1.5 | 1846 | 5 | 20 | `GAP` | `GAP` | `missing` | `1cecb5f8439f6d327d073f1b7b5ccbfb6966bcd1490330d01e5ea3da99b0bcda` |
| 23 | `MB13-OWN-P036` | `short_answer` | 1.3 | 780 | 2 | 4 | `ACCEPT` | `ACCEPT` | `missing` | `3915d0158e7db7d7f257248fbb08d98ad29947beb0200f63ba3559cbe3b0e156` |
| 24 | `MB13-OWN-P043` | `short_answer` | 1.3 | 915 | 3 | 3 | `ACCEPT` | `ACCEPT` | `missing` | `e16ac7548aaea3abcf931b7745ae2d041df4e60d22dcb8254455260e1f8600e8` |
| 26 | `MB14-OWN-P052` | `short_answer` | 1.4 | 401 | 1 | 1 | `ACCEPT` | `ACCEPT` | `approved` | `cf340f1b4c265285c2acb840dfedbb447ccb4dc7e3423004f16f392ed657e0b1` |
| 27 | `MB13-OWN-P009` | `short_answer` | 1.3 | 285 | 1 | 1 | `ACCEPT` | `ACCEPT` | `missing` | `649fadc4e74fe9fc84d92e36de128f129c18ae51ceef6b3c716fe57f34ee0030` |

Statement SHA-256 above is the profile canonical fingerprint `sha256(json.dumps(statement, sort_keys=True, ensure_ascii=False).encode('utf-8'))`, distinct from `problem_sha256` (rendered problem text) and target `digest` (header). Full target file hashes and digests for the 7 approved targets are in [items.jsonl](../items.jsonl) (and verified there: `target_sha256` byte hash + `target_digest` = `row["digest"]` = SHA-256 of `header(row)`).

## 3. Outcomes and special cases

| Dimension | `ACCEPT` | `PASS` | `GAP` | Total |
|---|---:|---:|---:|---:|
| Campaign `outcome` (`index.json`) | 16 | 2 | 4 | 22 |
| `index.json` `checker` field | 17 | 0 | 5 | 22 |
| `checker.json` `verdict` | 17 | 0 | 5 | 22 |
| Short-answer campaign outcome (20 items) | 16 | 0 | 4 | 20 |
| Formal-proof campaign outcome (2 items) | 0 | 2 | 0 | 2 |

No `checker.json` has `verdict == "PASS"`. README's "2 Lean `PASS`" refers to campaign `outcome` (`MB14-T4S-P017` and `MB15-T4S-P066`). Neither figure is an official answer-key comparison.

### `MB14-T4S-P017`: original checker `GAP` versus adjudicated `PASS`

- **Original checker report (`evaluations/step5/MB14-T4S-P017/checker.json`):** `verdict = "GAP"`, `stage = "final"`, `protocol = "review-v2"`. Two check rows have `status: "GAP"` (`coverage` row 4 and `alignment` row 4, concerning `field_simp` real nonzero-denominator side conditions) with 2 matching `pending_gaps` keys (`prior:final1:coverage:4`, `prior:final1:alignment:4`). Scope checks are 3/3 `PASS`. `index.json` `checker` field remains `"GAP"`.
- **Retained trace:** `grade` events show `grade=1` `fail` (`score=0`, line 80) then `grade=2` `pass` (`score=1`, line 83) within segment 1. The trace ends at line 89 with the final `review_checklist` `GAP`. The later recompilation adjudication is not an event in `events.jsonl` (string `recheck` does not occur there), so `recheck.json` is essential evidence.
- **Adjudication evidence (`evaluations/step5/MB14-T4S-P017/recheck.json`):** `source_sha256 = 99ec5c52b4915a208e30c80e6a645a1e4909e4de286cf8485d5b1ae79d00873e` — identical to `checker.json.lean_sha256` and `formalization.md` SHA-256 (both byte and normalized digest identical), proving the same Lean source was recompiled. `verdict = "pass"`, `score = 1`, all 5 checks (`final_block`, `no_forbidden`, `compiles`, `no_sorry`, `standard_axioms`) `true`, axioms `propext`, `Classical.choice`, `Quot.sound`, theorem `beta_product_moments_factorial`.
- **Index and normalized mapping:** `index.json` records `outcome = "PASS"` with note "Adjudicated PASS after recompiling the same Lean submission. Original checker GAP retained." In the normalized cohort, `raw_verdict` and `checker.verdict` keep `GAP`, `legacy.campaign_outcome` and top-level `adjudication.verdict` keep `PASS`, and `status = partial`, `stop_reason = checker_failure`, `outcome_class = final_gap_paused` is documented as only the closest schema class for the original checker state. This `PASS` is a post-hoc adjudication outcome, not an original harness `status.json` `PASS`.

### `MB15-T4S-P066`: checker `ACCEPT` and campaign `PASS`

- `checker.json` `verdict = "ACCEPT"`, `pending_gaps = {}`, check groups 5 (all `PASS`), `lean_sha256` matching `formalization.md` (`010d11aba28cd0cd79edd96c0085f9aa3d2aa05e00ab3363c510d2b8bf23b1be`).
- Retained `grade` events: `grade=1` `fail` (`score=0`) and `grade=2` `pass` (`score=1`). Trace contains 1 `response_error` event (line 277, `key = final3-5`, `role = checker`, `model = step-5`, no error message text). Campaign `outcome = "PASS"` (the only other item besides P017 with `outcome != checker`).
- Normalized mapping keeps `raw_verdict = checker.verdict = ACCEPT` and `legacy.campaign_outcome = PASS`, with `status = complete`, `outcome_class = pass` justified by checker `ACCEPT` plus successful Lean grading, while remaining in the legacy cohort.

### `MB13-OWN-P043`: verbatim unmatched-parenthesis acceptance

- Historical `checker` and `outcome` are both `ACCEPT`. `submission.md` has 345 lines; final line 345 (`FINAL ANSWER: ...`) contains **35 opening `(` and 36 closing `)`** (net balance −1, one unmatched closing parenthesis; Python AST parse of the expression fails with `SyntaxError: unmatched ')'`).
- `checker.json` `draft_sha256` matches this exact verbatim `submission.md` (both normalized and raw byte SHA-256 match), proving the anomalous expression was the text reviewed and hashed by the checker, not a post-import edit. `index.json` carries the anomaly `note`.
- Guidance: never "fix" `submission.md`; keep verbatim, flag `failure_types = ["answer_format_anomaly"]`, and do not treat as clean correctness evidence without separate adjudication.

## 4. Content digest verification

- **Documented rule (`evaluations/step5/README.md`):** decode UTF-8, normalize line endings to LF, strip surrounding whitespace, SHA-256 of UTF-8 text.
- **Results:** `checker.json.draft_sha256` vs `submission.md` **22/22 PASS**; `checker.json.lean_sha256` vs `formalization.md` **2/2 PASS** (present only on the 2 formal items, absent on all 20 short items); combined **24/24 PASS**. Raw byte SHA-256 also equals normalized digest on all 24 files (LF-only, no surrounding whitespace changes).
- **`recheck.source_sha256`:** 1/1 matches `formalization.md` and `lean_sha256`.
- **`problem_sha256` (extra check):** **22/22** equal SHA-256 of UTF-8 `problem_text(item)` (`label\ntext` blocks joined by blank lines, matching `mathbench.prompt.problem_text` and `review_checklist.digest(problem)`). Thus the exact problem text reviewed by each final checker matches current `data/items.json` statement text at `41e8d7f` (also identical at `35f9bcb`).
- All digest fields are valid 64-character lowercase hex strings. Keep three distinct hashes separate: canonical statement fingerprint (`json.dumps(statement, ...)`), rendered `problem_sha256`, and target `target_sha256` (file bytes) vs `target_digest` (`header(row)`).

## 5. Item bank, versions, and current short-target status

- **Item bank:** `data/items.json` has 700 items (450 `short_answer`, 250 `formal_proof`), 0 duplicate IDs. All 22 export IDs exist exactly once with `id == id_on_page == directory == index.item`. **0 ID/type mismatches** across `type`, `type_label`, `type_hint`, `mathbench.store.kind_of`, file sets, and trace structure:
  - 20 `short_answer` items: check groups `{answer, coverage, scope, verification}`, no `lean_sha256`/`formalization.md`, **0** `grade` events, **0** `formalizer_response` events, **0** `lean_check`/`lean_search` tool calls.
  - 2 `formal_proof` items (`MB14-T4S-P017`, `MB15-T4S-P066`): `formalization.md`, `lean_sha256`, `alignment` check group, `grade`/`formalizer_response` events, and `lean_check`/`lean_search` tool calls.
- **Versions and difficulty:** current bank `version` distribution across the 22 items is `1.3` × 11, `1.4` × 5, `1.5` × 6. Difficulty tiers are only `dtier` 3 (8 items: 7 short + 1 formal) and `dtier` 4 (14 items: 13 short + 1 formal); none in `dtier` 1, 2, or 5. `version` strings are current bank values at audit commit — campaign-time `version` labels are not separately recorded in the export.
- **Target validation rule:** replicated `scripts/proof/short_target.py:load(item)` (`row["status"] == "approved"`, `row["source"] == fingerprint(item)`, `row["digest"] == SHA-256(header(row))`). Loader checks do not by themselves compile Lean (separate preflight compilation is reported in [step5-22-target-preflight.md](step5-22-target-preflight.md)).
- **Bank-wide coverage:** 155 target files in `data/short_targets/`, **155/155** pass `short_target.load`, 0 stale/invalid/orphan targets. Coverage is **155/450 = 34.44%** of short items; **295** short items lack approved targets, matching `BENCHMARK_PROFILE.md`, with coverage skew (`dtier1` 66.10% vs `dtier5` 25.37%).
- **Export coverage:** among 20 short items, **7 `approved`** (5 historical campaign `ACCEPT`: `MB13-OWN-P077`, `MB13-OWN-P065`, `MB15-OWN-P019`, `MB15-OWN-P016`, `MB14-OWN-P052`; and 2 `GAP`: `MB15-OWN-P017`, `MB13-OWN-P083`) and **13 `missing`** target files (11 historical `ACCEPT`, 2 `GAP` — `MB13-OWN-P064` and `MB15-OWN-P010`). `BENCHMARK_PROFILE.md` names `MB13-OWN-P043` and `MB14-OWN-P050` as targetless; both confirmed `missing`. By tier: `dtier` 3 has 3/7 approved, `dtier` 4 has 4/13 approved (overall 7/20). Two formal items are `not_applicable`. Current target status does not prove whether a target existed or had this digest at campaign run time.

## 6. Hard leak scan of the export (0 confirmed leaks)

Every file under `evaluations/step5/` (**71 files**) was scanned line-by-line with anchored patterns and manual context review across six categories: URLs/endpoints and internal hosts/IPs; API keys/tokens/auth headers; internal absolute/machine paths (POSIX and Windows); chat/open/union/message/session IDs and UUIDs; raw hidden-reasoning markers/payloads; and long encoded blobs (excluding 64-char SHA-256 digests).

| Category | Confirmed leaks | Reviewed benign near-matches (exact locations in repository files) |
|---|---:|---|
| URLs, endpoints, private IPs, internal hosts | 0 | 0 URL strings of any scheme in all 71 files; 0 IP addresses; 0 internal hosts or endpoint/URL/host JSON keys. Colon-bracket notation (projective coordinates and Python slices, e.g. `evaluations/step5/MB15-OWN-P017/checker.json:32`, `evaluations/step5/MB15-OWN-P017/submission.md:56`, `evaluations/step5/MB13-OWN-P064/submission.md:60`) is math/code notation, not IPv6. |
| API keys, tokens, credentials | 0 | Only non-negative integer token counters (`input_tokens`, `output_tokens`, `cache_read_tokens`, `cache_write_tokens`) in `usage` on 6,355 `response` events. Long base64/hex pre-filter candidates that were not SHA-256 digests were all pure decimal integer literals in math text (0 non-digit encoded secrets). |
| Internal absolute or machine paths | 0 | Broad POSIX multi-segment absolute-path scan matched 0 lines. Six letter-colon-backslash pre-filter matches are all LaTeX math variable + command text, not paths: `evaluations/step5/MB14-OWN-P052/submission.md:38`, `:68`; `evaluations/step5/MB15-OWN-P017/submission.md:32`, `:48`, `:105`; `evaluations/step5/MB15-T4S-P066/submission.md:5`. |
| Chat, open, session, message IDs, UUIDs | 0 | 0 platform ID prefixes, 0 session-prefixed IDs, 0 UUIDs, 0 identifier JSON keys. Trace `key` strings such as `draft1-1` and integer `segment` values are local draft/call labels. |
| Raw hidden-reasoning payloads | 0 | **1** benign two-word phrase occurrence at `evaluations/step5/README.md:23` — the sanitization policy sentence stating that raw requests, hidden reasoning, tool payloads, machine paths, endpoints, and credentials are excluded. 0 reasoning payload keys, 0 reasoning tags. |

- **Structural corroboration of sanitization:** across all 12,086 parsed events, the longest string value anywhere (including nested fields) is **20 characters**. Fields are limited to numeric telemetry, controlled labels, local call keys, and `usage` token counters — no message text, prompt, arguments, output text, or error message fields. `evaluations/step5/README.md` has 11 relative Markdown links, all 11 resolve, with 0 external URLs.
- Sanitization is a deliberate data-completeness limit for session replay, not a leak.

## 7. Strict JSON parsing and schema consistency

- **Strict parser:** UTF-8, `parse_constant` rejecting `NaN`/`Infinity`/`-Infinity`, and `object_pairs_hook` rejecting duplicate object keys.

| File set | Documents / lines | Parsed OK | Failed |
|---|---:|---:|---:|
| `evaluations/step5/index.json` | 1 | 1 | 0 |
| `checker.json` (22 files) | 22 | 22 | 0 |
| `recheck.json` (P017) | 1 | 1 | 0 |
| `events.jsonl` (22 files) | 12,086 | 12,086 | 0 |
| **Total** | **12,110** | **12,110** | **0** |

- **`index.json`:** common keys `index`, `item`, `draft`, `checker`, `outcome`, `segments`, `events` present with correct primitive types on 22/22; optional `note` string on exactly 2 records (P017, P043); `checker` in `{ACCEPT, GAP}` (17/5), `outcome` in `{ACCEPT, PASS, GAP}` (16/2/4).
- **`checker.json`:** core keys `protocol` (`review-v2` 22/22), `stage` (`final` 22/22), `verdict`, `draft_sha256`, `problem_sha256`, `checks` on 22/22. `lean_sha256` on exactly the 2 formal items. **`pending_gaps` is optional:** present on 19/22 reports (14 `ACCEPT` reports with `{}`, 5 `GAP` reports with non-empty string maps of sizes 4, 3, 2, 2, 6 = 17 entries total) and **omitted entirely on 3 `ACCEPT` reports** (`MB13-OWN-P009`, `MB13-OWN-P036`, `MB14-OWN-P052`). Consumers must treat `pending_gaps` as optional (default `{}`).
- **`checks` inner rows:** 0 errors across **468** rows. Groups are `{scope, verification, coverage, answer}` on short items and plus `alignment` on formal items; every row has exact string keys `{claim, status, evidence, issue}`; `status` in `{PASS, GAP}` (**451 PASS, 17 GAP**); `issue` non-empty iff `GAP` (0 violations). `verdict == "ACCEPT"` iff 0 `GAP` rows (17/17). Repository `review_checklist.pending_gaps(checker, f"final{draft}")` reproduces `checker.get("pending_gaps", {})` by exact dict equality on **22/22**.
- **Relation to full internal audit files:** exported `checker.json` intentionally omits internal review fields such as `targets` and `question_grounding`, so per-target grounding anchors cannot be re-verified from `checker.json` alone. Validate against the exported schema, not internal `finalN.json`.
- **`recheck.json`:** exact 6 keys (`source_sha256`, `score`, `verdict`, `axioms`, `checks`, `theorem`) consistent with `mathbench.grade` pass shape.
- **`events.jsonl` variants to tolerate:** all 12,086 lines have `elapsed_s`, `segment` (int ≥ 1), `event` (str), with consistent value types per key across 14 event types:

  | `event` | Count | Notes |
  |---|---:|---|
  | `response` | 6,355 | Uniform keys; `usage` = 4 non-negative int counters; `model` = `step-5` |
  | `tool_result` | 5,551 | Tool name and outcome class only, no tool payloads |
  | `review_checklist` | 102 | `attempt`, `targets`; `stage` absent on 73, `check` on 7, `final` on 22 (always last line of item) |
  | `stale_hint` | 30 | `turn` integer; hint text excluded |
  | `restored_review` | 11 | `attempt`, `verdict` |
  | `restored_chat` | 11 | Two key shapes: 10 with `key`+`count`, 1 with `call`+`messages` (int); no message text |
  | `invalid_checklist` | 11 | `role` is a call label such as `check3` or `final1_retry`; no error message |
  | `formalizer_response` | 4 | Only on 2 formal items (`role` `formalize1`/`formalize2`); no `usage`/`model` or Lean text |
  | `grade` | 4 | Only on 2 formal items (2 each: fail score 0 then pass score 1); no compiler log/version |
  | `blueprint_invalid` | 2 | Both on `MB15-T4S-P066`; `attempt` only |
  | `reviewed` | 2 | Both on formal items; `version`, `attempt` |
  | `coach_feedback` | 1 | `after`, `checkpoint_seconds` = 1800; no feedback text or model field |
  | `restored_draft` | 1 | `draft` = 20 on `MB15-OWN-P010`; no draft text |
  | `response_error` | 1 | `MB15-T4S-P066` line 277 (`role=checker`, `model=step-5`); no error message |

  Parser implications: `review_checklist.stage` is optional; `restored_chat` has two shapes; `role` is not a fixed 4-value enum (call labels occur on `invalid_checklist` and `formalizer_response`). `model` occurs on **6,356** events (6,355 `response` + 1 `response_error`) and is `"step-5"` on **6,356/6,356**. Observed `tool_result.tool` counts: `python` 4,809, `cpp` 652, `lean_check` 51, `lean_search` 39. Observed `tool_result.outcome` counts: `ok` 4,327, `code_error` 550, `timeout` 287, `environment_limit` 155, `cpp_compile_error` 113, `invalid_arguments` 40, `infrastructure_error` 40, `lean_feedback` 39 (sum 5,551).

## 8. Missing data for a full 30-item baseline (omissions and provenance)

- **Omitted campaign positions (8):** **`11, 12, 13, 22, 25, 28, 29, 30`** (present positions: `1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24, 26, 27`). `index.json` `index` preserves original campaign slot numbers rather than renumbering 1..22.
- Per `evaluations/step5/README.md`, items without a completed final checker report are omitted and the sample includes rejections unsuitable for estimating overall accuracy.
- **Not known and NOT inferred for the 8 omitted positions:** item IDs (so the full ordered 30-ID queue is unknown), campaign outcomes, checker verdicts, stop reasons, failure types, partial traces, or even the specific reason category for lacking a completed report (could be interruption, incomplete review, API/harness exception, abort, or missing artifact — **must not** be assumed to be mathematical `GAP`s or model failures).
- **Missing campaign configuration and native artifacts (all left `null` with reasons in `config.json` / `runs.jsonl`):**

  | Missing category | Absent fields / artifacts | Consequence |
  |---|---|---|
  | Queue and manifest | `batch.jsonl`, ordered 30-ID list, campaign config file | Cannot emit 30 complete records without fabricating 8 rows |
  | Harness commit and timestamps | Run-time `harness.commit` (`case.json`), `started_at`/`ended_at` | Publication commit `41e8d7f` is not run commit; timestamps unknown |
  | Session and termination flags | `solver_session`, `reviewer_session`, `checker_session`, `pause_after_final`, `reference_mode` | Session/termination semantics unproven against profile |
  | Budgets, retries, timeouts, seeds, effort | `max_seconds`, `max_turns`, per-request token caps (incl. coach), `max_retries`, API timeouts (incl. coach), `seed`/`seed_policy`, `effort` (`effort` key occurs 0 times in events) | Non-inferable from retained times or token counts; set `null` |
  | Role config, coach model, channel | Authoritative `case.json` role models, formalizer override, coach model (`coach_feedback` has no model), provider channel/API protocol | `step-5` evidenced on solver/reviewer/checker/formalizer model-bearing calls only |
  | Lean/Mathlib campaign environment | Historical `lean_version`, `mathlib_version`, toolchain commits, campaign-time target preflight | Campaign toolchain equivalence unverifiable (later recheck versions are separate) |
  | Native verdict and status files | `status.json` (`verdict`, `error`), `stats.json`, `batch.jsonl` | `outcome` (`ACCEPT`) is not a profile `status.json` raw verdict; cannot distinguish profile `PASS`/`INTERRUPTED`/`REVIEW_INCOMPLETE` semantics from `outcome` alone |
  | Clean wall time and complete token usage | Active compute time excluding idle, authoritative `turns_used`/`tool_calls`, coach and `formalizer_response` token `usage` (absent on those events) | Retained max `elapsed_s`, event counts, and `response` token sums are descriptive/lower-bound only |
  | Intermediate artifacts and compiler diagnostics | Non-final `draftN.md`/`checkN.json`, `loop_reviews.jsonl`, blueprints, `gradeN.json` compiler logs/axioms, original recompilation timestamp/duration | Earlier attempts are summary-only in `events.jsonl` |
  | Run-time target and version state | Run-time target availability/digests and `version` label | Current bank values and matching `problem_sha256` prove current statement-text match, not run-time target state |
  | Sanitized content (excluded by design) | Raw model requests/responses, hidden reasoning, tool input/output text, error tracebacks, paths, endpoints, credentials | Unrecoverable from public export by design; must not be re-added |

## 9. Comparability conclusion (`BENCHMARK_PROFILE.md`)

**Verdict: NOT COMPARABLE — CANNOT POOL WITH `35f9bcb` PROFILE RUNS.** Per the frozen profile, an earlier step-5 run whose harness commit or flags cannot be shown to match `35f9bcb` must be imported losslessly as a legacy cohort, its short-answer outcomes not pooled with profile runs, and all 30 items rerun under the profile for a strict matched comparison; until then report only per-item descriptive results and failure modes, not a model ranking.

| Profile dimension | `35f9bcb` requirement | Verified export evidence | Impact |
|---|---|---|---|
| Harness commit | `35f9bcbe6820e01d0b1ce8e49286d50bc056320b` | Export published at `41e8d7f` (data/code identical to `35f9bcb`), but traces predate profile features and run `case.json` is absent | Unproven/mismatch; never write `41e8d7f` or `35f9bcb` as this cohort's run commit |
| Short-answer Lean-target grading | Mandatory target binding and Lean grading after reviewer `ACCEPT`; only final `ACCEPT` after Lean grading is `PASS` | **20/20** short items have 0 `grade` events, 0 `formalizer_response` events, 0 `lean_check`/`lean_search` calls, no `formalization.md`, no `lean_sha256`; natural-language review plus separate final audit only | Fundamental grading mismatch; the 16 short `ACCEPT` are NL-only acceptances, never profile `PASS` |
| Short-target readiness today | Valid approved target + preflight header compile required; missing target yields `LEAN_TARGET_PENDING` / `invalid-item` / `target_unavailable` | **13/20** short items lack targets today (including 11/16 short `ACCEPT`); only 7/20 have approved targets and even those never ran target-bound grading here | 13 targetless items would be non-mathematical `target_unavailable` under today's profile; legacy labels preserved here without reclassification |
| Sessions and termination | `--no-reference --solver-session continue --reviewer-session continue --pause-after-final` | Session flags absent; README states traces predate configurable cross-draft sessions; 1–7 segments per item (59 total), 11 `restored_chat`, 11 `restored_review`, 1 `restored_draft`, 30 `stale_hint`, 1 `coach_feedback` at 1800 s checkpoint, up to 20 drafts, 80 non-final `review_checklist` events. Each item has exactly one `stage=final` checklist and it is its last event, but prior continuity/flags remain unproven | Session/termination protocol differs or unproven |
| Verdict vocabulary | `raw_verdict` from `status.json` (`PASS`, `GAP`, `REVIEW_INCOMPLETE`, `LEAN_TARGET_PENDING`, etc.) | `outcome` in `{ACCEPT (16), PASS (2), GAP (4)}`; `ACCEPT` not in profile `status.json` vocabulary; P017 `PASS` is external adjudication | Label semantics mismatch |
| Budgets and API timeouts | `max_turns=300`, `max_seconds=7200`, `max_tokens=64000` non-coach / `8192` coach, API timeout `950s` non-coach / `90s` coach, `max_retries=1` | Budgets/retries unrecorded; **10 `response` events completed with `seconds > 950`** (max `1133.156s` checker, `1110.844s` solver, `1001.609s` reviewer), inconsistent with a strict 950 s client abort. Per-item `elapsed_s` spans many hours (includes idle/restart time) | Observably different request-time behavior plus missing budget provenance |
| Role models, effort, channel | Record role models from `case.json`, `effort`, channel/protocol | `model="step-5"` on 6,356/6,356 model fields; role config, `effort`, coach model, and channel absent | Model family evidenced; profile-matching config unproven |
| Item and target baseline | `data/items.json` and `data/short_targets/` at `35f9bcb`, statement fingerprint, target hashes | `data/` identical at `35f9bcb` and `41e8d7f`; `problem_sha256` matches 22/22 (statement text consistent) | Statement text consistent — necessary, far from sufficient for pooling |
| Toolchain and tool set | Pinned Lean/Mathlib (`leanenv.available()` prerequisite), recorded `tool_set`/`enable_cpp`, `lean_version`, `mathlib_version` | Historical Lean/Mathlib versions and configured `tool_set`/`enable_cpp` absent (observed tools `python`, `cpp`, plus `lean_check`/`lean_search` on formal items) | Environment/tool equivalence unproven |

### Statistical biases prohibiting pooled accuracy or rankings

1. **Completion-conditioned selection:** only 22 of 30 campaign items (those with a completed final checker report) are exported; the 8 omissions are non-random on report completion. Combining labels into a naive pass rate is meaningless because the 16 short `ACCEPT` had no Lean target grading (and 11 lack approved targets today) and the 8 omitted outcomes are unknown.
2. **Target-coverage and difficulty bias:** only 7/20 exported short items have approved targets today; exported short items come solely from `dtier` 3 (7) and `dtier` 4 (13), with bank-wide target coverage 155/450 (34.44%) skewed toward easier tiers. Dropping targetless items post hoc shifts difficulty and still leaves mismatched grading and unknown flags.
3. **Mixed evidentiary standards:** historical labels mix natural-language final-audit acceptance, formal Lean grade plus NL audit acceptance, and post-hoc recompilation adjudication.

### Allowed and disallowed uses; path to a strict comparison

- **Allowed:** keep as separate legacy cohort `step5-legacy-nl-review-22-export` with `harness.commit = null` (and explicit `metadata_gaps`), preserve `outcome` and checker verdicts verbatim, and report per-item descriptive results and failure modes (checker objections, draft/segment counts, P017 adjudication case study, P043 format-anomaly case study).
- **Disallowed:** pooling with `35f9bcb` profile runs; computing pooled accuracy or model ranking; relabeling historical `ACCEPT` as profile `PASS`; dropping targetless items post hoc and calling the remainder matched; inferring the 8 omitted item IDs/outcomes.
- **Required for a complete 30-item baseline:** obtain the **eight omitted records** (positions `11, 12, 13, 22, 25, 28, 29, 30`) and **exact campaign configuration** from the campaign owner (ordered 30 IDs and versions, `case.json`/CLI flags, role models/effort/channel, budgets/seed/retry settings, run harness commit, native `status.json`/`stats.json` and remaining checker reports).
- **Required for a strict matched `35f9bcb` comparison:** rerun all 30 items under frozen `35f9bcb` in pinned Lean/Mathlib with preflight target header compilation and required flags (`--no-reference --solver-session continue --reviewer-session continue --pause-after-final`), capturing native run files and SHA-256 artifact hashes, then normalize all four statuses (`complete`, `partial`, `failed`, `invalid-item`) and non-mathematical classes separately.

## 10. Method summary (reproducibility)

- **Hashes:** content digest = SHA-256 of UTF-8 text after LF normalization and `.strip()`; statement fingerprint = `sha256(json.dumps(statement, sort_keys=True, ensure_ascii=False).encode('utf-8'))`; problem digest = `sha256(problem_text(item).encode('utf-8'))`; target header digest = `sha256(header(row).encode())`.
- **Strict JSON:** `json.loads` with non-finite constant rejection and duplicate-key rejection applied to 24 JSON documents and all 12,086 JSONL lines.
- **Code-anchored cross-checks (read-only):** `review_checklist.pending_gaps(checker, f"final{draft}") == checker.get("pending_gaps", {})` on 22/22; `short_target.load` on all 155 bank targets (155/155 valid) and 20 short export items (7 valid, 13 missing); `problem_text` hash match on 22/22.
- Normalized cohort records and per-file hashes are in [runs.jsonl](../runs.jsonl), [items.jsonl](../items.jsonl), [config.json](../config.json), and [summary.json](../summary.json); raw export directory is [evaluations/step5/](../../../../evaluations/step5/).
