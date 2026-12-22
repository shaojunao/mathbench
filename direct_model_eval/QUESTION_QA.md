# Question validity and statement fidelity

A model failure is interpretable only after the item passes question QA.

## Required gates

1. **Statement fidelity**
   - Compare public natural-language statement, Lean definitions/theorem, and grader/reference.
   - Check strengthened hypotheses, weakened conclusions, omitted endpoints, and lost degeneracies.
   - Require an exact-statement wrapper and statement hash.
2. **Reference existence**
   - A reference answer or independently checkable proof must exist.
   - Numerical agreement alone is not a proof for a closed-form item.
3. **Independent solvability**
   - At least one independent solver/reviewer can reproduce the result.
4. **Ambiguity and degeneracy audit**
   - Enumerate boundary cases, measure-zero conventions, and branch choices.
5. **Grader adversarial tests**
   - Test wrong-but-format-valid answers, numerically close answers, branch-sensitive expressions, and missing degeneracies.
6. **Held-out freeze**
   - Keep 20% of accepted items out of prompt and scoring-rule tuning.

Any statement-fidelity mismatch makes the item invalid for model evaluation, regardless of solver outcome.
