# Independent post-export Lean rechecks of the Step-5 export

Both formal items in `evaluations/step5/` were independently regraded with `mathbench.grade.grade_lean` against the `data/items.json` statements at audit commit `41e8d7f1adba5e4629087a3dd590a8c8a96512c0` in an independent post-export recheck (not part of the original campaign run).

Environment: Lean `v4.34.0-rc1` (`3447a668783dbce1a8fdb97101dd067687b2b418`), Mathlib `9b397f578e01b6d9c4f5d47fa72ed7a61447b76c`.

## `MB14-T4S-P017`

- Formalization SHA-256: `99ec5c52b4915a208e30c80e6a645a1e4909e4de286cf8485d5b1ae79d00873e`.
- Result: `verdict=pass`, `score=1`, `correct=true`; all checks true (`final_block`, `no_forbidden`, `compiles`, `no_sorry`, `standard_axioms`).
- Axioms: `propext`, `Classical.choice`, `Quot.sound`.
- Theorem: `beta_product_moments_factorial`.
- Lean grading time: 137.73 seconds.
- This supports the export's adjudicated PASS while preserving the original checker GAP as a separate raw verdict.

## `MB15-T4S-P066`

- Formalization SHA-256: `010d11aba28cd0cd79edd96c0085f9aa3d2aa05e00ab3363c510d2b8bf23b1be`.
- Result: `verdict=pass`, `score=1`, `correct=true`; all checks true (`final_block`, `no_forbidden`, `compiles`, `no_sorry`, `standard_axioms`).
- Axioms: `propext`, `Classical.choice`, `Quot.sound`.
- Theorem: `prime_power_subset_product_exponents_23_114`.
- Lean grading time: 47.21 seconds.

Provenance boundary: these results are post-export recompilations. They corroborate the formal artifacts but do not establish historical campaign Lean/Mathlib toolchain versions or rewrite the original checker verdicts (see [step5-22-trace-audit.md](step5-22-trace-audit.md) and [runs.jsonl](../runs.jsonl)).
