# MB14-OWN-P050 — Final Report: Log Length of a Segment Lying Inside a Polygon

- **Item ID:** `MB14-OWN-P050`
- **Title:** *Log Length of a Segment Lying Inside a Polygon*
- **Type:** `short_answer` (`Short answer — closed-form final answer`) · **Field:** Probability theory
- **Grader description on item:** `Short answer · automatic grading (closed-form symbolic equivalence · numerical value only = 0)`
- **Canonical solve channel:** Direct Worker session (`agent-direct fallback` / direct model-capability test; not the proof harness)
- **Result status:** **Exact closed form derived with a complete self-contained proof.** Format validation passes all 7 checks of `grade_short` (`format_valid=True`, `verdict="format-ok"`, `notes=[]`). All exact finite certificates pass, and clean-extraction reproduction regenerates `submission.txt` byte-identically (`clean_run_all_passed: true`).

---

## Executive Summary

Let $\mathcal P$ be the closed polygonal region bounded by the simple counterclockwise 9-gon with vertices
$$(8,0),\ (10,2),\ (9,5),\ (4,7),\ (1,9),\ (5,4),\ (1,5),\ (0,0),\ (7,2).$$
Two points $P,Q$ are drawn independently and uniformly with respect to arc length on the boundary $\partial\mathcal P$, and $A=\{[P,Q]\subseteq\mathcal P\}$ is the event that the closed segment $PQ$ lies in $\mathcal P$. This report determines the exact conditional mean of the logarithm of Euclidean distance, $\mathbb E[\ln|PQ|\mid A]$.

- **Exact answer:** $\mathbb E[\ln|PQ|\mid A]=N/D$, a single closed-form rational quotient of exact algebraic/transcendental expressions of total length **43,029 characters**, reproduced **verbatim with zero omissions and on one line** in **Section 2.2**. The expression uses only exact integer/rational arithmetic and the functions `sqrt`, `log`, `atan`, `polylog(2, ·)`, `re`, together with `I` and `pi` (all in the allowed vocabulary). It is never abbreviated.
- **Approximate scalar value (numerical evaluation only — NOT the exact answer):**
  $$\mathbb E[\ln|PQ|\mid A]=\frac{N}{D}\approx 1.172720005972842229709694735303895343558378271964423119...$$
  To 80 significant digits, the approximate numerical evaluation is
  `1.1727200059728422297096947353038953435583782719644231190224522885129911119852097`.
  The accompanying probability is $\mathbb P(A)\approx 0.530507002639216782559202795605943727256\ldots$. All decimal numbers in this report are approximate rounded evaluations for orientation and cross-checking only; submitting a decimal would score zero under the item's closed-form grading rule.
- **Proof in one paragraph:** Exact integer geometry proves the polygon is simple, counterclockwise of area $42$, with reflex vertices $(4,7),(5,4),(7,2)$ (Lemma L1). Arc-length push-forward reduces the expectation to $N/D$, with $D\ge202$ and $\mathbb P(A)\ge1/9>0$ proved without numerics (Lemmas L2–L5). For each of the 81 ordered edge pairs, visibility changes only across explicit Möbius collinearity curves $\phi_k(u)$; a Constancy Lemma proved by clopen/connectedness arguments (L8) and an exact rational segment-in-polygon decision procedure (L9) turn a pure-standard-library exact rational certificate into an exhaustive, pairwise disjoint partition into **803 labeled open regions** (**389** visible `chi=1`, **414** invisible `chi=0`), leaving only measure-zero curve graphs (L10). This yields 9 diagonal integrals in closed form plus **380** off-diagonal cell integrals evaluated by exact inner antiderivative $\Phi(u,v)$, rational partial fractions over $\mathbb Q$, real log/atan primitives, and branch-safe real dilogarithm primitives with one-sided endpoint limits (Lemmas L11–L15). Like monomials in non-rational basis factors are collected over $\mathbb Q$ to form `N_compact` and `D_compact` (Lemma L16, certified by pure ring expansion to exact `Integer(0)`), and an exact AST/interval-arithmetic theorem proves every leaf and the unique denominator of the final string is well-defined and real (Theorem D4). Deterministic quadrature, antiderivative residual checks, a finite exact grid check, and Sobol quasi-Monte Carlo are reported strictly as independent corroboration and are never used in the proof.
- **Canonical bundle (referenced by relative filename, not required to read this report):** `MB14-OWN-P050-self-contained-bundle.zip` (SHA-256 `247635c4dd0daf8ab44a044329260c582aacdb77905a10b33adf4a6df07ebb58`, 100 entries, containing all source scripts, JSON certificates, clean-run outputs, logs, and `SHA256SUMS.txt`). This report is readable and mathematically self-contained on its own: it contains the full problem statement, the full 43,029-character exact answer, all lemmas and proofs, all principal exact-certificate tables and outputs, full reproduction commands and expected outputs, artifact hashes, and verbatim `D_compact`, `N_compact`, and `proof_body.txt` from which `submission.txt` can be rebuilt byte-for-byte using only Python's standard library (Appendices A and B).

---

## Table of Contents

1. Original Problem Statement, Formal Constraints, Format Rules, and Ambiguity Notes
2. Final Exact Result (exact closed form, approximate numerical values, full 43,029-character verbatim `N/D`, submission structure)
3. Proof Architecture and Evidence-Separation Overview (dependency chain, lemma index, four-way separation of hand proof / exact certificates / deterministic numerical integration / Monte Carlo and floating-point evidence)
4. Complete Mathematical Proof
   - 4.0 Notation and conventions · 4.1 Geometry (L1) · 4.2 Measure reduction, integrability, diagonal (L2–L5)
   - 4.3 Visibility, Möbius curves, root-freeness classifier, Constancy Lemma, exact segment test, partition theorem (L6–L10, Corollary L10.1)
   - 4.4 Exact per-cell integration (L11–L15: endpoint limits, rational partial fractions, inner `Phi`, outer `G_B`, `Li_2` branch-cut safety and endpoint continuity)
   - 4.5 Exact ring assembly and real-domain theorem (L16, D4, Corollary D4.1) · 4.6 Detailed computation-dependence classification
5. Exact Certificates and Key Intermediate Results (geometry and 27 orientation quadruples, full partition certificate and counters, per-pair matrices, domain/exact-leaf/branch-threshold certificates, cell-match and ring-assembly certificates)
6. Numerical and Statistical Evidence — Strictly Separate from Proof (high-precision round-trip, 50-digit per-cell tanh-sinh quadrature, 70-digit antiderivative residual sampling, exact 1,166,400-point finite grid cross-check, whole-boundary Sobol QMC)
7. Reproduction, Validation Evidence, Versions, Commands, Expected Outputs, and Artifact Index
8. Caveats, Limitations, and Scope Notes
- Appendix A. Complete Standalone `D_compact` and `N_compact` Strings (Verbatim, Byte-Exact)
- Appendix B. Verbatim `proof_body.txt` and Byte-Exact Reconstruction of `submission.txt`

---

## 1. Original Problem Statement, Formal Constraints, Format Rules, and Ambiguity Notes

### 1.1 Original Problem Statement (Verbatim)
The input item metadata is:
- `id`: `MB14-OWN-P050`
- `title`: `Log Length of a Segment Lying Inside a Polygon`
- `type`: `short_answer`
- `type_hint`: `Short answer — closed-form final answer`
- `field`: `Probability theory`
- `grade_text`: `Short answer · automatic grading (closed-form symbolic equivalence · numerical value only = 0)`

The `statement` field contains one block with `label` = `Question` and `kind` = `text`. Its `text` is reproduced **character-for-character** below (LaTeX commands such as `\\mathcal P` and `\\mathbb{E}` are exactly as in the original JSON string):

```text
Let $\mathcal P$ be the closed polygonal region (the interior together with the boundary) bounded by the simple polygon whose vertices, in counterclockwise order, are

$$(8,0),\ (10,2),\ (9,5),\ (4,7),\ (1,9),\ (5,4),\ (1,5),\ (0,0),\ (7,2),$$

where consecutive vertices are joined by straight edges and $(7,2)$ is joined back to $(8,0)$.

Two points $P$ and $Q$ are chosen independently, each uniformly at random with respect to arc length on the whole boundary $\partial\mathcal P$ (so a point lands on a given edge with probability proportional to that edge's length).

Let $A$ be the event that the entire closed segment $PQ$ is contained in $\mathcal P$. Touching the boundary or running along it is allowed; in particular, whenever $P$ and $Q$ lie on the same edge, the event $A$ occurs.

Find the exact value of the conditional expectation
$$\mathbb{E}\big[\,\ln|PQ|\;\big|\;A\,\big],$$
where $|PQ|$ is the Euclidean (straight-line) distance between $P$ and $Q$ and $\ln$ is the natural logarithm. (This is the conditional mean of the logarithm of the distance, not the logarithm of the conditional mean distance.)
```

The complete `inputs/problem_statement.json` file (containing all public problem statement fields) is included in the companion bundle `MB14-OWN-P050-self-contained-bundle.zip` (SHA-256 `2835b1783e5eaf412ed05626231fe5a57917dd7fd5a28d5e4eafbf5776700e9f` for `inputs/problem_statement.json`; see Section 7.4).

### 1.2 Formal Definitions, Mathematical Constraints, and Conventions

1. **Polygon and boundary.** The simple closed polygon has 9 vertices in counterclockwise order:
   $V_0=(8,0), V_1=(10,2), V_2=(9,5), V_3=(4,7), V_4=(1,9), V_5=(5,4), V_6=(1,5), V_7=(0,0), V_8=(7,2)$, with $V_9=V_0$ so $(7,2)$ is joined back to $(8,0)$. Edge $e_i$ is the closed straight segment $[V_i,V_{i+1}]$. $\mathcal P$ is the **closed** polygonal region: $\mathcal P=\operatorname{int}(\mathcal P)\cup\partial\mathcal P$, with $\partial\mathcal P=\bigcup_{i=0}^8 e_i$ and area $\operatorname{area}(\mathcal P)=42$ (proved in Lemma L1).
2. **Sampling law.** Two points $P$ and $Q$ are chosen **independently**, each **uniformly with respect to arc length** on the whole boundary $\partial\mathcal P$. Thus a point lands on edge $e_i$ with probability $\ell_i/L_{\mathrm{per}}$, where $\ell_i=|W_i|$ is edge length and
   $$L_{\mathrm{per}}=\sum_{i=0}^8\ell_i=2\sqrt2+\sqrt5+\sqrt{10}+\sqrt{13}+\sqrt{17}+\sqrt{26}+\sqrt{29}+\sqrt{41}+\sqrt{53}\approx40.122848110936664788.$$
   Conditional on landing on edge $e_i$, the point is uniform along $e_i$, i.e. $u\sim\mathrm{Uniform}[0,1]$ in $P_i(u)=V_i+uW_i$. The joint law on $\partial\mathcal P\times\partial\mathcal P$ is $\frac{ds_P\,ds_Q}{L_{\mathrm{per}}^2}$.
3. **Event $A$.** $A=\{[P,Q]\subseteq\mathcal P\}$, where $[P,Q]=\{P+t(Q-P):t\in[0,1]\}$ is the **closed** Euclidean segment and $\mathcal P$ is **closed**. Touching $\partial\mathcal P$ or running along an edge is allowed; for $P,Q$ on the same edge $A$ always occurs (statement explicitly confirms this).
4. **Target quantity.** Compute the exact value of
   $$\mathbb E\big[\ln|PQ|\,\big|\,A\big]=\frac{\mathbb E[\ln|PQ|\,\mathbf 1_A]}{\mathbb P(A)},$$
   where $|PQ|=\sqrt{(P_x-Q_x)^2+(P_y-Q_y)^2}$ is **Euclidean straight-line distance** (not arc-length distance along the boundary) and $\ln$ is the **natural logarithm** (base $e$). It is the conditional mean of the logarithm of distance, **not** $\ln(\mathbb E[|PQ|\mid A])$ and not the logarithm of mean chord length.


### 1.3 Answer Format Rules, Vocabulary, and Expression Length Rules


The submission format enforced by `grade_short` (standalone source `scripts/format_grade.py` in the companion bundle, SHA-256 `78024e90300072e9c473c59386dbd35eb3ef550629e84691ead9ebd80c82d073`, extracted from the benchmark's short-answer grader at source commit `77ba8f01d4e7dd85ed3700da89920ed064bf0723` with package imports for unrelated formal-grading code removed) and by the short-answer proof instructions is:

1. **Outer wrapper:** the response must start with `PROOF:` on its own line followed by a nonempty proof, and end with **exactly one** line matching regular expression `(?m)^[ \t]*FINAL ANSWER:[ \t]*(.*)$`. Nothing non-whitespace may follow the answer expression (`meta["trailing"]` must be `False`), and `count` of `FINAL ANSWER:` lines must be `1` (otherwise a note is recorded; `grade_short` uses the last match, and non-whitespace after it sets `trailing=True` as a note — our submission has `count=1, trailing=False, notes=[]`). `INCOMPLETE PROOF:` is for unresolved proofs and omits `FINAL ANSWER`; we do **not** use it.
2. **Single expression:** no `;`, newline `\n`, or `=` signs inside the answer expression (an assignment `X = expr` form would add a note; we do not use it). Our expression is a single quotient `(<numerator>)/(<denominator>)` on one line.
3. **Allowed identifier vocabulary (`vocabulary_ok`):** every identifier matching `[A-Za-z_][A-Za-z0-9_]*` in the expression must be in `ALLOWED_NAMES` or be a `given_symbols` constant defined in the problem statement with $\ge15$ significant digits (this problem defines **no** such named constants, so `given_symbols` is empty). The complete allowed name set (58 names) is:

```text
Abs, Catalan, E, EulerGamma, Glaisher, I, L, LambertW, Rational, acos, acosh, acot, acoth, acsc, acsch, asec, asech, asin, asinh, atan, atanh, besseli, besselj, besselk, bessely, cos, cosh, cot, coth, csc, csch, elliptic_e, elliptic_f, elliptic_k, elliptic_pi, erf, erfc, erfi, exp, gamma, hyper, im, log, meijerg, pi, polygamma, polylog, re, sec, sech, sin, sinh, sqrt, tan, tanh, zeta, zeta_deriv, zeta_prime
```

   In the final expression only **7** names are actually used: `I, atan, log, pi, polylog, re, sqrt` (`I`, `atan`, `log`, `pi`, `polylog`, `re`, `sqrt`) — all inside the allowed vocabulary. No `^` character appears (`0` occurrences; exponentiation, where needed after SymPy parsing, uses integer/half-integer `Pow` and explicit `sqrt(...)`).
4. **No decimal or float literals (`no_decimal`):** the expression string must not match `FLOAT_RE` = `(?<![\w.])(?:\d+\.\d*|\.\d+)(?:[eE][-+]?\d+)?|(?<![\w.])\d+[eE][-+]?\d+` (no decimal points, no `e`-notation scientific literals). Integer literals parse as SymPy `Integer`, so integer ratios like `17/29` evaluate to exact `Rational(17, 29)` (verified by `parse_expr` with `standard_transformations` producing only `Integer` and `Rational` numeric nodes and zero `Float` nodes). Parsed AST must contain **no `Float`** nodes.
5. **SymPy parsing (`parses`) and closed-form nodes (`no_unevaluated`, `no_free_symbols`):** expression must parse with `parse_expr(..., local_dict=ALLOWED_NAMES-mapped-to-sympy, transformations=standard_transformations, evaluate=True)`. Parsed AST must have **no** `Integral`, `Sum`, `Product`, `Limit`, `Derivative`, `RootOf`, `CRootOf` nodes (`no_unevaluated`), **no free symbols** (`no_free_symbols`), and must not equal `oo`, `-oo`, `zoo`, or `nan`.
6. **Symbolic equivalence vs numerical value (`grade_text`):** grading is by closed-form symbolic equivalence to the true value ("closed-form symbolic equivalence · numerical value only = 0"). Submitting a decimal approximation scores zero; an exact symbolic expression in allowed functions is required.
7. **Expression length and format size limits:**
   - `grade_short` itself imposes **no character-length limit** on the `FINAL ANSWER` expression and no byte-size limit on `submission.txt` (verified by reading the complete grader code in `scripts/format_grade.py` — no length check exists; `inputs/answer_format_rules.json` explicitly notes this).
   - Practical format constraints are only structural: the entire answer must be **one single line** on `FINAL ANSWER: <expr>`, with nothing after it. Our submission file is 75,943 bytes total (proof plus answer) and its `FINAL ANSWER` expression is 43,029 characters on a single line; `grade_short` checks format rules only and imposes no length limit.
   - Our submitted expression has exact length **43,029 characters** (`N` part 40,524 characters plus `D` part 2,500 characters plus separators), is on a single line with no internal newline, and passes `grade_short` with `format_valid=True`, `verdict="format-ok"`, all seven checks `True`, and `notes=[]` (proved in Section 7 and `final_verify.json`).

### 1.4 Ambiguity Notes and Convention Resolutions


1. **Closed segment in closed polygon vs visibility boundary curves.** Because $[P,Q]$ is closed and $\mathcal P$ includes its boundary, segments touching or running along edges belong to $A$. Our decomposition proves label constancy and exact labels on **open** regions $R_c$, and proves the residual set $B_{ij}=[0,1]^2\setminus\bigcup R_c$ is contained in finitely many vertical segments, horizontal lines $v\in\{0,1\}$, and curve graphs $\{(u,F(u))\}$, all of which have **2D Lebesgue measure zero** (Lemma L10 item 2, via Tonelli). Hence labeling those measure-zero boundary curves `chi=0` or `chi=1` does **not** change any integral in $D$ or $N$. Thus the answer is insensitive to boundary-tie conventions on codimension-1 sets.
2. **Shared vertices between edges ($P$ or $Q$ at a vertex).** A point on $\partial\mathcal P$ that is a polygon vertex belongs to two closed edges. Under arc-length measure on $\partial\mathcal P$, the set of pairs where $P$ or $Q$ is a vertex is a finite union of arcs $\{P=V_k\}$ or $\{Q=V_k\}$, each of product measure zero (`ds_P ds_Q` measure $0$). Partitioning into 81 pairs with relative-interior parameters $u,v\in(0,1)$ loses only that measure-zero set (proved in Lemma L2).
3. **Ordered pairs $(i,j)$, not unordered pairs $\{i,j\}$.** $P$ (draw 1) and $Q$ (draw 2) are two independent draws, so the natural sample space is ordered $\partial\mathcal P\times\partial\mathcal P$ with product measure. We sum over **all 81 ordered index pairs $(i,j)$** — off-diagonal pairs $(i,j)$ and $(j,i)$ for $i\ne j$ are both included with full weight $\ell_i\ell_j$, and the 9 diagonal pairs $(i,i)$ have weight $\ell_i^2$. Grouping only unordered pairs without multiplying off-diagonal terms by 2 would be incorrect; we do not do that. (Off-diagonal weighted contributions $D_{ij}$ and $D_{ji}$ are equal by symmetry of $[P_i(u),Q_j(v)]\subset\mathcal P$ under swapping endpoints, which is a useful internal consistency check — see Section 5.3.)
4. **Logarithmic singularity when $P=Q$.** $P=Q$ can only happen on $\partial\mathcal P$ and has 2D Lebesgue measure zero in every parameter square. At such isolated lines/points $\ln|PQ|\to-\infty$, but $\ln|PQ|$ is **Lebesgue integrable** over $[0,1]^2$ with explicit uniform bounds (Lemma L4: $\int|\ln\Delta|\,dv\,du$ bounded by an explicit finite constant). Thus $\mathbb E[\ln|PQ|\mathbf 1_A]$ and $\mathbb E[\ln|PQ|\mid A]$ are finite real numbers (not $-\infty$ or indeterminate). Values on measure-zero sets never enter our integrals.
5. **Well-defined conditioning ($\mathbb P(A)>0$).** Conditioning requires $\mathbb P(A)>0$. We prove it **without numerics**: $D\ge D_{\mathrm{diag}}=202$ and $L_{\mathrm{per}}^2\le9\sum L_{2,i}=1818$ by Cauchy–Schwarz, giving $\mathbb P(A)=D/L_{\mathrm{per}}^2\ge 202/1818=1/9>0$ (Lemma L2). Numerically $\mathbb P(A)\approx0.530507$, well above $1/9$.
6. **Real vs complex branches in the final expression.** SymPy's `log`, `sqrt`, `atan`, and `polylog(2, ·)` are complex-capable functions with principal branches when evaluated on complex inputs. Our Domain Theorem D4 (machine-certified by exact rational AST checks in `verify_expression_exact_leaves.py`) proves that in the **final submitted string** every `log` argument is an exact **positive rational**, every `sqrt` base is an exact **positive rational**, every `atan` argument is an **exact rational**, every unwrapped `polylog(2,z)` has exact rational $z\in[-13/3,-3/13]\subset(-\infty,1)$, and every complex argument inside `re(polylog(2,z))` is an **exact Gaussian rational off the branch cut $[1,\infty)$** with no bare `I` anywhere outside those arguments. Hence real-arithmetic conventions and SymPy principal-branch conventions **coincide identically** on the final string, and the whole expression is real-valued (`re` returns a real part). During intermediate antiderivative construction we used $\ln|\cdot|$ on intervals where signs are constant; before final assembly all such terms are evaluated as exact constants so the final parsed AST contains **zero `Abs` nodes** (`verify_expression_exact_leaves.py` forbids `Abs` and passes).
7. **Exactness of integration and ring assembly vs numerical constants.** The exact symbolic expressions `sI0`, `sI1` and assembled `N_compact`, `D_compact` are mathematical closed forms. Numbers like `nI0`/`nI1` (55 digits) and 60/80-digit decimals in this report are **only numerical evaluations** of exact quantities for orientation and cross-checking; none is substituted into the exact formulas.

---

## 2. Final Exact Result

### 2.1 Exact Closed Form, Structural Components, and Approximate Numerical Values

The exact answer is
$$\mathbb E\big[\ln|PQ|\,\big|\,A\big]=\frac{N}{D}$$
where $D$ and $N$ are exact finite closed-form sums assembled from the 389 exact cell integrals. Their standalone compact strings `D_compact` (2,500 characters, 84 nonzero basis monomials built only from rationals, `sqrt`, and `log`) and `N_compact` (40,524 characters, 1,028 nonzero basis monomials built from rationals, `sqrt`, `log`, `atan`, `pi`, and `polylog`/`re` terms) are reproduced **verbatim** in Appendix A; the complete 43,029-character quotient `(<N_compact>)/(<D_compact>)` is reproduced **verbatim** in Section 2.2 below.

Exact structural components:
- Diagonal contribution to $D$ is exactly the integer
  $$D_{\mathrm{diag}}=\sum_{i=0}^8 L_{2,i}=8+10+29+13+41+17+26+53+5=\mathbf{202}.$$
- Diagonal contribution to $N$ is exactly
  $$N_{\mathrm{diag}}=\tfrac12\big(8\ln 8+10\ln 10+29\ln 29+13\ln 13+41\ln 41+17\ln 17+26\ln 26+53\ln 53+5\ln 5\big)-303 \approx 34.13077826640532710544123380617159744084.$$
- Off-diagonal total contributions (sum over all 72 off-diagonal ordered pairs of the exact cell integrals weighted by $\ell_i\ell_j=\sqrt{L_{2,i}L_{2,j}}$) evaluate numerically to:
  - $D_{\mathrm{off}} \approx 652.032953102220647707924698501386610721$ (so $D = D_{\mathrm{diag}} + D_{\mathrm{off}} = 202 + D_{\mathrm{off}} \approx 854.03295310222064770792469850138661072097741075571951596599$),
  - $N_{\mathrm{off}} \approx 967.4107515966349587272189475186837540248$ (so $N = N_{\mathrm{diag}} + N_{\mathrm{off}} \approx 1001.54152986304028583266018132485535146565927136455498968435$).

High-precision approximate numerical values of the exact quantities (evaluated at 130-digit `mpmath` precision from re-parsed exact expressions in clean-run `build_submission.py`): **the decimal strings below are approximate rounded numerical values, NOT the exact answer and NOT part of `submission.txt`**. The exact answer is solely the closed-form expression `N/D` given in Section 2.2 and `submission.txt`.

- **Conditional expectation $\mathbb E[\ln|PQ|\mid A]=N/D$ (80 significant digits):**
  `1.1727200059728422297096947353038953435583782719644231190224522885129911119852097`
- Cross-check $\mathbb E[\ln|PQ|\mid A]$ recomputed as `N_val / D_val` separately at 130 dps (`N_over_D_80sig_digits`): `1.1727200059728422297096947353038953435583782719644231190224522885129911119852097`
  (identical to all 80 printed digits; exact difference `< 1e-100` asserted in `ALL_VERIFIED`).
- **Denominator $D$ (60 significant digits):**
  `854.03295310222064770792469850138661072097741075571951596599`
- **Numerator $N$ (60 significant digits):**
  `1001.54152986304028583266018132485535146565927136455498968435`
- **Probability $\mathbb P(A)=D/L_{\mathrm{per}}^2$ (60 significant digits):**
  `0.530507002639216782559202795605943727256007354873527869735677`
  (exact perimeter $L_{\mathrm{per}}=40.122848110936664787816530551739921501854993971851\ldots$, $L_{\mathrm{per}}^2=1609.8429405332938901239734086740061194848176670029\ldots$, numerical evaluation only).
- Exact cell-sum totals stored at 55 digits in `out/exact_totals_numeric.json`: $D = $ `854.032953102220647707924698501386610720977410755719516`, $N = $ `1001.54152986304028583266018132485535146565927136455499`, $E = $ `1.172720005972842229709694735303895343558378271964423119`.

Separate exact pieces `D_compact` (2,500 bytes, SHA-256 `01df79eae86453f4c45f0aa3d31665c5b821eb9e8257548c3c5cce75fc6ebe5c`) and `N_compact` (40,524 bytes, SHA-256 `b0ba610769423e38619b8e6e4b73ab3df43ec6bd53fa4d0406e10a1efb2c834d`): their complete contents are reproduced as byte-exact `file=` blocks in **Appendix A** of this report (and stored in the bundle under `reproduced_clean_run/out/D_compact.txt` and `reproduced_clean_run/out/N_compact.txt`, also regenerated at `out/D_compact.txt` and `out/N_compact.txt` by running the pipeline). Section 2.2 below gives their exact quotient.

**Requested scalar form, explicitly labeled approximate:** $\mathbb E[\ln|PQ|\mid A] = N/D \approx 1.172720005972842229709694735303895343558378271964423119...$ is an **approximate numerical evaluation** (truncation of the decimal expansion, not an exact closed form and not the submitted answer). The exact answer is exclusively the closed-form quotient in Section 2.2 and `submission.txt`.

### 2.2 Complete Exact Answer Expression (`N/D`, 43,029 Characters, Verbatim, Zero Omissions)

The block below is the complete `answer_compact_v1.txt` payload. Its content is **exactly 43,029 characters** (no newline inside, no trailing newline — `bytes=43029`), SHA-256 **`6fc25cb704792f9fb6ca90cbf0281bf087e0dc31bb03cf7e53d31591adee528a`**, reproduced byte-identically from clean extraction (Section 7.4). It has shape `(<N_compact>)/(<D_compact>)` with `len('(' + N_compact + ')/(' + D_compact + ')') = 1 + 40524 + 3 + 2500 + 1 = 43029`. **Nothing is abbreviated, elided, or line-wrapped.** The single line between the fence header and closing fence is the complete mathematical answer $\mathbb E[\ln|PQ|\mid A]$:

````file=answer_compact_v1.txt sha256=6fc25cb704792f9fb6ca90cbf0281bf087e0dc31bb03cf7e53d31591adee528a bytes=43029
((-303+(4)*((log(8)))+(-12)*((sqrt(5)))+(2/5)*((log(2))*(sqrt(5)))+(-28/5)*((atan(1/2))*(sqrt(5)))+(-3)*((log(5))*(sqrt(5)))+(12/5)*((atan(3/2))*(sqrt(5)))+(2)*((log(10))*(sqrt(5)))+(29/5)*((log(13))*(sqrt(5)))+(4/5)*((pi)*(sqrt(5)))+(-39/7)*((sqrt(58)))+(-282955/14848)*((log(2))*(sqrt(58)))+(-2511/2842)*((log(14))*(sqrt(58)))+(-475/812)*((atan(1/3))*(sqrt(58)))+(-69/116)*((log(13))*(sqrt(58)))+(-57/49)*((polylog(2, -8/19))*(sqrt(58)))+(-57/49)*((re(polylog(2, 8/29 + 56*I/87)))*(sqrt(58)))+(-57/98)*((log(232)**2)*(sqrt(58)))+(55865/103936)*((log(29))*(sqrt(58)))+(117/51968)*((log(45472))*(sqrt(58)))+(71/58)*((atan(3/2))*(sqrt(58)))+(1433/1624)*((log(5))*(sqrt(58)))+(839/2842)*((log(7))*(sqrt(58)))+(-88047/12992)*((log(3))*(sqrt(58)))+(-114/49)*((log(14))*(log(2))*(sqrt(58)))+(-57/49)*((log(2))*(log(392))*(sqrt(58)))+(-57/49)*((log(19))*(log(7))*(sqrt(58)))+(-57/98)*((log(29))*(log(7))*(sqrt(58)))+(-57/98)*((log(261))*(log(7))*(sqrt(58)))+(-57/98)*((log(45472))*(log(7))*(sqrt(58)))+(114/49)*((log(19))*(log(2))*(sqrt(58)))+(57/49)*((log(2))*(log(29))*(sqrt(58)))+(57/49)*((log(2))*(log(261))*(sqrt(58)))+(57/49)*((log(2))*(log(45472))*(sqrt(58)))+(57/49)*((log(14))*(log(7))*(sqrt(58)))+(57/98)*((log(392))*(log(7))*(sqrt(58)))+(-159885/181888)*((log(209))*(sqrt(58)))+(-70131/181888)*((log(112))*(sqrt(58)))+(-29163/51968)*((log(153))*(sqrt(58)))+(-117/25984)*((log(1653))*(sqrt(58)))+(57/49)*((polylog(2, -3/8))*(sqrt(58)))+(57/49)*((re(polylog(2, 57/232 + 133*I/232)))*(sqrt(58)))+(57/98)*((log(1653)**2)*(sqrt(58)))+(519/812)*((atan(25/19))*(sqrt(58)))+(5571/812)*((atan(1/4))*(sqrt(58)))+(-171/49)*((log(2)**2)*(sqrt(58)))+(1367529/363776)*((log(57))*(sqrt(58)))+(-171/49)*((log(1653))*(log(2))*(sqrt(58)))+(-57/49)*((log(112))*(log(14))*(sqrt(58)))+(-57/49)*((log(19))*(log(57))*(sqrt(58)))+(-57/98)*((log(29))*(log(57))*(sqrt(58)))+(-57/98)*((log(261))*(log(57))*(sqrt(58)))+(-57/98)*((log(45472))*(log(57))*(sqrt(58)))+(-57/98)*((log(112))*(log(392))*(sqrt(58)))+(57/49)*((log(14))*(log(57))*(sqrt(58)))+(57/49)*((log(112))*(log(19))*(sqrt(58)))+(57/98)*((log(112))*(log(29))*(sqrt(58)))+(57/98)*((log(392))*(log(57))*(sqrt(58)))+(57/98)*((log(112))*(log(261))*(sqrt(58)))+(57/98)*((log(112))*(log(45472))*(sqrt(58)))+(12221/7424)*((log(2057))*(sqrt(58)))+(182/29)*((atan(1/11))*(sqrt(58)))+(-103/116)*((log(61))*(sqrt(58)))+(-71/58)*((atan(1/2))*(sqrt(58)))+(-89/58)*((atan(11/13))*(sqrt(58)))+(89/58)*((atan(40/13))*(sqrt(58)))+(-18/5)*((sqrt(26)))+(-6655/3328)*((log(2057))*(sqrt(26)))+(-647/130)*((atan(1/4))*(sqrt(26)))+(-2103/4394)*((log(3))*(sqrt(26)))+(17/52)*((log(10))*(sqrt(26)))+(189/50)*((log(2)**2)*(sqrt(26)))+(-27/25)*((polylog(2, -3/8))*(sqrt(26)))+(-27/25)*((re(polylog(2, 9/104 + 45*I/104)))*(sqrt(26)))+(-27/50)*((log(351)**2)*(sqrt(26)))+(243/50)*((log(3)**2)*(sqrt(26)))+(-98764097/14060800)*((log(13))*(sqrt(26)))+(153171/2812160)*((log(10400))*(sqrt(26)))+(-9/20)*((log(5))*(sqrt(26)))+(421/8320)*((log(351))*(sqrt(26)))+(2079/1664)*((log(99))*(sqrt(26)))+(7289/41600)*((log(80))*(sqrt(26)))+(10683/16640)*((log(153))*(sqrt(26)))+(471645021/14060800)*((log(2))*(sqrt(26)))+(-54/25)*((log(3))*(log(80))*(sqrt(26)))+(-27/50)*((log(13))*(log(80))*(sqrt(26)))+(-27/50)*((log(117))*(log(80))*(sqrt(26)))+(-27/50)*((log(10400))*(log(80))*(sqrt(26)))+(27/25)*((log(13))*(log(3))*(sqrt(26)))+(27/25)*((log(10))*(log(80))*(sqrt(26)))+(27/50)*((log(200))*(log(80))*(sqrt(26)))+(81/25)*((log(2))*(log(351))*(sqrt(26)))+(-51633/87880)*((log(765))*(sqrt(26)))+(-12528/10985)*((log(72))*(sqrt(26)))+(-463/325)*((log(130))*(sqrt(26)))+(51633/87880)*((log(1352))*(sqrt(26)))+(27/25)*((polylog(2, -3/13))*(sqrt(26)))+(27/25)*((re(polylog(2, 9/169 + 45*I/169)))*(sqrt(26)))+(1201/65)*((atan(1/13))*(sqrt(26)))+(-647/130)*((atan(32/9))*(sqrt(26)))+(64477/43940)*((log(65))*(sqrt(26)))+(-27/25)*((log(10))*(log(130))*(sqrt(26)))+(-27/50)*((log(130))*(log(200))*(sqrt(26)))+(54/25)*((log(130))*(log(3))*(sqrt(26)))+(27/50)*((log(13))*(log(130))*(sqrt(26)))+(27/50)*((log(117))*(log(130))*(sqrt(26)))+(27/50)*((log(10400))*(log(130))*(sqrt(26)))+(4768/2197)*((log(2720))*(sqrt(26)))+(-19/4)*((atan(1/11))*(sqrt(26)))+(5/52)*((log(61))*(sqrt(26)))+(-375/52)*((atan(28/3))*(sqrt(26)))+(375/52)*((atan(41/3))*(sqrt(26)))+(73/4)*((atan(1/8))*(sqrt(26)))+(-5)*((sqrt(82)))+(-50656/561249)*((log(117))*(sqrt(82)))+(-1222729/2244996)*((log(13))*(sqrt(82)))+(-15895/124722)*((log(246))*(sqrt(82)))+(-25177/110864)*((log(41))*(sqrt(82)))+(-6241/332592)*((log(106272))*(sqrt(82)))+(-5245/166296)*((log(1352))*(sqrt(82)))+(7/162)*((log(7))*(sqrt(82)))+(-919/984)*((log(3))*(sqrt(82)))+(-3373/492)*((atan(9))*(sqrt(82)))+(-3/82)*((log(39))*(sqrt(82)))+(-2/27)*((polylog(2, -3/13))*(sqrt(82)))+(-2/27)*((re(polylog(2, 2/533 - 18*I/533)))*(sqrt(82)))+(-1/27)*((log(13)**2)*(sqrt(82)))+(-1/27)*((log(246)**2)*(sqrt(82)))+(2/27)*((polylog(2, -3/4))*(sqrt(82)))+(2/27)*((re(polylog(2, 1/82 - 9*I/82)))*(sqrt(82)))+(-1/9)*((log(2)**2)*(sqrt(82)))+(1/27)*((log(123)**2)*(sqrt(82)))+(3/82)*((log(12))*(sqrt(82)))+(487/2952)*((log(123))*(sqrt(82)))+(1056/6929)*((log(2720))*(sqrt(82)))+(3373/492)*((atan(1/13))*(sqrt(82)))+(3395/13284)*((log(6))*(sqrt(82)))+(5245/166296)*((log(765))*(sqrt(82)))+(30426859/8979984)*((log(2))*(sqrt(82)))+(-4/27)*((log(12))*(log(3))*(sqrt(82)))+(-2/27)*((log(123))*(log(2))*(sqrt(82)))+(-2/27)*((log(39))*(log(41))*(sqrt(82)))+(-1/27)*((log(12))*(log(72))*(sqrt(82)))+(-1/27)*((log(106272))*(log(39))*(sqrt(82)))+(2/27)*((log(12))*(log(41))*(sqrt(82)))+(2/27)*((log(13))*(log(246))*(sqrt(82)))+(1/27)*((log(106272))*(log(12))*(sqrt(82)))+(1/27)*((log(39))*(log(72))*(sqrt(82)))+(4/27)*((log(3))*(log(39))*(sqrt(82)))+(180/41)*((atan(3/7))*(sqrt(82)))+(-209/164)*((log(29))*(sqrt(82)))+(519/82)*((atan(30/17))*(sqrt(82)))+(-519/82)*((atan(71/17))*(sqrt(82)))+(207/164)*((log(65))*(sqrt(82)))+(583/82)*((atan(1/8))*(sqrt(82)))+(-9/5)*((sqrt(34)))+(-22011/6800)*((log(2))*(sqrt(34)))+(-1641/680)*((log(3))*(sqrt(34)))+(3393/3400)*((log(5))*(sqrt(34)))+(-4389/3400)*((log(7))*(sqrt(34)))+(-1919/170)*((atan(1/3))*(sqrt(34)))+(-39/170)*((log(34))*(sqrt(34)))+(-18/25)*((log(5)**2)*(sqrt(34)))+(-18/25)*((polylog(2, -3/4))*(sqrt(34)))+(-18/25)*((re(polylog(2, 9/34 + 15*I/34)))*(sqrt(34)))+(81/25)*((log(2)**2)*(sqrt(34)))+(-9/25)*((log(153)**2)*(sqrt(34)))+(18/25)*((polylog(2, -1/3))*(sqrt(34)))+(18/25)*((re(polylog(2, 2/17 + 10*I/51)))*(sqrt(34)))+(9/25)*((log(34)**2)*(sqrt(34)))+(72/25)*((log(3)**2)*(sqrt(34)))+(-152/85)*((atan(9/2))*(sqrt(34)))+(63/680)*((log(153))*(sqrt(34)))+(243/272)*((log(17))*(sqrt(34)))+(93/1360)*((log(13600))*(sqrt(34)))+(747/3400)*((log(20))*(sqrt(34)))+(2961/3400)*((log(21))*(sqrt(34)))+(-54/25)*((log(3))*(log(5))*(sqrt(34)))+(-18/25)*((log(20))*(log(3))*(sqrt(34)))+(-18/25)*((log(200))*(log(3))*(sqrt(34)))+(-9/25)*((log(200))*(log(5))*(sqrt(34)))+(-9/25)*((log(17))*(log(20))*(sqrt(34)))+(-9/25)*((log(153))*(log(20))*(sqrt(34)))+(-9/25)*((log(13600))*(log(20))*(sqrt(34)))+(18/25)*((log(153))*(log(2))*(sqrt(34)))+(18/25)*((log(17))*(log(3))*(sqrt(34)))+(18/25)*((log(153))*(log(3))*(sqrt(34)))+(18/25)*((log(13600))*(log(3))*(sqrt(34)))+(18/25)*((log(20))*(log(5))*(sqrt(34)))+(9/25)*((log(17))*(log(5))*(sqrt(34)))+(9/25)*((log(153))*(log(5))*(sqrt(34)))+(9/25)*((log(13600))*(log(5))*(sqrt(34)))+(9/25)*((log(20))*(log(200))*(sqrt(34)))+(-6/17)*((log(10))*(sqrt(34)))+(-99/68)*((atan(3/7))*(sqrt(34)))+(-45/68)*((log(29))*(sqrt(34)))+(-227/68)*((atan(22/3))*(sqrt(34)))+(227/68)*((atan(13))*(sqrt(34)))+(549/680)*((log(45))*(sqrt(34)))+(745/68)*((atan(1/2))*(sqrt(34)))+(-27/2)*((sqrt(13)))+(-3963/208)*((log(11))*(sqrt(13)))+(-333/52)*((atan(1/3))*(sqrt(13)))+(-134343/2600)*((log(2))*(sqrt(13)))+(-99/8)*((polylog(2, -1/3))*(sqrt(13)))+(-99/8)*((re(polylog(2, 11/13 - 22*I/39)))*(sqrt(13)))+(-99/16)*((log(143)**2)*(sqrt(13)))+(-93/13)*((log(195))*(sqrt(13)))+(-72/13)*((log(10))*(sqrt(13)))+(-2529/650)*((log(13))*(sqrt(13)))+(675/104)*((log(26))*(sqrt(13)))+(34/13)*((atan(1/2))*(sqrt(13)))+(901/52)*((atan(1/5))*(sqrt(13)))+(142/13)*((atan(1/8))*(sqrt(13)))+(2817/104)*((log(3))*(sqrt(13)))+(87/26)*((log(143))*(sqrt(13)))+(198/13)*((log(6))*(sqrt(13)))+(99/8)*((polylog(2, -5/11))*(sqrt(13)))+(99/8)*((re(polylog(2, 15/13 - 10*I/13)))*(sqrt(13)))+(99/16)*((log(195)**2)*(sqrt(13)))+(99/52)*((log(3328))*(sqrt(13)))+(-2205/104)*((log(5))*(sqrt(13)))+(783/104)*((log(45))*(sqrt(13)))+(197/208)*((pi)*(sqrt(13)))+(1587/208)*((log(15))*(sqrt(13)))+(-297/4)*((log(11))*(log(2))*(sqrt(13)))+(-99/8)*((log(15))*(log(33))*(sqrt(13)))+(-99/16)*((log(15))*(log(26))*(sqrt(13)))+(-99/16)*((log(117))*(log(15))*(sqrt(13)))+(-99/16)*((log(15))*(log(3328))*(sqrt(13)))+(99/8)*((log(11))*(log(33))*(sqrt(13)))+(99/16)*((log(11))*(log(26))*(sqrt(13)))+(99/16)*((log(11))*(log(117))*(sqrt(13)))+(99/16)*((log(11))*(log(3328))*(sqrt(13)))+(297/4)*((log(15))*(log(2))*(sqrt(13)))+(-6)*((sqrt(10)))+(27/10)*((log(3))*(sqrt(10)))+(1/20)*((log(5))*(sqrt(10)))+(63/20)*((atan(1/3))*(sqrt(10)))+(3/5)*((log(2))*(sqrt(10)))+(9/16)*((pi)*(sqrt(10)))+(1/5)*((log(40))*(sqrt(10)))+(33/20)*((atan(1/2))*(sqrt(10)))+(8/5)*((atan(7/4))*(sqrt(5)))+(5)*((log(10)))+(-3)*((sqrt(290)))+(99/1160)*((log(10))*(sqrt(290)))+(-221/145)*((atan(11/13))*(sqrt(290)))+(156/145)*((atan(21/13))*(sqrt(290)))+(1009/580)*((log(61))*(sqrt(290)))+(13/116)*((pi)*(sqrt(290)))+(-11/40)*((log(29))*(sqrt(290)))+(-9/7)*((sqrt(130)))+(-627/260)*((log(61))*(sqrt(130)))+(-301/260)*((atan(21/13))*(sqrt(130)))+(1159/260)*((atan(3/2))*(sqrt(130)))+(99129/12740)*((log(13))*(sqrt(130)))+(14199/3640)*((log(10))*(sqrt(130)))+(-1521/1960)*((log(490))*(sqrt(130)))+(-90/49)*((log(520))*(sqrt(130)))+(-33/10)*((atan(9/7))*(sqrt(130)))+(5679/980)*((log(7))*(sqrt(130)))+(-9/7)*((sqrt(410)))+(129/820)*((atan(11/13))*(sqrt(410)))+(273/1640)*((log(29))*(sqrt(410)))+(13702/10045)*((log(13))*(sqrt(410)))+(193/82)*((atan(3/2))*(sqrt(410)))+(-2063689/4644808)*((log(10))*(sqrt(410)))+(4220207/4644808)*((log(41))*(sqrt(410)))+(-1103798/2903005)*((log(20090))*(sqrt(410)))+(-16700/2009)*((log(20))*(sqrt(410)))+(-1490/2009)*((log(520))*(sqrt(410)))+(-1283/820)*((atan(9/7))*(sqrt(410)))+(-1283/820)*((atan(22/7))*(sqrt(410)))+(12360/2009)*((log(7))*(sqrt(410)))+(14859/80360)*((log(490))*(sqrt(410)))+(-1757/820)*((atan(30/17))*(sqrt(410)))+(-9029441/2903005)*((log(17))*(sqrt(410)))+(7320/2009)*((log(24))*(sqrt(410)))+(-13/7)*((polylog(2, -17/7))*(sqrt(410)))+(-13/7)*((re(polylog(2, 323/533 - 119*I/533)))*(sqrt(410)))+(-13/14)*((log(697)**2)*(sqrt(410)))+(-1/2)*((log(697))*(sqrt(410)))+(13/7)*((polylog(2, -13/7))*(sqrt(410)))+(13/7)*((re(polylog(2, 19/41 - 7*I/41)))*(sqrt(410)))+(13/14)*((log(533)**2)*(sqrt(410)))+(1089/4018)*((log(533))*(sqrt(410)))+(-13/14)*((log(13))*(log(6929))*(sqrt(410)))+(-13/7)*((log(13))*(log(20090))*(sqrt(410)))+(-13/14)*((log(17))*(log(490))*(sqrt(410)))+(13/14)*((log(13))*(log(490))*(sqrt(410)))+(13/14)*((log(17))*(log(6929))*(sqrt(410)))+(13/7)*((log(17))*(log(20090))*(sqrt(410)))+(111/82)*((atan(11/24))*(sqrt(410)))+(-194/205)*((atan(1/13))*(sqrt(410)))+(-9/11)*((sqrt(170)))+(-281/340)*((log(29))*(sqrt(170)))+(-253/340)*((atan(11/13))*(sqrt(170)))+(387/170)*((log(3))*(sqrt(170)))+(1511/340)*((atan(3/4))*(sqrt(170)))+(4111/7480)*((log(10))*(sqrt(170)))+(-1183/4840)*((log(1210))*(sqrt(170)))+(-504/605)*((log(4896))*(sqrt(170)))+(-37/10)*((atan(7/11))*(sqrt(170)))+(504/605)*((log(605))*(sqrt(170)))+(1183/4840)*((log(2873))*(sqrt(170)))+(-15/2)*((sqrt(65)))+(-706347/550160)*((log(4293))*(sqrt(65)))+(-99328/34385)*((log(2645))*(sqrt(65)))+(52334329841/75098559250)*((log(4160))*(sqrt(65)))+(-2727/832)*((log(15))*(sqrt(65)))+(-2727/832)*((log(184))*(sqrt(65)))+(-2511/520)*((atan(1/3))*(sqrt(65)))+(-47/52)*((log(10))*(sqrt(65)))+(-297/32)*((polylog(2, -5/11))*(sqrt(65)))+(-297/32)*((re(polylog(2, 35/39 + 20*I/39)))*(sqrt(65)))+(-297/64)*((log(195)**2)*(sqrt(65)))+(333/520)*((log(3))*(sqrt(65)))+(-153/26)*((log(6))*(sqrt(65)))+(-16479/832)*((log(23))*(sqrt(65)))+(156027888017/37549279625)*((log(13))*(sqrt(65)))+(-25/13)*((log(26))*(sqrt(65)))+(252/65)*((atan(3/4))*(sqrt(65)))+(2453519834993/150197118500)*((log(5))*(sqrt(65)))+(297/32)*((polylog(2, -9/23))*(sqrt(65)))+(297/32)*((re(polylog(2, 231/299 + 132*I/299)))*(sqrt(65)))+(297/64)*((log(23)**2)*(sqrt(65)))+(297/64)*((log(3861)**2)*(sqrt(65)))+(6319/520)*((atan(1/23))*(sqrt(65)))+(2565/8)*((log(2)**2)*(sqrt(65)))+(2727/832)*((log(297))*(sqrt(65)))+(-99/104)*((atan(17/33))*(sqrt(65)))+(109009/1040)*((log(2))*(sqrt(65)))+(14607/13754)*((log(3861))*(sqrt(65)))+(33165/6877)*((log(132))*(sqrt(65)))+(706347/550160)*((log(5290))*(sqrt(65)))+(-891/32)*((log(15))*(log(2))*(sqrt(65)))+(-891/32)*((log(2))*(log(33))*(sqrt(65)))+(-891/32)*((log(184))*(log(2))*(sqrt(65)))+(-855/32)*((log(2))*(log(26))*(sqrt(65)))+(-891/64)*((log(1053))*(log(2))*(sqrt(65)))+(-855/16)*((log(2))*(log(4160))*(sqrt(65)))+(-297/32)*((log(23))*(log(3861))*(sqrt(65)))+(-297/32)*((log(297))*(log(33))*(sqrt(65)))+(-297/64)*((log(15))*(log(320))*(sqrt(65)))+(-297/64)*((log(26))*(log(297))*(sqrt(65)))+(-297/64)*((log(184))*(log(320))*(sqrt(65)))+(-297/64)*((log(1053))*(log(297))*(sqrt(65)))+(-297/64)*((log(297))*(log(4160))*(sqrt(65)))+(297/32)*((log(15))*(log(33))*(sqrt(65)))+(297/32)*((log(184))*(log(33))*(sqrt(65)))+(297/64)*((log(15))*(log(26))*(sqrt(65)))+(297/64)*((log(1053))*(log(15))*(sqrt(65)))+(297/64)*((log(15))*(log(4160))*(sqrt(65)))+(297/64)*((log(184))*(log(26))*(sqrt(65)))+(297/64)*((log(1053))*(log(184))*(sqrt(65)))+(297/64)*((log(184))*(log(4160))*(sqrt(65)))+(297/64)*((log(297))*(log(320))*(sqrt(65)))+(891/32)*((log(2))*(log(297))*(sqrt(65)))+(855/32)*((log(2))*(log(320))*(sqrt(65)))+(-16128/7865)*((log(605))*(sqrt(65)))+(1543/520)*((atan(7/11))*(sqrt(65)))+(1543/520)*((atan(1/21))*(sqrt(65)))+(16128/7865)*((log(4896))*(sqrt(65)))+(-28003/4160)*((log(11))*(sqrt(65)))+(99328/34385)*((log(27136))*(sqrt(65)))+(-5985/6292)*((log(63))*(sqrt(65)))+(-4669/9680)*((log(2873))*(sqrt(65)))+(-3183/832)*((log(88))*(sqrt(65)))+(273/32)*((polylog(2, -13/11))*(sqrt(65)))+(273/32)*((re(polylog(2, 147/143 + 84*I/143)))*(sqrt(65)))+(273/64)*((log(11)**2)*(sqrt(65)))+(273/64)*((log(3549)**2)*(sqrt(65)))+(22199/2080)*((log(273))*(sqrt(65)))+(4669/9680)*((log(1210))*(sqrt(65)))+(5259/6292)*((log(3549))*(sqrt(65)))+(-819/32)*((log(2))*(log(88))*(sqrt(65)))+(-1365/64)*((log(13))*(log(273))*(sqrt(65)))+(-273/32)*((log(11))*(log(3549))*(sqrt(65)))+(-273/32)*((log(21))*(log(273))*(sqrt(65)))+(-273/64)*((log(26))*(log(273))*(sqrt(65)))+(-273/64)*((log(320))*(log(88))*(sqrt(65)))+(-273/32)*((log(273))*(log(4160))*(sqrt(65)))+(273/32)*((log(21))*(log(88))*(sqrt(65)))+(273/64)*((log(26))*(log(88))*(sqrt(65)))+(273/64)*((log(4160))*(log(88))*(sqrt(65)))+(273/64)*((log(273))*(log(320))*(sqrt(65)))+(819/16)*((log(2))*(log(273))*(sqrt(65)))+(819/64)*((log(13))*(log(88))*(sqrt(65)))+(-3559/520)*((atan(1/13))*(sqrt(65)))+(-2811/4160)*((log(19))*(sqrt(65)))+(-273/32)*((polylog(2, -19/21))*(sqrt(65)))+(-273/32)*((re(polylog(2, 133/169 + 76*I/169)))*(sqrt(65)))+(-273/64)*((log(247)**2)*(sqrt(65)))+(-527/208)*((log(53))*(sqrt(65)))+(-139/52)*((log(247))*(sqrt(65)))+(3/40)*((atan(9/19))*(sqrt(65)))+(188/65)*((atan(17/20))*(sqrt(65)))+(476/65)*((atan(3/16))*(sqrt(65)))+(193/65)*((log(17))*(sqrt(65)))+(-4095/64)*((log(13))*(log(2))*(sqrt(65)))+(-819/32)*((log(19))*(log(2))*(sqrt(65)))+(-819/32)*((log(2))*(log(21))*(sqrt(65)))+(-273/64)*((log(19))*(log(320))*(sqrt(65)))+(273/32)*((log(19))*(log(21))*(sqrt(65)))+(273/64)*((log(19))*(log(26))*(sqrt(65)))+(273/64)*((log(19))*(log(4160))*(sqrt(65)))+(819/64)*((log(13))*(log(19))*(sqrt(65)))+(-51/23)*((sqrt(530)))+(-128/2645)*((log(2645))*(sqrt(530)))+(-81/21160)*((log(4293))*(sqrt(530)))+(24759/48760)*((log(10))*(sqrt(530)))+(41/10)*((atan(1/23))*(sqrt(530)))+(81/21160)*((log(5290))*(sqrt(530)))+(128/2645)*((log(27136))*(sqrt(530)))+(-81/5290)*((log(3))*(sqrt(530)))+(-491/1060)*((log(5))*(sqrt(530)))+(-293/1060)*((log(13))*(sqrt(530)))+(1001/530)*((atan(7/9))*(sqrt(530)))+(531/265)*((atan(20/17))*(sqrt(530)))+(-531/265)*((atan(73/17))*(sqrt(530)))+(9469/9752)*((log(53))*(sqrt(530)))+(586/265)*((atan(3/16))*(sqrt(530)))+(-15)*((sqrt(2)))+(-9/2)*((log(3))*(sqrt(2)))+(9/2)*((atan(1/3))*(sqrt(2)))+(11/4)*((log(10))*(sqrt(2)))+(-11/4)*((log(5))*(sqrt(2)))+(5)*((log(2))*(sqrt(2)))+(-4)*((atan(1/2))*(sqrt(2)))+(9/4)*((atan(7/9))*(sqrt(2)))+(-43/4)*((atan(4/7))*(sqrt(2)))+(25/4)*((atan(7/4))*(sqrt(2)))+(43/4)*((atan(9/7))*(sqrt(2)))+(7/2)*((log(13))*(sqrt(2)))+(-71/58)*((atan(5/27))*(sqrt(58)))+(-69/116)*((log(26))*(sqrt(58)))+(37/116)*((log(10))*(sqrt(58)))+(-915/1624)*((log(1856))*(sqrt(58)))+(475/812)*((atan(9/8))*(sqrt(58)))+(24057/14848)*((log(3645))*(sqrt(58)))+(-109839/103936)*((log(1805))*(sqrt(58)))+(-57/49)*((polylog(2, -8/3))*(sqrt(58)))+(-57/49)*((re(polylog(2, 12/19 - 28*I/19)))*(sqrt(58)))+(57/49)*((log(7)**2)*(sqrt(58)))+(57/49)*((polylog(2, -19/8))*(sqrt(58)))+(57/49)*((re(polylog(2, 9/16 - 21*I/16)))*(sqrt(58)))+(57/98)*((log(57)**2)*(sqrt(58)))+(101/3584)*((log(2842))*(sqrt(58)))+(473/196)*((log(11))*(sqrt(58)))+(881/812)*((log(34))*(sqrt(58)))+(11453/12544)*((log(56))*(sqrt(58)))+(-513/98)*((log(2))*(log(7))*(sqrt(58)))+(-285/98)*((log(2))*(log(57))*(sqrt(58)))+(-171/98)*((log(1421))*(log(2))*(sqrt(58)))+(-57/49)*((log(3))*(log(7))*(sqrt(58)))+(-57/49)*((log(3))*(log(57))*(sqrt(58)))+(-57/49)*((log(56))*(log(7))*(sqrt(58)))+(-57/98)*((log(7))*(log(722))*(sqrt(58)))+(-57/98)*((log(2842))*(log(7))*(sqrt(58)))+(-57/98)*((log(1421))*(log(56))*(sqrt(58)))+(-57/98)*((log(57))*(log(722))*(sqrt(58)))+(-57/98)*((log(2842))*(log(57))*(sqrt(58)))+(57/49)*((log(3))*(log(56))*(sqrt(58)))+(57/49)*((log(57))*(log(7))*(sqrt(58)))+(57/98)*((log(1421))*(log(7))*(sqrt(58)))+(57/98)*((log(56))*(log(722))*(sqrt(58)))+(57/98)*((log(2842))*(log(56))*(sqrt(58)))+(57/98)*((log(1421))*(log(57))*(sqrt(58)))+(171/49)*((log(2))*(log(3))*(sqrt(58)))+(171/98)*((log(2))*(log(56))*(sqrt(58)))+(171/98)*((log(2))*(log(722))*(sqrt(58)))+(171/98)*((log(2))*(log(2842))*(sqrt(58)))+(-11/40)*((log(290))*(sqrt(290)))+(13/58)*((atan(40/13))*(sqrt(290)))+(29/2)*((log(29)))+(-39/17)*((sqrt(1189)))+(465/1394)*((log(29))*(sqrt(1189)))+(-12516/20213)*((log(17))*(sqrt(1189)))+(8640/11849)*((log(24))*(sqrt(1189)))+(465/1394)*((log(41))*(sqrt(1189)))+(31/41)*((atan(30/17))*(sqrt(1189)))+(-103/1189)*((atan(18/13))*(sqrt(1189)))+(-735/11849)*((log(7))*(sqrt(1189)))+(-103/1189)*((atan(11/13))*(sqrt(1189)))+(427/1189)*((atan(19/7))*(sqrt(1189)))+(59/1189)*((log(10))*(sqrt(1189)))+(-11/9)*((sqrt(754)))+(-357778477/587939040)*((log(29))*(sqrt(754)))+(-4760/9477)*((log(40))*(sqrt(754)))+(159181279/195979680)*((log(26))*(sqrt(754)))+(-119123543/587939040)*((log(549666))*(sqrt(754)))+(-815/3016)*((log(17))*(sqrt(754)))+(-364/81)*((log(3)**2)*(sqrt(754)))+(399/377)*((atan(35/43))*(sqrt(754)))+(91/243)*((polylog(2, -19/21))*(sqrt(754)))+(91/243)*((re(polylog(2, 95/338 + 513*I/338)))*(sqrt(754)))+(91/486)*((log(494)**2)*(sqrt(754)))+(1455/1508)*((log(106))*(sqrt(754)))+(727157/366444)*((log(3))*(sqrt(754)))+(9739/13572)*((atan(18/13))*(sqrt(754)))+(329241457/396858852)*((log(19))*(sqrt(754)))+(-91/243)*((log(19))*(log(7))*(sqrt(754)))+(-91/162)*((log(21141))*(log(3))*(sqrt(754)))+(-91/486)*((log(19))*(log(26))*(sqrt(754)))+(-91/486)*((log(19))*(log(4394))*(sqrt(754)))+(-91/486)*((log(19))*(log(549666))*(sqrt(754)))+(91/81)*((log(3))*(log(7))*(sqrt(754)))+(91/162)*((log(26))*(log(3))*(sqrt(754)))+(91/162)*((log(3))*(log(4394))*(sqrt(754)))+(455/486)*((log(3))*(log(549666))*(sqrt(754)))+(91/486)*((log(19))*(log(21141))*(sqrt(754)))+(182/243)*((log(19))*(log(3))*(sqrt(754)))+(-390139/542880)*((log(75809))*(sqrt(754)))+(-38327/37908)*((log(91))*(sqrt(754)))+(-24103/13572)*((atan(17/30))*(sqrt(754)))+(-2387/28080)*((log(5))*(sqrt(754)))+(-91/243)*((polylog(2, -13/30))*(sqrt(754)))+(-91/243)*((re(polylog(2, 7/52 + 189*I/260)))*(sqrt(754)))+(-91/486)*((log(5)**2)*(sqrt(754)))+(-91/486)*((log(1183)**2)*(sqrt(754)))+(2387/28080)*((log(1183))*(sqrt(754)))+(12061/84240)*((log(270))*(sqrt(754)))+(28529/125280)*((log(6929))*(sqrt(754)))+(39977/81432)*((log(26100))*(sqrt(754)))+(316351/758160)*((log(301))*(sqrt(754)))+(-455/243)*((log(3))*(log(91))*(sqrt(754)))+(-91/243)*((log(270))*(log(7))*(sqrt(754)))+(-91/486)*((log(26))*(log(270))*(sqrt(754)))+(-91/486)*((log(21141))*(log(91))*(sqrt(754)))+(-91/486)*((log(270))*(log(4394))*(sqrt(754)))+(-91/486)*((log(270))*(log(549666))*(sqrt(754)))+(91/243)*((log(1183))*(log(5))*(sqrt(754)))+(91/243)*((log(7))*(log(91))*(sqrt(754)))+(91/486)*((log(26))*(log(91))*(sqrt(754)))+(91/486)*((log(4394))*(log(91))*(sqrt(754)))+(91/243)*((log(549666))*(log(91))*(sqrt(754)))+(91/486)*((log(21141))*(log(270))*(sqrt(754)))+(182/243)*((log(270))*(log(3))*(sqrt(754)))+(-5/8)*((sqrt(1537)))+(-589092343/1463531400)*((log(29))*(sqrt(1537)))+(1419/1537)*((atan(4/19))*(sqrt(1537)))+(850787/1770624)*((log(13))*(sqrt(1537)))+(456/1537)*((log(106))*(sqrt(1537)))+(1867/1537)*((atan(35/43))*(sqrt(1537)))+(-353159/5533200)*((log(75809))*(sqrt(1537)))+(-6637/6148)*((atan(17/30))*(sqrt(1537)))+(14005/73776)*((log(26100))*(sqrt(1537)))+(-6637/6148)*((atan(43/18))*(sqrt(1537)))+(2299361/11066400)*((log(5))*(sqrt(1537)))+(-13640503/22132800)*((log(43))*(sqrt(1537)))+(-59959/381600)*((log(40))*(sqrt(1537)))+(-43576/345825)*((log(6929))*(sqrt(1537)))+(-1127377939/2927062800)*((log(885312))*(sqrt(1537)))+(13/32)*((polylog(2, -13/30))*(sqrt(1537)))+(13/32)*((re(polylog(2, 93/265 - 72*I/265)))*(sqrt(1537)))+(13/64)*((log(5)**2)*(sqrt(1537)))+(13/64)*((log(2067)**2)*(sqrt(1537)))+(88/11925)*((log(2067))*(sqrt(1537)))+(-9859/73776)*((log(2))*(sqrt(1537)))+(1607349161/2927062800)*((log(53))*(sqrt(1537)))+(-13/32)*((log(2))*(log(885312))*(sqrt(1537)))+(-13/16)*((log(2))*(log(40))*(sqrt(1537)))+(-13/32)*((log(13))*(log(3))*(sqrt(1537)))+(-13/32)*((log(2067))*(log(5))*(sqrt(1537)))+(-13/64)*((log(13))*(log(53))*(sqrt(1537)))+(-13/64)*((log(13))*(log(8957))*(sqrt(1537)))+(-13/64)*((log(13))*(log(885312))*(sqrt(1537)))+(-13/64)*((log(16704))*(log(40))*(sqrt(1537)))+(13/32)*((log(3))*(log(40))*(sqrt(1537)))+(13/64)*((log(5))*(log(885312))*(sqrt(1537)))+(13/64)*((log(13))*(log(16704))*(sqrt(1537)))+(13/64)*((log(40))*(log(53))*(sqrt(1537)))+(13/64)*((log(40))*(log(8957))*(sqrt(1537)))+(13/64)*((log(40))*(log(885312))*(sqrt(1537)))+(-935995811/936660096)*((log(23))*(sqrt(1537)))+(-208897/1770624)*((log(41))*(sqrt(1537)))+(-5897/6148)*((atan(1/23))*(sqrt(1537)))+(-13/32)*((polylog(2, -23/18))*(sqrt(1537)))+(-13/32)*((re(polylog(2, 713/689 - 552*I/689)))*(sqrt(1537)))+(-13/64)*((log(1219)**2)*(sqrt(1537)))+(35/212)*((log(1219))*(sqrt(1537)))+(489/12296)*((log(10))*(sqrt(1537)))+(831/6148)*((atan(11/13))*(sqrt(1537)))+(1242227/1770624)*((log(24))*(sqrt(1537)))+(-13/16)*((log(2))*(log(23))*(sqrt(1537)))+(-13/32)*((log(24))*(log(3))*(sqrt(1537)))+(-13/64)*((log(16704))*(log(23))*(sqrt(1537)))+(-13/64)*((log(24))*(log(53))*(sqrt(1537)))+(-13/64)*((log(24))*(log(8957))*(sqrt(1537)))+(-13/64)*((log(24))*(log(885312))*(sqrt(1537)))+(13/8)*((log(2))*(log(24))*(sqrt(1537)))+(13/32)*((log(23))*(log(3))*(sqrt(1537)))+(13/64)*((log(23))*(log(53))*(sqrt(1537)))+(13/64)*((log(23))*(log(8957))*(sqrt(1537)))+(13/64)*((log(23))*(log(885312))*(sqrt(1537)))+(13/64)*((log(16704))*(log(24))*(sqrt(1537)))+(1419/1537)*((atan(25/19))*(sqrt(1537)))+(-252/1537)*((log(34))*(sqrt(1537)))+(-185/1537)*((atan(11/41))*(sqrt(1537)))+(-21/8)*((sqrt(145)))+(-149/290)*((log(13))*(sqrt(145)))+(-254/145)*((atan(5/27))*(sqrt(145)))+(-207/464)*((log(1856))*(sqrt(145)))+(-24/145)*((atan(4/19))*(sqrt(145)))+(207/464)*((log(29))*(sqrt(145)))+(72/145)*((log(26))*(sqrt(145)))+(-3249/7424)*((log(1805))*(sqrt(145)))+(46/29)*((atan(9/8))*(sqrt(145)))+(6561/7424)*((log(3645))*(sqrt(145)))+(-353/260)*((log(34))*(sqrt(26)))+(-11/4)*((log(11))*(sqrt(26)))+(9/40)*((log(650))*(sqrt(26)))+(27/25)*((polylog(2, -8/3))*(sqrt(26)))+(27/25)*((re(polylog(2, 4/9 - 20*I/9)))*(sqrt(26)))+(647/130)*((atan(19/9))*(sqrt(26)))+(-81/50)*((log(162))*(log(2))*(sqrt(26)))+(-81/50)*((log(2))*(log(650))*(sqrt(26)))+(81/25)*((log(2))*(log(5))*(sqrt(26)))+(81/50)*((log(2))*(log(325))*(sqrt(26)))+(823/520)*((log(85))*(sqrt(26)))+(-81/25)*((log(2))*(log(3))*(sqrt(26)))+(-27/25)*((polylog(2, -13/3))*(sqrt(26)))+(-27/25)*((re(polylog(2, 13/18 - 65*I/18)))*(sqrt(26)))+(-27/50)*((log(52)**2)*(sqrt(26)))+(-9/20)*((log(52))*(sqrt(26)))+(-27/25)*((log(13))*(log(5))*(sqrt(26)))+(-27/50)*((log(13))*(log(325))*(sqrt(26)))+(27/50)*((log(13))*(log(162))*(sqrt(26)))+(27/50)*((log(13))*(log(650))*(sqrt(26)))+(81/50)*((log(13))*(log(2))*(sqrt(26)))+(301/260)*((atan(28/3))*(sqrt(130)))+(-301/260)*((atan(41/3))*(sqrt(130)))+(-180/49)*((log(20))*(sqrt(130)))+(13/2)*((log(13)))+(-3)*((sqrt(533)))+(-165/1066)*((log(13))*(sqrt(533)))+(11/26)*((log(41))*(sqrt(533)))+(665/1066)*((atan(22/7))*(sqrt(533)))+(-483/1066)*((atan(9/7))*(sqrt(533)))+(-61/533)*((log(10))*(sqrt(533)))+(7/164)*((pi)*(sqrt(533)))+(11/26)*((log(533))*(sqrt(533)))+(3/10)*((sqrt(689)))+(-643/13780)*((log(10))*(sqrt(689)))+(124/265)*((log(20))*(sqrt(689)))+(-6450664819/13478507380)*((log(53))*(sqrt(689)))+(-3009721493/13478507380)*((log(275600))*(sqrt(689)))+(63/200)*((polylog(2, -23/18))*(sqrt(689)))+(63/200)*((re(polylog(2, 391/371 - 460*I/371)))*(sqrt(689)))+(63/400)*((log(1219)**2)*(sqrt(689)))+(-5089/22048)*((log(41))*(sqrt(689)))+(659440543/2695701476)*((log(13))*(sqrt(689)))+(3761/6890)*((atan(9/7))*(sqrt(689)))+(160410141/291584800)*((log(23))*(sqrt(689)))+(-63/100)*((log(23))*(log(3))*(sqrt(689)))+(-63/400)*((log(23))*(log(53))*(sqrt(689)))+(-63/400)*((log(23))*(log(2597))*(sqrt(689)))+(-63/400)*((log(23))*(log(275600))*(sqrt(689)))+(63/200)*((log(10))*(log(23))*(sqrt(689)))+(63/400)*((log(23))*(log(5200))*(sqrt(689)))+(-1446/689)*((atan(19/9))*(sqrt(689)))+(80/689)*((log(34))*(sqrt(689)))+(-538939701/1019168800)*((log(43))*(sqrt(689)))+(-3761/6890)*((atan(22/7))*(sqrt(689)))+(-3599/8480)*((log(61))*(sqrt(689)))+(-63/200)*((polylog(2, -43/18))*(sqrt(689)))+(-63/200)*((re(polylog(2, 731/371 - 860*I/371)))*(sqrt(689)))+(-63/400)*((log(2279)**2)*(sqrt(689)))+(-17021/6890)*((atan(18/43))*(sqrt(689)))+(758/689)*((atan(28/61))*(sqrt(689)))+(124/265)*((log(2279))*(sqrt(689)))+(347/1378)*((log(85))*(sqrt(689)))+(1446/689)*((atan(32/9))*(sqrt(689)))+(-63/200)*((log(10))*(log(43))*(sqrt(689)))+(-63/400)*((log(43))*(log(5200))*(sqrt(689)))+(63/100)*((log(3))*(log(43))*(sqrt(689)))+(63/400)*((log(43))*(log(53))*(sqrt(689)))+(63/400)*((log(2597))*(log(43))*(sqrt(689)))+(63/400)*((log(275600))*(log(43))*(sqrt(689)))+(2/27)*((polylog(2, -13/3))*(sqrt(82)))+(2/27)*((re(polylog(2, 13/4 + 117*I/4)))*(sqrt(82)))+(1/27)*((log(52)**2)*(sqrt(82)))+(5/24)*((log(6642))*(sqrt(82)))+(181/984)*((log(85))*(sqrt(82)))+(207/164)*((log(130))*(sqrt(82)))+(3373/492)*((atan(59/2))*(sqrt(82)))+(-2/9)*((log(13))*(log(2))*(sqrt(82)))+(-1/27)*((log(13))*(log(6642))*(sqrt(82)))+(2/27)*((log(13))*(log(3))*(sqrt(82)))+(1/27)*((log(13))*(log(3321))*(sqrt(82)))+(-4/27)*((log(2))*(log(3))*(sqrt(82)))+(-2/27)*((log(2))*(log(3321))*(sqrt(82)))+(2/27)*((log(2))*(log(6642))*(sqrt(82)))+(-2/27)*((polylog(2, -4/3))*(sqrt(82)))+(-2/27)*((re(polylog(2, 1 + 9*I)))*(sqrt(82)))+(-13/7)*((polylog(2, -7/13))*(sqrt(410)))+(-13/7)*((re(polylog(2, 19/10 + 7*I/10)))*(sqrt(410)))+(-13/14)*((log(70)**2)*(sqrt(410)))+(179/164)*((log(130))*(sqrt(410)))+(193/82)*((atan(71/17))*(sqrt(410)))+(-276744/70805)*((log(119))*(sqrt(410)))+(-13/7)*((log(13)**2)*(sqrt(410)))+(13/7)*((polylog(2, -7/17))*(sqrt(410)))+(13/7)*((re(polylog(2, 247/170 + 91*I/170)))*(sqrt(410)))+(13/14)*((log(17)**2)*(sqrt(410)))+(13/14)*((log(910)**2)*(sqrt(410)))+(-491/1640)*((log(11849))*(sqrt(410)))+(10008/10115)*((log(910))*(sqrt(410)))+(204683/473960)*((log(1421))*(sqrt(410)))+(276744/70805)*((log(312))*(sqrt(410)))+(-13/7)*((log(17))*(log(7))*(sqrt(410)))+(-13/7)*((log(10))*(log(13))*(sqrt(410)))+(-13/7)*((log(17))*(log(910))*(sqrt(410)))+(13/7)*((log(13))*(log(7))*(sqrt(410)))+(13/7)*((log(10))*(log(17))*(sqrt(410)))+(13/7)*((log(13))*(log(17))*(sqrt(410)))+(-7848/59245)*((log(16704))*(sqrt(410)))+(-735/23698)*((log(1421))*(sqrt(1189)))+(-465/1394)*((log(11849))*(sqrt(1189)))+(4320/11849)*((log(16704))*(sqrt(1189)))+(-472/1189)*((atan(11/24))*(sqrt(1189)))+(7/82)*((atan(19/7))*(sqrt(533)))+(41/2)*((log(41)))+(-6/43)*((sqrt(2173)))+(-1173357/8035754)*((log(41))*(sqrt(2173)))+(-33489/97997)*((log(61))*(sqrt(2173)))+(-79/53)*((atan(18/43))*(sqrt(2173)))+(-2805/2173)*((atan(59/2))*(sqrt(2173)))+(887/2173)*((log(85))*(sqrt(2173)))+(711/2279)*((log(43))*(sqrt(2173)))+(-324/2173)*((log(2))*(sqrt(2173)))+(61/53)*((atan(5/9))*(sqrt(2173)))+(2916/97997)*((log(18))*(sqrt(2173)))+(2805/2173)*((atan(9))*(sqrt(2173)))+(-33/40)*((log(850))*(sqrt(34)))+(18/25)*((polylog(2, -4/3))*(sqrt(34)))+(18/25)*((re(polylog(2, 1 - 5*I/3)))*(sqrt(34)))+(152/85)*((atan(5/3))*(sqrt(34)))+(18/25)*((log(2))*(log(3))*(sqrt(34)))+(-18/25)*((log(2))*(log(72))*(sqrt(34)))+(-18/25)*((log(2))*(log(850))*(sqrt(34)))+(18/25)*((log(2))*(log(425))*(sqrt(34)))+(36/25)*((log(2))*(log(5))*(sqrt(34)))+(-36/25)*((log(6)**2)*(sqrt(34)))+(-36/25)*((log(12))*(sqrt(34)))+(-18/25)*((polylog(2, -3))*(sqrt(34)))+(-18/25)*((re(polylog(2, 9/4 - 15*I/4)))*(sqrt(34)))+(33/10)*((log(6))*(sqrt(34)))+(99/68)*((log(90))*(sqrt(34)))+(-18/25)*((log(3))*(log(425))*(sqrt(34)))+(18/25)*((log(3))*(log(72))*(sqrt(34)))+(18/25)*((log(3))*(log(850))*(sqrt(34)))+(259/220)*((log(11))*(sqrt(170)))+(253/340)*((atan(22/3))*(sqrt(170)))+(1183/2420)*((log(13))*(sqrt(170)))+(-259/440)*((log(17))*(sqrt(170)))+(-1008/605)*((log(24))*(sqrt(170)))+(-253/340)*((atan(13))*(sqrt(170)))+(387/340)*((log(90))*(sqrt(170)))+(17/2)*((log(17)))+(-3)*((sqrt(442)))+(1/68)*((log(26))*(sqrt(442)))+(1/221)*((log(17))*(sqrt(442)))+(1449/884)*((atan(1/21))*(sqrt(442)))+(735/884)*((atan(16/21))*(sqrt(442)))+(841/884)*((log(41))*(sqrt(442)))+(21/104)*((pi)*(sqrt(442)))+(-3)*((sqrt(901)))+(155/901)*((log(41))*(sqrt(901)))+(1191/1802)*((atan(16/21))*(sqrt(901)))+(-1671/1802)*((atan(5/3))*(sqrt(901)))+(12/901)*((log(2))*(sqrt(901)))+(543/1802)*((atan(17/33))*(sqrt(901)))+(355/901)*((log(26))*(sqrt(901)))+(1191/1802)*((atan(1/21))*(sqrt(901)))+(543/1802)*((atan(12/11))*(sqrt(901)))+(1671/1802)*((atan(9/2))*(sqrt(901)))+(387/901)*((log(45))*(sqrt(901)))+(-99/8)*((log(2)**2)*(sqrt(13)))+(-9/100)*((log(52))*(sqrt(13)))+(99/8)*((polylog(2, -3))*(sqrt(13)))+(99/8)*((re(polylog(2, 9/11 + 6*I/11)))*(sqrt(13)))+(333/52)*((atan(3/11))*(sqrt(13)))+(-99/8)*((log(2))*(log(208))*(sqrt(13)))+(-99/8)*((log(3))*(log(33))*(sqrt(13)))+(-99/8)*((log(3))*(log(52))*(sqrt(13)))+(297/8)*((log(2))*(log(3))*(sqrt(13)))+(99/8)*((log(208))*(log(3))*(sqrt(13)))+(297/16)*((log(2))*(log(33))*(sqrt(13)))+(99/8)*((log(2))*(log(52))*(sqrt(13)))+(-10791/2600)*((log(650))*(sqrt(13)))+(-3267/208)*((log(33))*(sqrt(13)))+(-1152/325)*((log(1152))*(sqrt(13)))+(-99/8)*((polylog(2, -11/5))*(sqrt(13)))+(-99/8)*((re(polylog(2, 3/5 + 2*I/5)))*(sqrt(13)))+(-99/16)*((log(5)**2)*(sqrt(13)))+(99/16)*((log(33)**2)*(sqrt(13)))+(558/25)*((log(12))*(sqrt(13)))+(1152/325)*((log(325))*(sqrt(13)))+(387/16)*((log(20))*(sqrt(13)))+(-99/8)*((log(20))*(log(3))*(sqrt(13)))+(-99/8)*((log(20))*(log(33))*(sqrt(13)))+(-99/16)*((log(20))*(log(52))*(sqrt(13)))+(-99/16)*((log(208))*(log(33))*(sqrt(13)))+(99/8)*((log(33))*(log(5))*(sqrt(13)))+(99/16)*((log(2))*(log(20))*(sqrt(13)))+(99/16)*((log(20))*(log(208))*(sqrt(13)))+(99/16)*((log(33))*(log(52))*(sqrt(13)))+(-293223/375440)*((log(7497))*(sqrt(65)))+(-10240/4693)*((log(4693))*(sqrt(65)))+(-2275/1444)*((log(65))*(sqrt(65)))+(-2191/320)*((log(152))*(sqrt(65)))+(-2842/1805)*((log(1365))*(sqrt(65)))+(-273/32)*((polylog(2, -11/13))*(sqrt(65)))+(-273/32)*((re(polylog(2, 11/15 - 44*I/105)))*(sqrt(65)))+(-273/64)*((log(55)**2)*(sqrt(65)))+(-261/130)*((log(45))*(sqrt(65)))+(252/65)*((atan(1/8))*(sqrt(65)))+(273/32)*((polylog(2, -21/19))*(sqrt(65)))+(273/32)*((re(polylog(2, 91/95 - 52*I/95)))*(sqrt(65)))+(273/64)*((log(19)**2)*(sqrt(65)))+(273/64)*((log(1365)**2)*(sqrt(65)))+(293223/375440)*((log(9386))*(sqrt(65)))+(-819/32)*((log(11))*(log(2))*(sqrt(65)))+(-819/32)*((log(152))*(log(2))*(sqrt(65)))+(-855/32)*((log(10))*(log(2))*(sqrt(65)))+(-819/64)*((log(2))*(log(2205))*(sqrt(65)))+(-273/32)*((log(1365))*(log(19))*(sqrt(65)))+(-273/64)*((log(10))*(log(273))*(sqrt(65)))+(-273/64)*((log(11))*(log(832))*(sqrt(65)))+(-273/64)*((log(152))*(log(832))*(sqrt(65)))+(-273/64)*((log(2205))*(log(273))*(sqrt(65)))+(273/32)*((log(11))*(log(13))*(sqrt(65)))+(273/32)*((log(13))*(log(152))*(sqrt(65)))+(273/64)*((log(10))*(log(11))*(sqrt(65)))+(273/64)*((log(10))*(log(152))*(sqrt(65)))+(273/64)*((log(11))*(log(2205))*(sqrt(65)))+(273/64)*((log(11))*(log(4160))*(sqrt(65)))+(273/64)*((log(152))*(log(2205))*(sqrt(65)))+(273/64)*((log(152))*(log(4160))*(sqrt(65)))+(273/64)*((log(273))*(log(832))*(sqrt(65)))+(855/32)*((log(2))*(log(832))*(sqrt(65)))+(-4608/1625)*((log(325))*(sqrt(65)))+(2511/520)*((atan(1/5))*(sqrt(65)))+(4608/1625)*((log(1152))*(sqrt(65)))+(10240/4693)*((log(13600))*(sqrt(65)))+(-54153/13000)*((log(33))*(sqrt(65)))+(-2889/250)*((log(18))*(sqrt(65)))+(-891/64)*((log(40))*(sqrt(65)))+(-297/32)*((polylog(2, -23/9))*(sqrt(65)))+(-297/32)*((re(polylog(2, 161/165 - 92*I/165)))*(sqrt(65)))+(-297/64)*((log(115)**2)*(sqrt(65)))+(31/20)*((log(115))*(sqrt(65)))+(297/32)*((polylog(2, -11/5))*(sqrt(65)))+(297/32)*((re(polylog(2, 21/25 - 12*I/25)))*(sqrt(65)))+(297/64)*((log(99)**2)*(sqrt(65)))+(54153/26000)*((log(650))*(sqrt(65)))+(106623/8000)*((log(99))*(sqrt(65)))+(-891/16)*((log(2))*(log(3))*(sqrt(65)))+(-891/32)*((log(2))*(log(23))*(sqrt(65)))+(-891/32)*((log(2))*(log(40))*(sqrt(65)))+(-891/64)*((log(2))*(log(5445))*(sqrt(65)))+(-297/16)*((log(3))*(log(99))*(sqrt(65)))+(-297/64)*((log(10))*(log(99))*(sqrt(65)))+(-297/64)*((log(23))*(log(832))*(sqrt(65)))+(-297/64)*((log(40))*(log(832))*(sqrt(65)))+(-297/64)*((log(4160))*(log(99))*(sqrt(65)))+(-297/64)*((log(5445))*(log(99))*(sqrt(65)))+(297/16)*((log(23))*(log(3))*(sqrt(65)))+(297/16)*((log(3))*(log(40))*(sqrt(65)))+(297/64)*((log(10))*(log(23))*(sqrt(65)))+(297/64)*((log(10))*(log(40))*(sqrt(65)))+(297/64)*((log(23))*(log(4160))*(sqrt(65)))+(297/64)*((log(23))*(log(5445))*(sqrt(65)))+(297/64)*((log(40))*(log(4160))*(sqrt(65)))+(297/64)*((log(40))*(log(5445))*(sqrt(65)))+(297/64)*((log(832))*(log(99))*(sqrt(65)))+(891/32)*((log(2))*(log(99))*(sqrt(65)))+(-5340920/7631901)*((log(513))*(sqrt(754)))+(-360185/1088776)*((log(9386))*(sqrt(754)))+(-81800/136097)*((log(13600))*(sqrt(754)))+(-76088/282663)*((log(7917))*(sqrt(754)))+(-9739/13572)*((atan(9/19))*(sqrt(754)))+(-91/243)*((polylog(2, -21/19))*(sqrt(754)))+(-91/243)*((re(polylog(2, 65/551 - 351*I/551)))*(sqrt(754)))+(-91/486)*((log(19)**2)*(sqrt(754)))+(-91/486)*((log(7917)**2)*(sqrt(754)))+(73/162)*((log(171))*(sqrt(754)))+(81800/136097)*((log(4693))*(sqrt(754)))+(360185/1088776)*((log(7497))*(sqrt(754)))+(5340920/7631901)*((log(520))*(sqrt(754)))+(-91/243)*((log(13))*(log(171))*(sqrt(754)))+(-91/486)*((log(171))*(log(29))*(sqrt(754)))+(-91/486)*((log(2106))*(log(91))*(sqrt(754)))+(-91/486)*((log(1421))*(log(171))*(sqrt(754)))+(-91/486)*((log(171))*(log(549666))*(sqrt(754)))+(91/81)*((log(171))*(log(3))*(sqrt(754)))+(91/243)*((log(13))*(log(91))*(sqrt(754)))+(91/243)*((log(19))*(log(7917))*(sqrt(754)))+(91/486)*((log(29))*(log(91))*(sqrt(754)))+(91/486)*((log(1421))*(log(91))*(sqrt(754)))+(91/486)*((log(171))*(log(2106))*(sqrt(754)))+(-43129/42282)*((log(43))*(sqrt(754)))+(-39977/81432)*((log(41))*(sqrt(754)))+(-1455/1508)*((log(13))*(sqrt(754)))+(-121/468)*((atan(25/21))*(sqrt(754)))+(73/162)*((log(10))*(sqrt(754)))+(91/243)*((polylog(2, -30/13))*(sqrt(754)))+(91/243)*((re(polylog(2, 50/203 - 270*I/203)))*(sqrt(754)))+(91/486)*((log(870)**2)*(sqrt(754)))+(368/377)*((atan(17/20))*(sqrt(754)))+(923/1566)*((log(870))*(sqrt(754)))+(1455/1508)*((log(53))*(sqrt(754)))+(-91/243)*((log(2106))*(log(3))*(sqrt(754)))+(-91/243)*((log(10))*(log(13))*(sqrt(754)))+(-91/486)*((log(10))*(log(29))*(sqrt(754)))+(-91/486)*((log(10))*(log(1421))*(sqrt(754)))+(-91/486)*((log(10))*(log(549666))*(sqrt(754)))+(91/81)*((log(10))*(log(3))*(sqrt(754)))+(91/243)*((log(29))*(log(3))*(sqrt(754)))+(91/243)*((log(1421))*(log(3))*(sqrt(754)))+(91/486)*((log(10))*(log(2106))*(sqrt(754)))+(182/243)*((log(13))*(log(3))*(sqrt(754)))+(1/68)*((log(442))*(sqrt(442)))+(21/52)*((atan(25/21))*(sqrt(442)))+(13)*((log(26)))+(-3)*((sqrt(1378)))+(17/104)*((log(53))*(sqrt(1378)))+(-17/5512)*((log(26))*(sqrt(1378)))+(1089/689)*((atan(17/33))*(sqrt(1378)))+(660/689)*((atan(3/11))*(sqrt(1378)))+(1413/2756)*((log(45))*(sqrt(1378)))+(33/212)*((pi)*(sqrt(1378)))+(-41/460)*((log(23))*(sqrt(530)))+(531099/560740)*((log(2))*(sqrt(530)))+(-13/32)*((polylog(2, -30/13))*(sqrt(1537)))+(-13/32)*((re(polylog(2, 155/87 + 40*I/29)))*(sqrt(1537)))+(-13/64)*((log(870)**2)*(sqrt(1537)))+(1867/1537)*((atan(73/17))*(sqrt(1537)))+(-13/32)*((log(2))*(log(29))*(sqrt(1537)))+(-13/32)*((log(2))*(log(261))*(sqrt(1537)))+(-13/32)*((log(24))*(log(5))*(sqrt(1537)))+(-13/64)*((log(5))*(log(848))*(sqrt(1537)))+(13/32)*((log(2))*(log(848))*(sqrt(1537)))+(13/32)*((log(13))*(log(5))*(sqrt(1537)))+(13/64)*((log(29))*(log(5))*(sqrt(1537)))+(13/64)*((log(261))*(log(5))*(sqrt(1537)))+(-3991637/17672832)*((log(533))*(sqrt(1537)))+(-709575/6504584)*((log(3240))*(sqrt(1537)))+(-599/2784)*((log(39))*(sqrt(1537)))+(13/32)*((polylog(2, -18/23))*(sqrt(1537)))+(13/32)*((re(polylog(2, 403/667 + 312*I/667)))*(sqrt(1537)))+(13/64)*((log(23)**2)*(sqrt(1537)))+(13/64)*((log(6786)**2)*(sqrt(1537)))+(599/2784)*((log(92))*(sqrt(1537)))+(-489/12296)*((log(28037))*(sqrt(1537)))+(220115/368184)*((log(6786))*(sqrt(1537)))+(3991637/17672832)*((log(552))*(sqrt(1537)))+(-13/32)*((log(13))*(log(39))*(sqrt(1537)))+(-13/32)*((log(23))*(log(6786))*(sqrt(1537)))+(-13/32)*((log(24))*(log(92))*(sqrt(1537)))+(-13/64)*((log(29))*(log(39))*(sqrt(1537)))+(-13/64)*((log(261))*(log(39))*(sqrt(1537)))+(-13/64)*((log(39))*(log(885312))*(sqrt(1537)))+(-13/64)*((log(848))*(log(92))*(sqrt(1537)))+(13/32)*((log(13))*(log(92))*(sqrt(1537)))+(13/32)*((log(24))*(log(39))*(sqrt(1537)))+(13/64)*((log(29))*(log(92))*(sqrt(1537)))+(13/64)*((log(39))*(log(848))*(sqrt(1537)))+(13/64)*((log(261))*(log(92))*(sqrt(1537)))+(13/64)*((log(885312))*(log(92))*(sqrt(1537)))+(121032/813073)*((log(16810))*(sqrt(1537)))+(-1867/1537)*((atan(20/17))*(sqrt(1537)))+(-337799/1100320)*((log(460))*(sqrt(689)))+(-63878/364481)*((log(16810))*(sqrt(689)))+(-2712087/127155730)*((log(1638))*(sqrt(689)))+(-63/200)*((polylog(2, -18/23))*(sqrt(689)))+(-63/200)*((re(polylog(2, 119/299 + 140*I/299)))*(sqrt(689)))+(-63/400)*((log(23)**2)*(sqrt(689)))+(27/2600)*((log(230))*(sqrt(689)))+(643/13780)*((log(28037))*(sqrt(689)))+(3761/6890)*((atan(1/23))*(sqrt(689)))+(337799/1100320)*((log(287))*(sqrt(689)))+(937413/7289620)*((log(3240))*(sqrt(689)))+(-63/200)*((log(230))*(log(7))*(sqrt(689)))+(-63/400)*((log(13))*(log(230))*(sqrt(689)))+(-63/400)*((log(1053))*(log(230))*(sqrt(689)))+(-63/400)*((log(230))*(log(275600))*(sqrt(689)))+(63/200)*((log(20))*(log(230))*(sqrt(689)))+(63/200)*((log(1638))*(log(23))*(sqrt(689)))+(63/400)*((log(230))*(log(5300))*(sqrt(689)))+(1098671/3845920)*((log(860))*(sqrt(689)))+(2581/13780)*((log(97997))*(sqrt(689)))+(63/400)*((log(43)**2)*(sqrt(689)))+(-1098671/3845920)*((log(427))*(sqrt(689)))+(-115569/979970)*((log(13284))*(sqrt(689)))+(-27/2600)*((log(430))*(sqrt(689)))+(63/200)*((polylog(2, -18/43))*(sqrt(689)))+(63/200)*((re(polylog(2, 119/559 + 140*I/559)))*(sqrt(689)))+(-63/200)*((log(20))*(log(430))*(sqrt(689)))+(-63/200)*((log(1638))*(log(43))*(sqrt(689)))+(-63/400)*((log(430))*(log(5300))*(sqrt(689)))+(63/200)*((log(430))*(log(7))*(sqrt(689)))+(63/400)*((log(13))*(log(430))*(sqrt(689)))+(63/400)*((log(1053))*(log(430))*(sqrt(689)))+(63/400)*((log(275600))*(log(430))*(sqrt(689)))+(-353495/5095844)*((log(152561))*(sqrt(689)))+(568/689)*((atan(11/41))*(sqrt(689)))+(-756/75809)*((log(2173))*(sqrt(2173)))+(-33489/195994)*((log(152561))*(sqrt(2173)))+(711/4558)*((log(97997))*(sqrt(2173)))+(1458/97997)*((log(13284))*(sqrt(2173)))+(-1173357/8035754)*((log(53))*(sqrt(2173)))+(18/53)*((atan(28/61))*(sqrt(2173)))+(1191/1802)*((atan(43/18))*(sqrt(901)))+(1191/1802)*((atan(5/9))*(sqrt(901)))+(17/104)*((log(1378))*(sqrt(1378)))+(33/106)*((atan(12/11))*(sqrt(1378)))+(53/2)*((log(53)))+(7/4)*((log(26))*(sqrt(2)))+(-3249/3712)*((log(19))*(sqrt(145)))+(24/145)*((atan(4/7))*(sqrt(145)))+(207/464)*((log(5))*(sqrt(145)))+(-621/232)*((log(2))*(sqrt(145)))+(19683/3712)*((log(3))*(sqrt(145)))+(-24/145)*((atan(9/7))*(sqrt(145)))+(5/2)*((log(5)))))/((202+(8)*((sqrt(5)))+(26/7)*((sqrt(58)))+(-114/49)*((log(7))*(sqrt(58)))+(285/49)*((log(2))*(sqrt(58)))+(-114/49)*((log(57))*(sqrt(58)))+(57/49)*((log(112))*(sqrt(58)))+(12/5)*((sqrt(26)))+(-27/25)*((log(80))*(sqrt(26)))+(27/25)*((log(130))*(sqrt(26)))+(10/3)*((sqrt(82)))+(-2/27)*((log(39))*(sqrt(82)))+(2/27)*((log(12))*(sqrt(82)))+(6/5)*((sqrt(34)))+(-18/25)*((log(20))*(sqrt(34)))+(18/25)*((log(5))*(sqrt(34)))+(72/25)*((log(3))*(sqrt(34)))+(9)*((sqrt(13)))+(-99/8)*((log(15))*(sqrt(13)))+(99/8)*((log(11))*(sqrt(13)))+(4)*((sqrt(10)))+(2)*((sqrt(290)))+(6/7)*((sqrt(130)))+(6/7)*((sqrt(410)))+(-26/7)*((log(13))*(sqrt(410)))+(26/7)*((log(17))*(sqrt(410)))+(6/11)*((sqrt(170)))+(5)*((sqrt(65)))+(-2)*((log(770301940419))*(sqrt(65)))+(-855/8)*((log(2))*(sqrt(65)))+(1/32)*((log(8496675908534638874036794517357174492352922843598079779607508638111389714087524275517125836975112192))*(sqrt(65)))+(297/32)*((log(15))*(sqrt(65)))+(2)*((log(2292457472))*(sqrt(65)))+(-273/16)*((log(273))*(sqrt(65)))+(273/32)*((log(88))*(sqrt(65)))+(273/32)*((log(19))*(sqrt(65)))+(34/23)*((sqrt(530)))+(10)*((sqrt(2)))+(57/49)*((log(56))*(sqrt(58)))+(26/17)*((sqrt(1189)))+(22/27)*((sqrt(754)))+(-91/243)*((log(19))*(sqrt(754)))+(455/243)*((log(3))*(sqrt(754)))+(-91/243)*((log(270))*(sqrt(754)))+(182/243)*((log(91))*(sqrt(754)))+(5/12)*((sqrt(1537)))+(-13/16)*((log(2))*(sqrt(1537)))+(-13/32)*((log(13))*(sqrt(1537)))+(13/32)*((log(5))*(sqrt(1537)))+(13/32)*((log(40))*(sqrt(1537)))+(-13/32)*((log(24))*(sqrt(1537)))+(13/32)*((log(23))*(sqrt(1537)))+(7/4)*((sqrt(145)))+(-81/25)*((log(2))*(sqrt(26)))+(27/25)*((log(13))*(sqrt(26)))+(2)*((sqrt(533)))+(-1/5)*((sqrt(689)))+(-63/200)*((log(23))*(sqrt(689)))+(63/200)*((log(43))*(sqrt(689)))+(-2/27)*((log(13))*(sqrt(82)))+(4/27)*((log(2))*(sqrt(82)))+(4/43)*((sqrt(2173)))+(-36/25)*((log(2))*(sqrt(34)))+(2)*((sqrt(442)))+(2)*((sqrt(901)))+(-99/4)*((log(3))*(sqrt(13)))+(24)*((log(2))*(sqrt(13)))+(-12)*((log(20))*(sqrt(13)))+(-3/8)*((log(5))*(sqrt(13)))+(99/8)*((log(33))*(sqrt(13)))+(37/4)*((log(11))*(sqrt(65)))+(273/32)*((log(152))*(sqrt(65)))+(-10)*((log(99))*(sqrt(65)))+(1/32)*((log(26214400000000000000000000000000000000000000000))*(sqrt(65)))+(23/16)*((log(3))*(sqrt(65)))+(297/32)*((log(23))*(sqrt(65)))+(2)*((log(5120000))*(sqrt(65)))+(-91/243)*((log(171))*(sqrt(754)))+(-91/243)*((log(10))*(sqrt(754)))+(2)*((sqrt(1378)))+(-13/32)*((log(39))*(sqrt(1537)))+(13/32)*((log(92))*(sqrt(1537)))+(-63/200)*((log(230))*(sqrt(689)))+(63/200)*((log(430))*(sqrt(689)))))
````

### 2.3 Submission File Structure and Byte-Exact Reconstruction

`submission.txt` is the exact canonical submission delivered with the bundle:
- **Size:** 75,943 bytes (ASCII/UTF-8 text; **no trailing newline** after the final answer line).
- **SHA-256:** `f6a723e8bb95b8eb49e2c4e012ffadb1452595e9f78603072ea91c75a137cd61`.
- **Exact byte structure:**
  `submission_bytes = b"PROOF:\n" + proof_body_bytes.strip() + b"\n\nFINAL ANSWER: " + answer_bytes.strip()`
  where `proof_body_bytes` is the 32,892-byte `proof_body.txt` (reproduced **verbatim** in Appendix B, SHA-256 `ce1a96bcef6d098327895473507756a5287df90baef433dd895bd9ab190d3bbf`) and `answer_bytes` is the 43,029-byte expression of Section 2.2. (Equivalently, `proof_body_bytes` itself ends with a single `\n`, so `b"PROOF:\n" + proof_body_bytes + b"\nFINAL ANSWER: " + answer_bytes` is byte-identical.)
- **Submitted proof vs expanded proof:** the `PROOF:` body in `submission.txt` is the concise self-contained derivation written for the benchmark submission (Sections 1–6 of `proof_body.txt`: geometry, same-edge pairs, visibility decomposition, per-cell integration, final assembly, and explicitly separated verification checks). Section 4 of this report gives the expanded formal lemma-by-lemma proof with pure-standard-library certificate verification (Lemmas L1–L16 and Theorem D4). Both prove the same exact value and both end with the identical 43,029-character expression.
- **Round-trip and format status:** `starts_with_PROOF: true`, exactly one `FINAL ANSWER:` line (`count: 1`), nothing trailing (`trailing: false`), `grade_short` `format_valid=True` with all 7 checks `True` and `notes=[]`, and clean-run rebuild `rebuilt_submission_byte_identical_to_bundled: true` (full JSON in Section 6.1). Clean-extraction `scripts/build_submission.py` assembles `submission.txt` using exactly this rule and verifies the round trip at 130 dps.

A turnkey standard-library script in **Appendix B** extracts `answer_compact_v1.txt`, `proof_body.txt`, `D_compact.txt`, and `N_compact.txt` directly from this report by exact byte count, verifies all four SHA-256 digests, checks `answer == b"(" + N_compact + b")/(" + D_compact + b")"`, reconstructs `submission.txt`, and verifies its 75,943-byte length and SHA-256. Thus a reader holding **only this Markdown file** can reproduce the exact canonical submission byte-for-byte.

---

## 3. Proof Architecture and Evidence-Separation Overview

This section is a short reader's guide to the complete proof in Section 4 and the certificates and cross-checks in Sections 5–6. It introduces no assumptions beyond those proved there.

### 3.1 Exact Dependency Chain

The derivation of $\mathbb E[\ln\lvert PQ\rvert\mid A]=N/D$ proceeds by exact implications only:

1. **Exact polygon geometry (L1, from integer determinants):** the 9 vertices define a simple closed counterclockwise polygonal curve of area $42$, with non-collinear adjacent edges, reflex vertices exactly $(4,7),(5,4),(7,2)$, and 36 pairwise distinct supporting edge lines. Hence $\mathcal P$ is a well-defined closed Jordan region.
2. **Measure-theoretic reduction and nondegenerate conditioning (L2–L5):** arc-length coordinates $P_i(u)=V_i+uW_i$, $Q_j(v)=V_j+vW_j$ turn the joint law into $\frac{\ell_i\ell_j}{L_{\mathrm{per}}^2}\,du\,dv$ on each of the 81 ordered edge-pair squares, up to vertex sets of measure zero. Log-distance is integrable (L4), so $\mathbb P(A)=D/L_{\mathrm{per}}^2$ and $\mathbb E[\ln\lvert PQ\rvert\mathbf 1_A]=N/L_{\mathrm{per}}^2$. Diagonal pairs contribute $D_{\mathrm{diag}}=\sum L_{2,i}=202$ and $N_{\mathrm{diag}}=\sum L_{2,i}(\tfrac12\ln L_{2,i}-\tfrac32)$ (L5); Cauchy–Schwarz gives $L_{\mathrm{per}}^2\le1818$, hence $\mathbb P(A)\ge202/1818=1/9>0$ and $\mathbb E[\ln\lvert PQ\rvert\mid A]=N/D$ (L2).
3. **Exact visibility partition up to measure-zero curves (L6–L10, Corollary L10.1):**
   - Collinearity of $P_i(u),V_k,Q_j(v)$ is equivalent (where $\gamma_k u+\delta_k\ne0$) to $v=\phi_k(u)=\frac{\alpha_k u+\beta_k}{\gamma_k u+\delta_k}$ with integer coefficients (L6).
   - `root_status` decides roots of degree-$\le2$ rational polynomials on open rational intervals exactly via `Fraction`, `math.isqrt`, and exact quadratic-surds sign comparisons, with zero floating point (L7).
   - On any non-empty open connected region $R$ satisfying H0 ($0<v<1$), H2 (no vertex on line $PQ$), and H3 ($P(u)\notin L(e_m)$ for all $m\ne i$), the visibility indicator $\chi_{ij}$ is **constant** (L8: interior edge-crossing sets $S_m$ are clopen in $R$; gap midpoints $Y_j$ map into interior or exterior of the Jordan curve without meeting $\partial\mathcal P$; segment containment reduces to finitely many gap-midpoint tests).
   - `seg_in_poly(p,q)` decides $[p,q]\subseteq\mathcal P$ exactly for all rational $p,q$ (L9: exact overlap endpoints split $[0,1]$ into gaps on which boundary-intersection status is clopen, plus exact ray-casting parity for midpoints and endpoint checks).
   - The pure-stdlib verifier `certificates/verify_visibility_certificate.py` certifies, on every one of the 377 off-diagonal open slabs: denominator root-freeness of all 11 candidates, pairwise non-crossing or identity of all $\binom{11}{2}=55$ candidate pairs, exact interval cover of $(0,1)$ by consecutive in-range curves, H0/H2/H3 root-freeness bounds on every open region, and exact `seg_in_poly` evaluation at one rational midpoint per region (L10). Together with L1, L7, L8, L9 and Tonelli's theorem, this proves the 803 labeled open regions are non-empty, open, connected, pairwise disjoint, cover $[0,1]^2$ up to measure zero, and carry **exact** labels `chi` $=\chi_{ij}$ everywhere on each open region. Their 389 `chi=1` regions match `cells.json` 1-to-1 (`check_certificate_matches_cells.py`).
   - Therefore $D$ and $N$ reduce exactly to 9 diagonal terms plus 380 off-diagonal cell integrals $J_{0,c}$ and $J_{1,c}$ weighted by $\ell_{i_c}\ell_{j_c}=\sqrt{L_{2,i_c}L_{2,j_c}}$ (Corollary L10.1).
4. **Exact per-cell antiderivatives and endpoint limits (L11–L15):**
   - One-sided interior limits of exact antiderivatives equal definite integrals of Lebesgue-integrable functions (L11), and combining logarithms of functions positive on the open interval is an exact pointwise identity on that interval (`combine_log_terms` justification).
   - Rational functions with denominator root-free on $(a,bb)$ have exact antiderivatives built from rational terms, `log(sQ*Q)` with `sQ*Q>0`, and `atan` primitives via partial fractions over $\mathbb Q$ with irreducible factors of degrees 1 and 2 (L12).
   - Since H3 at $m=j$ forces $c_{\mathrm r}(u)=\det(W_j,P_i(u)-V_j)\ne0$ on $(u_a,u_b)$, $\Delta(u,v)=b(v-m(u))^2+c_{\mathrm r}(u)^2/b\ge c_{\mathrm r}(u)^2/b>0$ on each off-diagonal cell; the inner $v$-integral is exactly $h(u)=\Phi(u,R(u))-\Phi(u,L(u))$ (L13).
   - Substituting $w=B-m=\mathrm{Nm}/d_w$, $\eta=c_{\mathrm r}^2/b^2$, $\sigma=\operatorname{sgn}(c_{\mathrm r}(u_m))$, $H=\sigma c_{\mathrm r}/b=|c_{\mathrm r}|/b>0$, $D_m=d_w H$, $M=\mathrm{Nm}/D_m$, $P_4=\mathrm{Nm}^2+\eta d_w^2=D_m^2+\mathrm{Nm}^2>0$, the outer primitive $\Phi(u,B(u))$ decomposes into four explicit pieces integrated exactly by integration by parts, rational partial fractions, branch-selected real primitives $F(X)$ using $-\operatorname{Li}_2(X)$ for $X<1$ and $\operatorname{Li}_2(1/X)+\tfrac12(\ln X)^2$ for $X>1$, and conjugate-pair primitives $-2\operatorname{Re}\operatorname{Li}_2(t/a_r)+\ln(|a_r|^2)\ln|t|$ (L14). All endpoint one-sided limits of $G_B$ are proved finite. Dilogarithm derivative, branch-cut avoidance, Schwarz-reflection reality, and endpoint continuity at $z=1$ or off the cut are proved in L15, justifying direct substitution for `t_poly` terms.
5. **Exact assembly and real-valuedness (L16, D4, Corollary D4.1):** collecting like non-rational basis monomials over $\mathbb Q$ (expanding only outer products, never inside function arguments) produces `D_compact` and `N_compact`; independent re-parsing and pure commutative-ring expansion of `D_compact - D_sum` and `N_compact - N_sum` give exact `Integer(0)`. `answer_compact_v1` is literally `(<N_compact>)/(<D_compact>)`. Theorem D4 (certified by exact AST/rational/Gaussian-rational checks and exact `Fraction` interval arithmetic) proves every `log` and `sqrt` argument is a positive rational, every `atan` argument is rational, every unwrapped `polylog(2,z)` has rational $z\in[-13/3,-3/13]\subset(-\infty,1)$, every `re(polylog(2,z))` has Gaussian rational $z\notin[1,\infty)$, `I` occurs only inside those polylog arguments, and the sole `Pow(...,-1)` base $D$ lies in an exact rational interval around $854.032953\ldots>0$. Hence the 43,029-character string denotes a single well-defined real number equal to $N/D=\mathbb E[\ln\lvert PQ\rvert\mid A]$.

### 3.2 Index of Definitions, Lemmas, and Theorems

| Label | Statement (summary) | Location in this report |
|---|---|---|
| Definition D1 | Vertices $V_i$, edges $e_i$, vectors $W_i$, squared lengths $L_{2,i}$, lengths $\ell_i$ | Section 4.1 |
| Definition D2 | Perimeter $L_{\mathrm{per}}$, arc-length and unit-square measures | Section 4.2 |
| Definition D3 | Candidate curve list $\mathcal C_{ij}=[0,1,\phi_0,\dots,\phi_8]$ and certificate schema | Section 4.3 |
| **Lemma L1** | Simple closed curve, CCW orientation, area $42$, non-collinearity, reflex vertices, 36 distinct edge lines | Section 4.1 (proof; 27-row table in Section 5.1) |
| **Lemma L2** | $\mathbb E[\ln\lvert PQ\rvert\mid A]=N/D$, $D\ge202$, $\mathbb P(A)\ge1/9>0$, $N_{\mathrm{diag}}$ closed form | Section 4.2 |
| **Lemma L3** | Exact squared-distance identity $\Delta(u,v)=b(v-m(u))^2+c_{\mathrm r}(u)^2/b$ | Section 4.2 |
| **Lemma L4** | Absolute integrability of $\ln\Delta$, Fubini–Tonelli and DCT for truncations | Section 4.2 |
| **Lemma L5** | Same-edge exact values $I_{0,ii}=1$, $I_{1,ii}=\frac12\ln L_{2,i}-\frac32$ | Section 4.2 |
| **Lemma L6** | Collinearity equivalence and integer-coefficient Möbius curves $\phi_k(u)$ (plus degeneracy/pole remark and critical-$u$ generator note) | Section 4.3 |
| **Lemma L7** | Exact root-freeness classifier `root_status` and `sign_of_p_plus_q_sqrtD` (zero floats) | Section 4.3 |
| **Lemma L8** | Segment-Visibility Constancy Lemma on open curve-free regions (H0, H2, H3) | Section 4.3 (five-step proof) |
| **Lemma L9** | Soundness and completeness of exact rational `seg_in_poly` iff $[p,q]\subseteq\mathcal P$ | Section 4.3 |
| **Lemma L10** | Exhaustive, pairwise disjoint, exact-labeled certificate partition (803 open regions), a.e. reduction of $I_{0,ij},I_{1,ij}$, 1-to-1 match with `cells.json` | Section 4.3 (Steps A–E) |
| **Corollary L10.1** | Exact reduction of $D$ and $N$ to 9 diagonal terms plus 380 off-diagonal 1D integrals $J_{0,c},J_{1,c}$ | Section 4.3 |
| **Lemma L11** | Endpoint-limit evaluation principle (`F(b^-)-F(a^+)`) and exactness of `combine_log_terms` on open intervals | Section 4.4.1 |
| **Lemma L12** | Exact rational-function antiderivatives over $\mathbb Q$ on denominator-root-free intervals (linear and quadratic factors) | Section 4.4.1 (Steps 1–4) |
| **Lemma L13** | Inner $v$-antiderivative $\Phi(u,v)$, strict positivity of $\Delta$ on cells, outer integrability | Section 4.4.2 |
| **Lemma L14** | Exact outer antiderivative `boundary_prim_subinterval` $G_B$ and finite one-sided limits at endpoints | Section 4.4.3 (Pieces A, B1, B2, C and endpoint limits) |
| **Lemma L15** | Principal $\operatorname{Li}_2$ derivative/branch-cut/reality/continuity facts and endpoint continuity of all `t_poly` terms; cleanliness and exact $J_0$ values | Section 4.4.4 |
| **Lemma L16** | Exact ring assembly of `D_compact`, `N_compact`, `answer_compact_v1` (`Integer(0)` differences under pure ring expansion) | Section 4.5 |
| **Theorem D4** | Exact real-valuedness, leaf domain safety, branch-cut avoidance, and denominator nonvanishing of the 43,029-character expression | Section 4.5 |
| **Corollary D4.1** | The submitted 43,029-character string is exact and equals $\mathbb E[\ln\lvert PQ\rvert\mid A]=N/D$ | Section 4.5 |

### 3.3 Explicit Separation of Proof vs Evidence (Four Required Categories)

The proof of $\mathbb E[\ln\lvert PQ\rvert\mid A]=N/D$ uses **only Category 1 and Category 2** below. Categories 3 and 4, and the finite-grid cross-check noted underneath, are reported in Section 6 strictly as corroboration and are **never** substituted into the exact formulas or used to establish an exact identity.

| Required category | Concrete ingredients in this work | Role and epistemic status |
|---|---|---|
| **1. Hand proof (pure mathematics)** | Measure reduction $ds=\ell\,du$ and conditioning (L2); squared-distance identity (L3); log-integrability and Tonelli/Fubini/DCT exchanges (L4); diagonal closed forms (L5); Möbius collinearity algebra (L6); correctness of `root_status` and `sign_of_p_plus_q_sqrtD` (L7); five-step topological Constancy Lemma (L8); `seg_in_poly` iff proof and ray-casting parity (L9); Steps A–E of L10 (IVT, non-crossing interval cover, Tonelli measure-zero graph proof, Constancy hypotheses, a.e. indicator identity); L11 endpoint-limit and log-combining principles; L12–L14 antiderivative differentiation proofs and endpoint-limit bounds; L15 `Li_2` power-series derivative, identity theorem, Schwarz reflection, Weierstrass M-test continuity and branch-cut avoidance; L16 ring-homomorphism argument; mathematical implications in D4 (`lo`, `hi` interval proof via atanh series with exact rational geometric tail bounds and `isqrt` bounds). | Exact mathematical proof from real analysis, measure theory, topology (Jordan Curve Theorem, connectedness, Bolzano–Weierstrass compactness), and complex analysis of the dilogarithm. Hypotheses about this specific polygon/decomposition are discharged by Category 2 certificates. |
| **2. Exact finite certificates / symbolic identities (zero floating-point decisions)** | **Exact integer/rational certificates (pure stdlib `Fraction`, `math.isqrt`, integers):** polygon simplicity (27 edge pairs), shoelace area $84$, turning cross products, edge-line distinctness (L1, `geometry_certificate.json`); full 803-region partition: 377 slabs, 4,147 denominator pole checks, 19,505 non-crossing + 1,230 identical-curve checks, 794 H1 checks, 7,146 H2 checks, 6,352 H3a checks, 803 exact midpoint `seg_in_poly` labels (L10, `visibility_certificate.json`); 1-to-1 match of 389 `chi=1` regions to `cells.json`. **Exact symbolic algebra over `Q`:** factorizations of denominators and $P_4$ into monic irreducibles all of degrees 1 or 2 (`sp.expand(chk-P)==0`); partial-fraction polynomial identities (`sp.expand(lhs-rhs)==0`); `D_m^2+\mathrm{Nm}^2=P_4` (`assert ... == 0`); inner antiderivative symbolic derivative residual `0` (`sp.simplify`); pure ring expansion `D_compact - D_sum -> Integer(0)` and `N_compact - N_sum -> Integer(0)` (`verify_assembly_exact.py`); AST node-type/leaf-argument exact rational and Gaussian-rational comparisons and branch-cut checks (`verify_expression_exact_leaves.py`); exact `Fraction` interval bound $0<lo<D<hi$; exact rational branch-margin audit ($3/46$ and $1/96$ vs $10^{-12}$). | Finite, deterministic, exact arithmetic/algebraic certificates. Every verifier is executable offline; the two main geometric/partition verifiers need **only Python's standard library** (`python3 -I` tested with SymPy absent) and run in ~2 seconds total. Full outputs and counters are in Section 5. |
| **3. Deterministic numerical integration and floating-point / high-precision numerical checks (NOT proof)** | (a) **50-digit deterministic tanh-sinh quadrature** per cell (`mpmath.quad`, `hp_quad.py`) without antiderivatives for the 380 off-diagonal cells: max per-cell differences `5.7143e-51` ($I_0$) and `4.6163e-50` ($I_1$), total $E$ difference `1.03e-51` (Section 6.2). (b) **70-dps floating-point residual sampling** of symbolic outer derivatives $d(G_R-G_L)/du$ at 1,900 interior rational points: max residual `4.0026102e-69`, 0 failures (Section 6.3; L14 is the analytic proof). (c) **130-dps / 120-dps round-trip numerical evaluation** of the parsed final string with pure `mpmath` (`mp_eval`) vs 55-digit cell-sum totals: difference `2.2452288513e-56` (Section 6.1). (d) **90-dps `atan` imaginary-part check** (superseded for proof by exact rational `atan` leaf checks in D4) and 65-dps imaginary-part display `"0"` of $I_1$. | Numerical corroboration guarding against coding or transcription mistakes and providing human-readable decimal values. Approximate residuals (even $10^{-69}$) are **never** proofs of equality. |
| **4. Monte Carlo / quasi-Monte Carlo and other stochastic floating-point evidence (NOT proof)** | Whole-boundary scrambled **Sobol QMC** (`qmc_direct.py`): 8 independent scrambles × $2^{20}=1{,}048{,}576$ pairs = 8,388,608 samples directly on boundary arc length using float64 edge mapping and heuristic float visibility tolerances (Section 6.5). Results: $\mathbb P(A)=0.53050685\pm0.00000663$ (~0.02 SE from exact display), $\mathbb E[\ln\lvert PQ\rvert\mathbf 1_A]=0.62214056\pm0.00001552$ (~0.28 SE), $\mathbb E[\ln\lvert PQ\rvert\mid A]=1.17272860\pm0.00001730$ (~0.50 SE). | Statistical evidence independent of cells and antiderivatives. Used solely to detect gross errors; never enters $N$, $D$, or any proof step. |

**Note on the 1,166,400-point exact rational grid check (`verify_cells.py`, Section 6.4):** this cross-check evaluates exact `Fraction` rational point containment on a $120\times120$ midpoint grid per ordered pair ($81\times120\times120=1{,}166{,}400$ exact point tests, **0 mismatches**). Each individual point statement is exact rational arithmetic, but a finite grid cannot by itself prove continuous non-crossing or constancy everywhere on $[0,1]^2$. Accordingly, **Lemma L10 does not use this grid test**; it proves the continuous partition on open regions from root-freeness certificates (Category 2) and L8–L9 (Category 1). The grid check is an independent exact-arithmetic audit of generator `scripts/cells.py` against `seg_in_poly`.

---
## 4. Complete Mathematical Proof (Self-Contained Lemma-by-Lemma Derivation)

Every step below is exact. Hand proofs, exact symbolic identities over $\mathbb Q$, exact rational/integer finite certificates, and numerical cross-checks are explicitly distinguished (summary in Section 3.3; full classification table in Section 4.6).

### 4.0 Notation and Conventions

Throughout, $\mathbb Q$ denotes the rational numbers, $\mathbb R$ the real numbers, and $\mathbb C$ the complex numbers with imaginary unit $\mathrm{i}$ (written `I` in the computer algebra output). For planar vectors $a=(a_1,a_2)$ and $b=(b_1,b_2)$ we write
$$a\cdot b = a_1 b_1 + a_2 b_2,\qquad \det(a,b)=\operatorname{cross}(a,b)=a_1 b_2-a_2 b_1,\qquad |a|=\sqrt{a_1^2+a_2^2}.$$
For a polynomial $P(u)$ with real or rational coefficients we write $\deg P$ for its degree and $\operatorname{lc}(P)$ for its leading coefficient.

Conventions on real and complex functions used in the proof and in the final expression:

- $\ln$ (written `log` in code and in the answer) is the natural logarithm. In every logarithm appearing in the *final submitted expression*, the argument is an **exact strictly positive rational number** (proved in Theorem D4 (Domain Certificate D4, Section 4.5) and machine-certified by `verify_expression_exact_leaves.py` with clean-run output in Section 5.4, by exact rational arithmetic). During intermediate antiderivative construction we also write $\ln|x|$ for positive $x\ne 0$, which equals $\ln x$ if $x>0$ and $\ln(-x)$ if $x<0$.
- $\operatorname{atan}$ (written `atan`) is the principal real arctangent with values in $(-\pi/2,\pi/2)$, continuous and odd on all of $\mathbb R$, with derivative $1/(1+x^2)$.
- $\sqrt{x}$ for $x>0$ is the positive real square root. All 24 distinct square-root bases in the final expression are exact strictly positive rational numbers (Domain Certificate D4).
- $\operatorname{Li}_2(z)$ (written `polylog(2, z)`) is the dilogarithm, analytic on $\mathbb C\setminus[1,\infty)$ and real-valued on $(-\infty,1]$, defined for $|z|\le 1$ by $\operatorname{Li}_2(z)=\sum_{n\ge 1} z^n/n^2$ and elsewhere by analytic continuation; it satisfies $\frac{d}{dz}\operatorname{Li}_2(z)=-\frac{\operatorname{Log}(1-z)}{z}$ where $\operatorname{Log}$ is the principal complex logarithm with real part $\ln|w|$ for $w\ne 0$. We use only principal $\operatorname{polylog}(2,\cdot)$ values on paths where arguments never meet the branch cut $[1,\infty)$ (proved in Lemmas L14 and L15).
- $\operatorname{re}(z)$ (written `re`) is the real part $\operatorname{Re}(z)$ of a complex number. In the final expression `re` occurs only as `re(polylog(2, z))`, and `I` occurs only inside those `polylog(2, ...)` arguments (Domain Certificate D4), so the entire submitted expression is manifestly real-valued.

### 4.1 Geometry of the Polygon and Basic Exact Facts

**Definition D1 (Vertices, edges, and derived data).** Let $V_0,\dots,V_8$ be the vertices in counterclockwise order as given:
$$V_0=(8,0),\; V_1=(10,2),\; V_2=(9,5),\; V_3=(4,7),\; V_4=(1,9),\; V_5=(5,4),\; V_6=(1,5),\; V_7=(0,0),\; V_8=(7,2),$$
and set $V_9=V_0$. For $i=0,\dots,8$ let edge $e_i$ be the closed straight segment joining $V_i$ to $V_{i+1}$:
$$e_i=\{V_i+uW_i: u\in[0,1]\},\qquad W_i=V_{i+1}-V_i,\qquad L_{2,i}=|W_i|^2,\qquad \ell_i=\sqrt{L_{2,i}}.$$
The exact integer data are:

| $i$ | $V_i$ | $V_{i+1}$ | $W_i$ | $L_{2,i}$ | $\ell_i$ | $\det(W_{i-1},W_i)$ |
|---|---|---|---|---|---|---|
| 0 | $(8,0)$ | $(10,2)$ | $(2,2)$ | $8$ | $2\sqrt2$ | $6$ |
| 1 | $(10,2)$ | $(9,5)$ | $(-1,3)$ | $10$ | $\sqrt{10}$ | $8$ |
| 2 | $(9,5)$ | $(4,7)$ | $(-5,2)$ | $29$ | $\sqrt{29}$ | $13$ |
| 3 | $(4,7)$ | $(1,9)$ | $(-3,2)$ | $13$ | $\sqrt{13}$ | $-4$ |
| 4 | $(1,9)$ | $(5,4)$ | $(4,-5)$ | $41$ | $\sqrt{41}$ | $7$ |
| 5 | $(5,4)$ | $(1,5)$ | $(-4,1)$ | $17$ | $\sqrt{17}$ | $-16$ |
| 6 | $(1,5)$ | $(0,0)$ | $(-1,-5)$ | $26$ | $\sqrt{26}$ | $21$ |
| 7 | $(0,0)$ | $(7,2)$ | $(7,2)$ | $53$ | $\sqrt{53}$ | $33$ |
| 8 | $(7,2)$ | $(8,0)$ | $(1,-2)$ | $5$ | $\sqrt5$ | $-16$ |

Here $\sum_{i=0}^8 L_{2,i}=8+10+29+13+41+17+26+53+5=202$.

**Lemma L1 (Simple polygon, orientation, non-collinearity).** Let $C=\bigcup_{i=0}^8 e_i$.
1. $C$ is a simple closed curve: non-adjacent closed edges are pairwise disjoint (no proper crossings and no touching points).
2. The orientation is counterclockwise with enclosed area $42$: the signed double area is $\sum_{i=0}^8 \det(V_i,V_{i+1})=84$.
3. No two adjacent edges are collinear ($\det(W_{i-1},W_i)\ne 0$ for all $i$), and the reflex vertices (negative turning cross product) are exactly $(4,7),(5,4),(7,2)$.
4. No vertex lies on the line of a non-incident edge, and no two distinct edge lines $L(e_i):=\{V_i+tW_i:t\in\mathbb R\}$ coincide: $L(e_i)\ne L(e_j)$ for $i\ne j$.

*Proof.* Each assertion is an exact integer computation from the coordinates in Definition D1 (integers below are exact, not floating point):

1. For each of the $\binom{9}{2}-9=27$ non-adjacent unordered index pairs $\{i,j\}$ we compute the four integer orientation values $o_1=\det(V_{i+1}-V_i,V_j-V_i)$, $o_2=\det(V_{i+1}-V_i,V_{j+1}-V_i)$, $o_3=\det(V_{j+1}-V_j,V_i-V_j)$, $o_4=\det(V_{j+1}-V_j,V_{i+1}-V_j)$. Two closed segments intersect if and only if (they straddle each other strictly: $o_1 o_2<0$ and $o_3 o_4<0$) or (an endpoint lies on the other segment, which when $o_k=0$ is checked by exact min/max coordinate comparisons). The complete table of these 27 quadruples $(o_1,o_2,o_3,o_4)$ is given in Section 5.1 below; none straddle strictly and none have an endpoint on the other segment. Adjacent edges share only their common vertex by inspection of their endpoints. Hence $C$ is a simple closed curve.
2. By direct summation $\sum_{i=0}^8 (x_i y_{i+1}-x_{i+1} y_i)=84>0$. By the Jordan Curve Theorem the simple closed curve $C$ separates the plane into exactly two connected components, a bounded open interior $\operatorname{int}(\mathcal P)$ of area $84/2=42$ and an unbounded exterior; $\mathcal P=\operatorname{int}(\mathcal P)\cup C$ is the closed polygonal region of the statement. Since the signed area is positive, $(V_i)$ lists the boundary counterclockwise.
3. From the table the turning cross products $\det(W_{i-1},W_i)$ at vertex $V_i$ are $6,8,13,-4,7,-16,21,33,-16$ for $i=0,1,2,3,4,5,6,7,8$ respectively. None is zero, so no two adjacent edges are collinear. The negative entries occur at indices $i=3,5,8$, where $V_3=(4,7)$, $V_5=(5,4)$, and $V_8=(7,2)$. Explicitly:
   $$\det((-5,2),(-3,2))=-4,\qquad \det((4,-5),(-4,1))=-16,\qquad \det((7,2),(1,-2))=-16,$$
   while the other six cross products are positive ($6,8,13,7,21,33$). Hence the reflex vertices are **exactly $(4,7),(5,4),(7,2)$**.
4. For every edge $j$ and every vertex index $k\notin\{j,j+1\pmod 9\}$ we check the integer $\det(W_j,V_k-V_j)\ne 0$: none is zero (checked by exact integer arithmetic in `verify_geometry_certificate.py`, included in the companion bundle at `certificates/verify_geometry_certificate.py`, SHA-256 `546118b2655323afcadcf7caa9cc4d35f25c19cf7e2143620b07f38a842dd235`). For $i<j$, $L(e_i)=L(e_j)$ would require both $\det(W_i,W_j)=0$ and $\det(W_i,V_j-V_i)=0$. For non-adjacent $i,j$ the first condition with $\det(W_i,V_j-V_i)=0$ is precisely $V_j$ lying on $L(e_i)$, already excluded. For adjacent indices $j=i+1$, $L(e_i)=L(e_j)$ would imply $\det(W_i,W_{i+1})=0$ (common point $V_{i+1}$ plus equal lines), excluded in (3). Hence all 36 edge lines are pairwise distinct. $\blacksquare$

*(Note on self-contained arithmetic in item 4: $\det(W_i,V_j-V_i)$ values are exact integers computed from coordinates given in Definition D1; the geometry certificate lists `W`, `L2`, and cross products explicitly and the embedded pure-stdlib verifier recomputes them in milliseconds.)*

**Remark (Dependencies on computation for L1).** Item 1 and item 4 reduce to finitely many integer cross products and comparisons whose full input/output values are tabulated in this report (Section 5.1) and in `certificates/geometry_certificate.json`, and are recomputed by a 70-line pure-Python standard-library verifier (`certificates/verify_geometry_certificate.py`, source in `certificates/verify_geometry_certificate.py` in the bundle). No floating point or symbolic solver is used.

### 4.2 Probability Measure, Reduction to $N/D$, Integrability, and Well-Defined Conditioning

**Definition D2 (Arc-length coordinates and measures).** The perimeter is
$$L_{\mathrm{per}}=\sum_{i=0}^8 \ell_i = 2\sqrt2+\sqrt5+\sqrt{10}+\sqrt{13}+\sqrt{17}+\sqrt{26}+\sqrt{29}+\sqrt{41}+\sqrt{53}.$$
On edge $e_i$ the arc-length parameter $s_i\in[0,\ell_i]$ relates to unit parameter $u\in[0,1]$ by $s_i=\ell_i u$, $P_i(u)=V_i+uW_i$, so $ds_P=\ell_i\,du$. Similarly on edge $e_j$, $Q_j(v)=V_j+vW_j$, $ds_Q=\ell_j\,dv$. Two points $P,Q$ chosen independently and uniformly with respect to arc length on $\partial\mathcal P=C$ have joint probability law $\mu=\mu_1\otimes\mu_1$ on $\partial\mathcal P\times\partial\mathcal P$, where $\mu_1=(1/L_{\mathrm{per}})\,ds$ is uniform arc-length probability on $C$.

**Lemma L2 (Exact reduction to boundary integrals $D$ and $N$).** Define for $i,j\in\{0,\dots,8\}$ the visibility indicator
$$\chi_{ij}(u,v)=\begin{cases}1,& [P_i(u),Q_j(v)]\subset\mathcal P \quad(\text{event }A),\\ 0,& \text{otherwise},\end{cases}$$
where $[P,Q]=\{P+t(Q-P):t\in[0,1]\}$ is the closed segment. Define
$$I_{0,ij}=\int_0^1\int_0^1 \chi_{ij}(u,v)\,du\,dv,\qquad I_{1,ij}=\int_0^1\int_0^1 \chi_{ij}(u,v)\ln|P_i(u)-Q_j(v)|\,du\,dv,$$
and
$$D=\sum_{i=0}^8\sum_{j=0}^8 \ell_i\ell_j I_{0,ij},\qquad N=\sum_{i=0}^8\sum_{j=0}^8 \ell_i\ell_j I_{1,ij}.$$
Then:
1. The conditional expectation in the problem equals $\mathbb E[\ln|PQ|\mid A]=N/D$.
2. The diagonal contribution to $D$ is exactly $\sum_{i=0}^8 \ell_i^2=\sum_{i=0}^8 L_{2,i}=202$. Consequently
   $$P(A)\ge \frac{202}{L_{\mathrm{per}}^2}\ge \frac{202}{1818}=\frac19>0,$$
   so conditioning on $A$ is rigorously well-defined (this inequality uses no numerical approximation).
3. The diagonal contribution to $N$ is the exact closed form
   $$N_{\mathrm{diag}}=\sum_{i=0}^8 L_{2,i}\Big(\tfrac12\ln L_{2,i}-\tfrac32\Big)
   =\tfrac12\big(8\ln 8+10\ln 10+29\ln 29+13\ln 13+41\ln 41+17\ln 17+26\ln 26+53\ln 53+5\ln 5\big)-303.$$

*Proof.* Each point of $e_i\setminus\{V_i,V_{i+1}\}$ has a unique representation $P_i(u)$ with $u\in(0,1)$. The map $(u,v)\mapsto(P_i(u),Q_j(v))$ is a bijection from $(0,1)^2$ onto $(e_i\setminus\{V_i,V_{i+1}\})\times(e_j\setminus\{V_j,V_{j+1}\})$. For fixed $i$, the set of points on $\partial\mathcal P$ lying on two edges simultaneously is contained in the finite set of vertices, which has 1D Lebesgue (arc-length) measure zero. Hence the 81 sets $E_{ij}=(e_i\setminus\{V_i,V_{i+1}\})\times(e_j\setminus\{V_j,V_{j+1}\})$ are pairwise disjoint $\mu$-measurable subsets of $\partial\mathcal P\times\partial\mathcal P$, and their union differs from $(\partial\mathcal P)\times(\partial\mathcal P)$ by a set of $\mu$-measure zero (a finite union of segments lying in $\{P=V_k\}$ or $\{Q=V_k\}$, each of $\mu$-measure zero). By countable additivity and change of variables $ds_P=\ell_i\,du$, $ds_Q=\ell_j\,dv$ with constant Jacobian $\ell_i\ell_j$:
$$\mathbb P(A)=\iint_{\partial\mathcal P\times\partial\mathcal P}\frac{\mathbf 1_A}{L_{\mathrm{per}}^2}\,ds_P\,ds_Q=\frac1{L_{\mathrm{per}}^2}\sum_{i,j}\ell_i\ell_j I_{0,ij}=\frac{D}{L_{\mathrm{per}}^2},$$
and similarly $\mathbb E[\ln|PQ|\,\mathbf 1_A]=N/L_{\mathrm{per}}^2$ once integrability of $|\ln|PQ||\mathbf 1_A$ is established (proved in Lemma L4 below). For a nondegenerate event $A$ with $P(A)>0$, conditioning satisfies $\mathbb E[\ln|PQ|\mid A]=\mathbb E[\ln|PQ|\mathbf 1_A]/\mathbb P(A)=(N/L_{\mathrm{per}}^2)/(D/L_{\mathrm{per}}^2)=N/D$ since $L_{\mathrm{per}}>0$. For diagonal pairs $i=j$, $[P_i(u),P_i(v)]=\{P_i(t):t\text{ between }u\text{ and }v\}\subset e_i\subset C\subset\mathcal P$, so $\chi_{ii}(u,v)=1$ everywhere on $[0,1]^2$ and $I_{0,ii}=1$. Hence $D\ge\sum_{i=0}^8 \ell_i\ell_i=\sum L_{2,i}=202$ because every summand is nonnegative. Finally, Cauchy–Schwarz gives $L_{\mathrm{per}}^2=(\sum_{i=0}^8 \ell_i)^2\le 9\sum_{i=0}^8 \ell_i^2=9\cdot 202=1818$, so $D/L_{\mathrm{per}}^2\ge 202/L_{\mathrm{per}}^2\ge 202/1818=1/9$. Item 3 follows from Lemma L5 below. $\blacksquare$

**Lemma L3 (Exact squared-distance identity).** Fix $i,j$ and set $b=L_{2,j}>0$, and define linear functions of $u$ with rational coefficients:
$$m(u)=\frac{W_j\cdot(P_i(u)-V_j)}{b}=m_0+m_1 u,\quad m_0=\frac{W_j\cdot(V_i-V_j)}{b},\; m_1=\frac{W_j\cdot W_i}{b},$$
$$c_{\mathrm r}(u)=\det(W_j,P_i(u)-V_j)=c_{\mathrm r,0}+c_{\mathrm r,1}u,\quad c_{\mathrm r,0}=\det(W_j,V_i-V_j),\; c_{\mathrm r,1}=\det(W_j,W_i).$$
Then for all $(u,v)\in\mathbb R^2$,
$$|P_i(u)-Q_j(v)|^2=\Delta(u,v):=b\,(v-m(u))^2+\frac{c_{\mathrm r}(u)^2}{b}.$$
Consequently $\ln|P_i(u)-Q_j(v)|=\frac12\ln\Delta(u,v)$ at every point with $\Delta(u,v)>0$.

*Proof.* Put $d=P_i(u)-V_j$. Since $Q_j(v)-V_j=vW_j$, we have $P_i(u)-Q_j(v)=d-vW_j$. Decompose $d$ into components parallel and perpendicular to $W_j$: let $d_\parallel=(d\cdot W_j/b)W_j=m(u)W_j$ and $d_\perp=d-d_\parallel$. Then $d_\perp\cdot W_j=d\cdot W_j-m(u)(W_j\cdot W_j)=0$, so $d_\perp\perp W_j$, and
$$d-vW_j=d_\perp+(m(u)-v)W_j.$$
By orthogonality (Pythagoras), $|d-vW_j|^2=|d_\perp|^2+(v-m(u))^2|W_j|^2$. Also
$$|d_\perp|^2=|d|^2-2m(u)(d\cdot W_j)+m(u)^2|W_j|^2=|d|^2-\frac{(d\cdot W_j)^2}{b}=\frac{b|d|^2-(d\cdot W_j)^2}{b}=\frac{\det(W_j,d)^2}{b},$$
where the last equality is the two-dimensional Lagrange identity $b|d|^2-(W_j\cdot d)^2=(W_j\times d)^2$ (both sides equal $w_1^2 d_2^2+w_2^2 d_1^2-2w_1w_2d_1d_2$). Since $d=V_i-V_j+uW_i$, expanding $\det(W_j,d)$ gives $c_{\mathrm r}(u)$, and $m(u)$ expands to $m_0+m_1u$ with rational coefficients because $b=L_{2,j}\in\mathbb Z_{>0}$. Finally $|PQ|=\sqrt\Delta>0$ whenever $\Delta>0$, so $\ln|PQ|=\ln\sqrt\Delta=\frac12\ln\Delta$. $\blacksquare$

**Lemma L4 (Absolute integrability and Fubini–Tonelli).** For every pair $(i,j)$, $|\ln|P_i(u)-Q_j(v)||$ is Lebesgue integrable on $[0,1]^2$. Hence $I_{0,ij}$ and $I_{1,ij}$ are well-defined finite Lebesgue integrals, invariant under integration order and under changing $\chi_{ij}$ on any set of 2D Lebesgue measure zero. Moreover, for any cell region $C$ and sequence of regions $C_\varepsilon\uparrow C$ (or converging to $C$ from inside in measure with dominated convergence), the integrals converge to the corresponding integrals over $C$, justifying the one-sided endpoint limits used below.

*Proof.* By Lemma L3, $\Delta(u,v)=b(v-m(u))^2+c_{\mathrm r}(u)^2/b=b\big((v-m(u))^2+c'(u)\big)$ with $c'(u)=c_{\mathrm r}(u)^2/b^2\ge 0$. Let $M_m=\max(|m(0)|,|m(1)|)<\infty$ (linear function maximum on $[0,1]$ at endpoints) and $M=1+M_m\ge 1$, and let $C_{c'}=\max_{u\in[0,1]}c'(u)<\infty$ ($c'$ quadratic, bounded on $[0,1]$). For every $u,v\in[0,1]$ put $t=v-m(u)$, so $|t|\le |v|+|m(u)|\le 1+M_m=M$. Then $t^2\le t^2+c'(u)\le M^2+C_{c'}=:\widetilde K$.
- Upper bound: $\ln\Delta(u,v)=\ln b+\ln(t^2+c'(u))\le \ln b+\ln\widetilde K=:U_0$, a constant independent of $(u,v)$ (write $U_0^+=\max(U_0,0)\ge0$).
- Lower bound: since $c'(u)\ge 0$, $t^2+c'(u)\ge t^2$ (with $\ln 0=-\infty$ on the single line $t=0$ for each fixed $u$), so $\ln(t^2+c'(u))\ge 2\ln|t|$ whenever $t\ne 0$. Hence for $t\ne 0$,
  $$-\ln\Delta(u,v)\le |\ln b|-2\ln|t|\le |\ln b|+2|\ln|t||.$$
Combining, $|\ln\Delta(u,v)|\le |\ln b|+U_0^++2|\ln|t||$ for almost all $(u,v)$ (the line $t=0$ has 2D measure zero). Now for fixed $u$, $t=v-m(u)$ ranges over an interval $[v_a(u),v_b(u)]\subset[-M,M]$ of length $1$ (specifically $v\in[0,1]\Rightarrow t\in[-m(u),1-m(u)]$), so
$$\int_0^1|\ln|v-m(u)||\,dv\le \int_{-M}^{M}|\ln|t||\,dt=2\int_0^M|\ln t|\,dt\le 2\big(M|\ln M|+M\big)\qquad(M\ge1),$$
because on $(0,1]$ an antiderivative of $-\ln t$ is $t-t\ln t$ with $\lim_{t\to0^+}(t-t\ln t)=0$, so $\int_0^1(-\ln t)\,dt=1$, while for $M\ge1$ we have $\int_1^M\ln t\,dt=M\ln M-M+1$, giving $2\int_0^M|\ln t|\,dt=2(M\ln M-M+2)\le2(M\ln M+M)$ (equality at $M=1$, and strict for $M>1$ since $2<2M$). Thus
$$\int_0^1\int_0^1|\ln\Delta(u,v)|\,dv\,du\le |\ln b|+U_0^++4\big(M|\ln M|+M\big)<\infty,$$
a finite bound independent of the geometry beyond constants. Multiplying by $\chi_{ij}\in\{0,1\}$ preserves integrability. Tonelli's theorem applied to $(\ln\Delta)_+$ and $(\ln\Delta)_-$ separately gives finiteness and Fubini's theorem permits changing integration order and decomposing $[0,1]^2$ into measurable pieces with disjoint interiors up to measure-zero boundaries. For convergence of truncated integrals $\iint_{C\cap\{u\in A_n\}}\to\iint_C$ as $\mathbf 1_{A_n}\to\mathbf 1_{(a,b)}$ almost everywhere, the integrands $|\ln\Delta|\mathbf 1_{A_n}$ are dominated by the integrable function $|\ln\Delta|$ on $[0,1]^2$, so Lebesgue's Dominated Convergence Theorem applies. $\blacksquare$

**Lemma L5 (Same-edge cell exact values).** For every $i\in\{0,\dots,8\}$:
$$I_{0,ii}=1,\qquad I_{1,ii}=\ln\ell_i-\frac32=\frac12\ln L_{2,i}-\frac32.$$
Thus the diagonal pair $(i,i)$ contributes $L_{2,i}$ to $D$ (since $\ell_i\ell_i=\ell_i^2=L_{2,i}$) and $L_{2,i}\big(\tfrac12\ln L_{2,i}-\tfrac32\big)$ to $N$. Summing gives Lemma L2's diagonal values.

*Proof.* We already proved $\chi_{ii}\equiv 1$ in Lemma L2, so $I_{0,ii}=\int_0^1\int_0^1 1\,du\,dv=1$. Since $P_i(u)-P_i(v)=(u-v)W_i$, we have $|P_i(u)-P_i(v)|=\ell_i|u-v|$ ($\ell_i>0$). By L4 integrability, Fubini applies:
$$I_{1,ii}=\int_0^1\int_0^1 \ln(\ell_i|u-v|)\,du\,dv=\ln\ell_i+2\int_0^1(1-t)\ln t\,dt.$$
(The change of variable formula $\int_0^1\int_0^1 f(|u-v|)\,du\,dv=2\int_0^1(1-t)f(t)\,dt$ follows from substituting $t=|u-v|$: for fixed $u$, splitting $\int_0^u f(u-v)dv+\int_u^1 f(v-u)dv$ and integrating $u$ over $[0,1]$ swaps the order of the two triangle integrals over $\{0\le v\le u\le1\}$ and $\{0\le u\le v\le1\}$, each giving $\int_0^1(1-t)f(t)dt$.) Integration by parts with $\lim_{t\to0^+}t\ln t=0$ and $\lim_{t\to0^+}t^2\ln t=0$ gives
$$\int_0^1\ln t\,dt=\big[t\ln t-t\big]_0^1=-1,\qquad \int_0^1 t\ln t\,dt=\Big[\tfrac{t^2}{2}\ln t-\tfrac{t^2}{4}\Big]_0^1=-\frac14.$$
Therefore $2\int_0^1(1-t)\ln t\,dt=2(-1-(-1/4))=2(-3/4)=-3/2$, and $I_{1,ii}=\ln\ell_i-\frac32=\frac12\ln L_{2,i}-\frac32$. The diagonal contribution to $D$ is $\sum \ell_i\ell_i=\sum L_{2,i}=202$ and to $N$ is $\sum \ell_i^2(\ln\ell_i-3/2)=N_{\mathrm{diag}}$ as displayed in Lemma L2. $\blacksquare$

### 4.3 Visibility Geometry, Möbius Curves, Constancy Lemma, and Exhaustive/Disjoint Classification

Fix ordered edge indices $(i,j)$ with $i\ne j$ (diagonal pairs $i=j$ were treated exactly in Lemma L5). We work in the parameter square $(u,v)\in[0,1]^2$ mapping to $P=P_i(u)=V_i+uW_i$ on edge $e_i$ and $Q=Q_j(v)=V_j+vW_j$ on edge $e_j$, with $V_9=V_0$.

**Lemma L6 (Collinearity curves are explicit Möbius functions).** For each vertex index $k\in\{0,\dots,8\}$ put $R_0=V_i-V_k$ and $S_0=V_j-V_k$, and define integers
$$\alpha_k=-\det(W_i,S_0),\qquad \beta_k=-\det(R_0,S_0),\qquad \gamma_k=\det(W_i,W_j),\qquad \delta_k=\det(R_0,W_j).$$
For all $(u,v)\in\mathbb R^2$, the determinant condition for collinearity of $P_i(u)$, $V_k$, and $Q_j(v)$ expands to
$$\det\big(P_i(u)-V_k,\;Q_j(v)-V_k\big)=0\quad\Longleftrightarrow\quad \big(\gamma_k u+\delta_k\big)v=\alpha_k u+\beta_k.$$
Consequently, whenever $\gamma_k u+\delta_k\ne0$, $V_k$ lies on the line through $P_i(u)$ and $Q_j(v)$ if and only if $v=\phi_k(u)$, where
$$\phi_k(u)=\frac{\alpha_k u+\beta_k}{\gamma_k u+\delta_k}.$$
Each $\phi_k$ is a rational function of $u$ with integer coefficients and denominator of degree at most $1$; if $\gamma_k\ne0$ it has at most one pole $u=-\delta_k/\gamma_k$. On every open slab used in our partition certificate, $\gamma_k u+\delta_k$ is proved to have no root in the open slab (Lemma L7 and Lemma L10), so $\phi_k$ is continuous and real-valued on every such slab.

*Proof.* Since $P_i(u)-V_k=R_0+uW_i$ and $Q_j(v)-V_k=S_0+vW_j$, bilinearity and skew-symmetry ($\det(a,a)=0$) of the $2\times2$ determinant give
$$\det(R_0+uW_i,\,S_0+vW_j)=\det(R_0,S_0)+u\det(W_i,S_0)+v\det(R_0,W_j)+uv\det(W_i,W_j).$$
Substituting $\det(R_0,S_0)=-\beta_k$, $\det(W_i,S_0)=-\alpha_k$, $\det(R_0,W_j)=\delta_k$, and $\det(W_i,W_j)=\gamma_k$ yields $-\beta_k-\alpha_k u+(\delta_k+\gamma_k u)v$. Setting this to zero gives $(\gamma_k u+\delta_k)v=\alpha_k u+\beta_k$. Dividing by $\gamma_k u+\delta_k\ne0$ gives the formula. $\blacksquare$

**Remark on degeneracies (poles, $0/0$ configurations, and parallel lines).** If $\gamma_k=\det(W_i,W_j)=0$, edge directions $W_i$ and $W_j$ are parallel, so $\delta_k=\det(V_i-V_k,W_j)$: the denominator $\gamma_k u+\delta_k=\delta_k$ is constant. If also $\delta_k=0$, then $V_i-V_k$ is parallel to $W_j$, so $V_k\in L(e_i)$; then for all $u$, $P_i(u)\in L(e_i)$ and collinearity $\det(P_i(u)-V_k,Q_j(v)-V_k)=0$ becomes $v\det(W_i,W_j)\dots=0$, which is $0=0$ when $\det(W_i,V_k-V_j)=0$ or linear in $u$. In all cases our decomposition does not divide by an unverified expression: on each certified open slab $(u_a,u_b)$ we prove root-freeness of $\gamma_k u+\delta_k$ itself. Where $\gamma_k u+\delta_k=0$ at isolated points $u_*$, those points are slab endpoints (finite set), hence measure zero.

**Definition D3 (Candidate curve list and certificate structure).** For fixed $(i,j)$, define the 11-element **candidate curve list**
$$\mathcal C_{ij}=[\,C_0,\,C_1,\,\phi_0,\,\phi_1,\dots,\phi_8\,],\qquad C_0(u)=0,\quad C_1(u)=1,$$
where $\phi_k$ are the rational functions of Lemma L6. The full partition certificate `certificates/visibility_certificate.json` (included in the bundle at `certificates/visibility_certificate.json`, SHA-256 `7beee4514f75e708910ca410e873c7802a41f0daaa418a189a52dab3442abd9b`) supplies, for each of the 81 ordered pairs $(i,j)$:
- for $i=j$: one cell with $u_a=0,u_b=1$, bounds `L` $=\text{const }0$, `R` $=\text{const }1$, label `chi` $=1$;
- for $i\ne j$: an `u_partition` list $0=u_0<u_1<\dots<u_m=1$ of exact rational numbers, and for each slab $(u_{r-1},u_r)$ a list of labeled regions, each with exact rational `ua`, `ub`, exact rational bound encodings `L` and `R` (`["const", c]` or `["curv", [alpha,beta,gamma,delta]]`), and `chi` $\in\{0,1\}$.

Across the 72 off-diagonal pairs the certificate contains **377 open slabs** and **794 labeled off-diagonal open regions**. Adding the 9 diagonal full-square open regions gives **803 labeled open regions** in total: **389 labeled `chi` $=1$** (380 off-diagonal plus 9 diagonal) and **414 labeled `chi` $=0$**. Every curve in `L`, `R` is a member of $\mathcal C_{ij}$ as a rational function (verified by exact polynomial cross-multiplication).

**Remark (How the candidate `u_partition` and cells were generated — and why the proof does not assume generator completeness).** Two independent pure-standard-library generators produce the decomposition inputs: `scripts/cells.py` produces the 389 visible integration cells `out/cells.json`, and `scripts/certify_decomposition.py` (which imports nothing from `scripts/`) produces the full 803-region `chi\in\{0,1\}` partition `certificates/visibility_certificate.json`. For each off-diagonal pair $(i,j)$ the generator collects a finite candidate critical set $U_{ij}\subset\mathbb Q\cap[0,1]$ containing $0,1$ and all rational solutions in $(0,1)$ of:
- **(a1)** $\det(P_i(u)-V_k,V_m-V_k)=0$ for $0\le k<m\le8$ with $\det(W_i,V_m-V_k)\ne0$: $u=-\det(V_i-V_k,V_m-V_k)/\det(W_i,V_m-V_k)$ — positions where $P_i(u)$ lies on the line through two vertices $V_k,V_m$ (in particular on any non-parallel edge line $L(e_m)$);
- **(a2)** coincidence $P_i(u)=V_k$ for vertices $V_k$ with $\det(W_i,V_k-V_i)=0$: $u=\frac{W_i\cdot(V_k-V_i)}{L_{2,i}}$, plus line-intersection positions $\det(V_i-V_m+uW_i,W_m)=0$ with $\det(W_i,W_m)\ne0$ giving $u=-\det(V_i-V_m,W_m)/\det(W_i,W_m)$ for all $m$;
- **(b)** poles of $\phi_k$: $u=-\delta_k/\gamma_k\in(0,1)$ when $\gamma_k\ne0$;
- **(c)** boundary-value crossings $\phi_k(u)=0$ (when $\alpha_k\ne0$, $u=-\beta_k/\alpha_k$) and $\phi_k(u)=1$ (when $\alpha_k-\gamma_k\ne0$, $u=-(\beta_k-\delta_k)/(\alpha_k-\gamma_k)$).
Sorting $U_{ij}=\{u_0<\dots<u_m\}$ gives candidate slabs $(u_{r-1},u_r)$. On each slab `cells.py` evaluates the 11 candidates at the exact rational midpoint $u_m=(u_a+u_b)/2$, sorts distinct values in $[0,1]$ as $0=v_0<\dots<v_s=1$, and tests `seg_in_poly` at interval midpoints $(u_m,(v_t+v_{t+1})/2)$, cross-checking that curves tied at $u_m$ also agree at $u_{m2}=(2u_a+u_b)/3$. **Crucially, none of these heuristic/sampled generator steps is assumed by Lemma L10:** L10 proves directly from exact root-freeness of denominators and cross-multiplied differences on each *open* slab that every pair of non-identical candidate curves never meets inside the slab, so their strict order and $[0,1]$-membership are constant on the whole slab and the listed intervals between consecutive curves cover $(0,1)$ up to finitely many curve graphs. Even if $U_{ij}$ had omitted some critical point, non-crossing on the certified slab would have failed verification. (The verifier additionally records `critical_u_completeness_checks = 447` as a separate cross-check, Section 5.2.)
**Lemma L7 (Exact root-freeness classifier — statement and proof of correctness).** For a polynomial $p(u)\in\mathbb Q[u]$ of degree at most $2$ and rational endpoints $a<b$, define `root_status`$(p,a,b)$ exactly as implemented in `verify_visibility_certificate.py`:
1. If $p$ is the zero polynomial: return `ZERO_IDENT`.
2. If $p=C\ne0$ is a nonzero constant: return `NO_ROOT`.
3. If $p(u)=Bu+C$ ($B\ne0$, linear): let $r=-C/B\in\mathbb Q$. Return `HAS_ROOT` if $a<r<b$, else `NO_ROOT`.
4. If $p(u)=Au^2+Bu+C$ ($A\ne0$, quadratic): let $D=B^2-4AC\in\mathbb Q$ be the discriminant.
   - If $D<0$: return `NO_ROOT`.
   - If $D=0$: let $r=-B/(2A)$; return `HAS_ROOT` if $a<r<b$, else `NO_ROOT`.
   - If $D>0$: for each $s\in\{+1,-1\}$ compute
     $$\sigma_a=\operatorname{sgn}(A)\cdot\operatorname{sign}(p_a+q_a\sqrt D),\qquad \sigma_b=\operatorname{sgn}(A)\cdot\operatorname{sign}(p_b+q_b\sqrt D),$$
     with $p_x=-B-2Ax$, $q_x=s$, using `sign_of_p_plus_q_sqrtD` below. If for some $s$ we have $\sigma_a=1$ and $\sigma_b=-1$, return `HAS_ROOT`. Otherwise return `NO_ROOT`.

Here `sign_of_p_plus_q_sqrtD`$(p,q,D)$ computes the exact sign of $p+q\sqrt D$ for rational $p,q$ and rational $D\ge0$ without floating point:
- If $D=0$: return $\operatorname{sgn}(p)$.
- Compute $r_n=\lfloor\sqrt{D_{\mathrm{num}}}\rfloor$ and $r_d=\lfloor\sqrt{D_{\mathrm{den}}}\rfloor$ by exact integer `math.isqrt` on the reduced numerator and denominator of $D$. If $r_n^2=D_{\mathrm{num}}$ and $r_d^2=D_{\mathrm{den}}$, then $\sqrt D=r_n/r_d\in\mathbb Q$: return $\operatorname{sgn}(p+q\,r_n/r_d)$ in exact `Fraction` arithmetic.
- Otherwise $D>0$ is not a rational square, so $\sqrt D$ is a positive irrational real number:
  - if $q=0$: return $\operatorname{sgn}(p)$; if $p=0$: return $\operatorname{sgn}(q)$;
  - if $\operatorname{sgn}(p)=\operatorname{sgn}(q)$: return $\operatorname{sgn}(p)$;
  - if $\operatorname{sgn}(p)\ne\operatorname{sgn}(q)$ (opposite signs, both nonzero): compare $p^2$ and $q^2D$ (exact positive rationals). Equality $p^2=q^2D$ would imply $\sqrt D=|p/q|\in\mathbb Q$, contradiction, so $p^2\ne q^2D$ strictly. If $p^2>q^2D$ return $\operatorname{sgn}(p)$; otherwise ($p^2<q^2D$) return $\operatorname{sgn}(q)$.

Then for every polynomial $p$ of degree $\le2$ and $a<b$:
- `root_status`$(p,a,b)=$ `ZERO_IDENT` $\iff p\equiv0$;
- `root_status`$(p,a,b)=$ `HAS_ROOT` $\iff p\not\equiv0\ \land\ \exists u\in(a,b): p(u)=0$;
- `root_status`$(p,a,b)=$ `NO_ROOT` $\iff \forall u\in(a,b): p(u)\ne0$.

The nonzero-polynomial condition in the `HAS_ROOT` characterization is essential: when $p\equiv0$, the implementation returns `ZERO_IDENT`, not `HAS_ROOT`.

*Proof.* Degrees $0$ and $1$ are elementary exact rational comparisons. For $A\ne0$, completing the square gives $p(u)=A\big((u+B/(2A))^2-D/(4A^2)\big)$. If $D<0$, $(u+B/(2A))^2-D/(4A^2)>0$ for all real $u$, so $p$ has no real roots. If $D=0$, $p(u)=A(u+B/(2A))^2$ has unique real root $r=-B/(2A)$, and $r\in(a,b)\iff a<r<b$. If $D>0$, the two real roots are $r_s=\frac{-B+s\sqrt D}{2A}$, $s\in\{+1,-1\}$. For rational $x$,
$$r_s-x=\frac{-B-2Ax+s\sqrt D}{2A},\qquad\text{so}\qquad \operatorname{sgn}(r_s-x)=\operatorname{sgn}(A)\cdot\operatorname{sgn}\!\big((-B-2Ax)+s\sqrt D\big).$$
Hence $\sigma_a=1$ and $\sigma_b=-1$ is equivalent to $r_s-a>0$ and $r_s-b<0$, i.e. $a<r_s<b$ strictly (roots at $u=a$ or $u=b$ give $\sigma=0$ and are correctly excluded because the interval is open). Correctness of `sign_of_p_plus_q_sqrtD` follows from: exact integer square test ($D_{\mathrm{num}},D_{\mathrm{den}}$ coprime implies $\sqrt D\in\mathbb Q$ iff both numerator and denominator are perfect integer squares — indeed if $D=(u/v)^2$ in lowest terms then $D_{\mathrm{num}}v^2=u^2D_{\mathrm{den}}$ with $\gcd(u,v)=1$ forces $v^2\mid D_{\mathrm{den}}$ and $u^2\mid D_{\mathrm{num}}$ by unique factorization, hence $u^2=D_{\mathrm{num}},v^2=D_{\mathrm{den}}$); and for irrational $\sqrt D>0$, $q\sqrt D$ has the sign of $q$ and absolute value $|q|\sqrt D$, so $p+q\sqrt D$ has sign $\operatorname{sgn}(p)$ when $p,q$ have equal signs, and when $p,q$ have opposite signs the term of larger absolute value wins: $|p|>|q|\sqrt D\iff p^2>q^2D$ (both sides nonnegative) and equality $p^2=q^2D$ is impossible by irrationality. Zero floating-point operations occur anywhere. $\blacksquare$

*(Software cross-check, separate from the proof: `root_status` was also tested on 20,000 random integer-coefficient linear/quadratic polynomials with rational intervals including endpoints at exact roots against SymPy `real_roots`, with 0 mismatches. The verifier itself imports only `json`, `time`, `fractions.Fraction`, `math.isqrt`, `pathlib`, `sys`.)*

**Lemma L8 (Segment-Visibility Constancy Lemma on open curve-free regions).** Let $R\subset\mathbb R^2$ be a non-empty open connected set of parameter pairs $(u,v)$ with $u\in(u_a,u_b)$, and write $P=P_i(u)$, $Q=Q_j(v)$. Assume that for all $(u,v)\in R$:

- **(H0)** $0<v<1$ (so $Q(v)$ lies in the relative interior of closed edge segment $e_j$);
- **(H2)** no polygon vertex $V_k$ ($k=0,\dots,8$) lies on the line $\ell(u,v)$ through $P$ and $Q$: $\det\big(P(u)-V_k,\,Q(v)-V_k\big)\ne0$;
- **(H3)** $P(u)$ lies on no non-$i$ edge line: $\det\big(V_m-P(u),\,W_m\big)\ne0$ for every $m\in\{0,\dots,8\}\setminus\{i\}$ (i.e., $P(u)\notin L(e_m)$).

Assume also polygon simplicity in the exact sense of Lemma L1 (non-adjacent closed edge segments are disjoint; adjacent closed edge segments intersect only at their single shared vertex). Then the visibility indicator $\chi_{ij}(u,v)=\mathbf 1_{[P(u),Q(v)]\subset\mathcal P}$ is **constant on all of $R$**.

*(Verifier counter naming note: in `verify_visibility_certificate.py` the counter `h1_hypothesis_checks` verifies $P(u)\notin L(e_j)$, hence $P(u)\ne Q(v)$ — implied here by (H3) at $m=j\ne i$ — and `h3a_hypothesis_checks` verifies condition (H3) above. Only (H0), (H2), and (H3) are used in the proof below.)*

*Proof.* We proceed in five rigorous steps.

*Step 0 (Immediate nondegeneracies on $R$).* Taking $m=j\ne i$ in (H3) gives $P(u)\notin L(e_j)$, while $Q(v)\in L(e_j)$, so $P(u)\ne Q(v)$ for all $(u,v)\in R$. Hence segment $PQ$ has positive length, and $X(s)=P+s(Q-P)$ is a bijection from $\mathbb R$ onto $\ell(u,v)$, with $s=0$ at $P$ and $s=1$ at $Q$. Also $P(u)\in e_i\subset\mathcal P$ and $Q(v)\in e_j\subset\mathcal P$, so both endpoints belong to closed $\mathcal P$. Since $Q(v)$ lies in the relative interior of $e_j$ ($0<v<1$ by H0) and closed edges of a simple polygon meet only at shared endpoints, $Q(v)\notin e_m$ for every $m\ne j$. By (H3), $P(u)\notin L(e_m)\supset e_m$ for every $m\ne i$ as well, so $P(u)$ lies on no closed edge $e_m$ with $m\ne i$.

*Step 1 (Characterization of interior boundary intersections and clopen sets $S_m$).* For each edge index $m\in\{0,\dots,8\}$ define
$$S_m=\big\{(u,v)\in R:\; \exists s\in(0,1)\text{ such that }X(s)=P(u)+s(Q(v)-P(u))\in e_m\big\}.$$
Note that if $(u,v)\in S_m$, the witnessing point $X(s)$ lies on segment $PQ$ with $s\in(0,1)$ and on $e_m$. By (H2), $X(s)$ is **not** any vertex $V_k$ (in particular not $V_m$ or $V_{m+1}$). Hence $X(s)$ lies in the **relative interior** of $e_m$. Moreover $X(s)$ cannot lie on any other closed edge $e_{m'}\ne e_m$: two distinct closed edges of a simple polygon intersect at most at a shared vertex. Therefore for every $(u,v)\in S_m$ there is a **unique** parameter $s\in(0,1)$ and unique edge index $m$ with $X(s)$ in relative interior of $e_m$.

Now compute $S_m$ analytically. The line $L(e_m)=\{V_m+rW_m:r\in\mathbb R\}$ has direction $W_m\ne0$. Intersecting $X(s)=P+s(Q-P)$ with $V_m+rW_m$ gives the vector equation $s(Q-P)-rW_m=V_m-P$. Taking determinants with $W_m$ gives $s\det(Q-P,W_m)=\det(V_m-P,W_m)$. Taking determinants on the left with $Q-P$ gives $-r\det(Q-P,W_m)=\det(Q-P,V_m-P)=-\det(V_m-P,Q-P)$, i.e. $r\det(Q-P,W_m)=\det(V_m-P,Q-P)$. Thus, with
$$D_m(u,v)=\det\big(Q(v)-P(u),\,W_m\big),$$
wherever $D_m(u,v)\ne0$ the unique solution is
$$s_m(u,v)=\frac{\det\big(V_m-P(u),\,W_m\big)}{D_m(u,v)},\qquad r_m(u,v)=\frac{\det\big(V_m-P(u),\,Q(v)-P(u)\big)}{D_m(u,v)}.$$
Wherever $D_m(u,v)\ne0$, $(s,r)=(s_m,r_m)$ is the unique solution. Conversely, whenever $(s_m(u,v),r_m(u,v))\in(0,1)^2$ (which implicitly requires $D_m\ne0$), setting $s=s_m$ and $r=r_m$ satisfies $P+s(Q-P)=V_m+rW_m\in e_m$ with $s\in(0,1)$. Hence on $R$:
$$S_m=\{(u,v)\in R:\; D_m(u,v)\ne0,\; (s_m(u,v),r_m(u,v))\in(0,1)^2\}.$$

**Openness:** $D_m$ is a polynomial in $(u,v)$ (since $P,Q$ are affine in $u,v$), hence continuous; $s_m,r_m$ are continuous on $\{D_m\ne0\}$. Thus $S_m=\{(u,v)\in R:D_m\ne0\}\cap\{(u,v):(s_m,r_m)\in(0,1)^2\}$ is open in $R$.

**Closedness in $R$ for every $m$:** Let $(u_n,v_n)\in S_m$ converge to $(u^*,v^*)\in R$. For each $n$ pick $s_n\in(0,1)$ with $X_n=P(u_n)+s_n(Q(v_n)-P(u_n))\in e_m$. The bounded sequence $(s_n)$ in $(0,1)$ has a subsequence $s_{n_k}\to s^*\in[0,1]$ by Bolzano–Weierstrass. Along this subsequence $X_{n_k}\to X^*:=P(u^*)+s^*(Q(v^*)-P(u^*))$ by continuity of $P$ and $Q$. Since $X_{n_k}\in e_m$ and closed segment $e_m$ is compact (closed in $\mathbb R^2$), $X^*\in e_m$. Now:
- By (H2) applied at $(u^*,v^*)\in R$, $X^*$ is not vertex $V_m$ or $V_{(m+1)\bmod9}$ (both lie on $\ell(u^*,v^*)$ if $X^*$ equaled one, since $X^*\in\ell(u^*,v^*)$). Because $X^*\in e_m$ and is not an endpoint of $e_m$, $X^*$ lies in the relative interior of $e_m$, so its unique edge parameter satisfies $r^*\in(0,1)$ (where $X^*=V_m+r^*W_m$).
- Suppose $s^*=0$: then $X^*=P(u^*)\in e_m\subset L(e_m)$, contradicting (H3) if $m\ne i$. If $m=i$: $P(u^*)\in e_i$ is automatic ($s=0$ is $P$ itself), so we rule out $S_i$ directly instead: for $m=i$, if $(u,v)\in S_i$ then segment $PQ$ has a point $X(s)$ with $s\in(0,1)$ lying on $e_i$ while $P=X(0)\in e_i$. Two distinct points $X(0)\ne X(s)$ of line $\ell(u,v)$ lie on line $L(e_i)$, forcing $\ell(u,v)=L(e_i)$, which puts vertex $V_i$ on $\ell(u,v)$ — contradicting (H2)! Hence **$S_i=\emptyset$** (and in particular $S_i$ is closed in $R$). Similarly for $m=j$: if $(u,v)\in S_j$ then $X(s)\in e_j$ for some $s\in(0,1)$ while $Q=X(1)\in e_j$ with $X(s)\ne Q$ (since $s\ne1$), so $\ell(u,v)=L(e_j)$, putting vertex $V_j$ on $\ell(u,v)$, contradicting (H2). Hence **$S_j=\emptyset$**.
- For $m\ne i,j$: $s^*\ne0$ by (H3) as above. Also $s^*\ne1$: if $s^*=1$ then $X^*=Q(v^*)\in e_m$ with $m\ne j$ and $v^*\in(0,1)$ (by H0 on $R$), contradicting Step 0's consequence $Q(v)\notin e_m$ for all $m\ne j$, $v\in(0,1)$. Hence $s^*\in(0,1)$.
Finally, $X^*$ lies on both line $\ell(u^*,v^*)$ and line $L(e_m)$. These two lines cannot be parallel: if parallel and sharing $X^*$ they would coincide ($\ell(u^*,v^*)=L(e_m)$), putting endpoint $V_m$ on $\ell(u^*,v^*)$ contrary to (H2). Thus $D_m(u^*,v^*)=\det(Q(v^*)-P(u^*),W_m)\ne0$, so $s_m,r_m$ are continuous at $(u^*,v^*)$ and $(s_m(u^*,v^*),r_m(u^*,v^*))=(s^*,r^*)\in(0,1)^2$. Hence $(u^*,v^*)\in S_m$. This proves $S_m$ is closed in $R$ for every $m\in\{0,\dots,8\}$.

Since $R$ is **connected** and $S_m$ is clopen in $R$, either $S_m=\emptyset$ or $S_m=R$. We have shown $S_i=S_j=\emptyset$. Define the fixed finite index set
$$M_0=\{m\in\{0,\dots,8\}: S_m=R\}\subseteq\{0,\dots,8\}\setminus\{i,j\},$$
independent of $(u,v)\in R$.

*Step 2 (The interior boundary-intersection parameters vary continuously and never merge).* For any $(u,v)\in R$, define $\Sigma(u,v)=\{s\in(0,1):X(s)\in\partial\mathcal P\}$. By Step 1, a point $X(s)$ with $s\in(0,1)$ lies in $\partial\mathcal P=\bigcup_m e_m$ if and only if $(u,v)\in S_m$ for some $m$, and for such $m$, $s=s_m(u,v)$. Because $S_m=R$ exactly for $m\in M_0$, we obtain the exact equality
$$\Sigma(u,v)=\{s_m(u,v):m\in M_0\}\qquad\text{for every }(u,v)\in R.$$
For $m\in M_0$, $D_m(u,v)\ne0$ everywhere on $R$ (since $(s_m,r_m)\in(0,1)^2$ on $S_m=R$), so each $s_m$ is a continuous real-valued function on $R$ with values in $(0,1)$. For two distinct indices $m\ne m'$ in $M_0$, $s_m(u,v)$ never equals $s_{m'}(u,v)$ on $R$: equality would mean $X(s_m)$ lies in the relative interiors of both $e_m$ and $e_{m'}$, impossible by polygon simplicity. By continuity of $s_m-s_{m'}$ on connected $R$ and the Intermediate Value Theorem, $s_m-s_{m'}$ has constant nonzero sign on $R$. Hence there is a fixed permutation $(m_1,\dots,m_K)$ of $M_0$ (with $K=|M_0|$) and continuous functions $0<s_{(1)}(u,v)<\dots<s_{(K)}(u,v)<1$ on $R$ giving the strictly ordered elements of $\Sigma(u,v)$.

*Step 3 (Midpoint visibility in each gap is constant on $R$).* Set $s_{(0)}\equiv0$ and $s_{(K+1)}\equiv1$, and for $j=0,\dots,K$ define continuous functions
$$\sigma_j(u,v)=\frac{s_{(j)}(u,v)+s_{(j+1)}(u,v)}{2},\qquad Y_j(u,v)=P(u)+\sigma_j(u,v)\big(Q(v)-P(u)\big)$$
on $R$. Then $0<\sigma_j(u,v)<1$ and $\sigma_j(u,v)\notin\Sigma(u,v)$ (it lies strictly between consecutive members of $\Sigma\cup\{0,1\}$). We claim $Y_j(u,v)\notin\partial\mathcal P$:
- $Y_j\ne P,Q$ since $0<\sigma_j<1$;
- if $Y_j$ lay on an edge $e_m$, since $Y_j$ is not a vertex (by H2, vertices do not lie on line $\ell(u,v)$ at all!) $Y_j$ would lie in the relative interior of $e_m$ with parameter $s=\sigma_j\in(0,1)$, so $\sigma_j\in\Sigma(u,v)$, contradiction.
Hence $Y_j$ maps connected $R$ continuously into $\mathbb R^2\setminus\partial\mathcal P=\operatorname{int}(\mathcal P)\sqcup\big(\mathbb R^2\setminus\mathcal P\big)$, a disjoint union of two open sets (interior and exterior of the Jordan curve $C=\partial\mathcal P$). The preimages $Y_j^{-1}(\operatorname{int}(\mathcal P))$ and $Y_j^{-1}(\mathbb R^2\setminus\mathcal P)$ are open, disjoint, and cover connected $R$, so one is empty and the other is all of $R$. Therefore the boolean value $\mathbf 1_{Y_j(u,v)\in\mathcal P}$ is **constant on $R$** for each fixed $j$.

*Step 4 (Reduction of segment containment to gap midpoints).* The open segment $(P,Q)=\{X(\sigma):0<\sigma<1\}$ is partitioned into the points $X(\sigma)$ for $\sigma\in\Sigma(u,v)$ (each lying on $\partial\mathcal P\subset\mathcal P$) and the $K+1$ open subsegments $\Gamma_j=\{X(\sigma):\sigma\in(s_{(j)},s_{(j+1)})\}$. Each $\Gamma_j$ is connected and disjoint from $\partial\mathcal P$ (no parameter in $(s_{(j)},s_{(j+1)})$ belongs to $\Sigma\cup\{0,1\}$, and endpoints $P,Q$ are excluded from open subsegments), so $\Gamma_j\subset\mathbb R^2\setminus\partial\mathcal P$. By connectedness (or continuity of $Y$ along the subsegment), either $\Gamma_j\subset\operatorname{int}(\mathcal P)\subset\mathcal P$ or $\Gamma_j\subset\mathbb R^2\setminus\mathcal P$. The first case occurs iff $Y_j\in\mathcal P$. Combining with $P,Q\in\mathcal P$ and $X(\Sigma)\subset\partial\mathcal P\subset\mathcal P$:
$$[P,Q]\subset\mathcal P \quad\Longleftrightarrow\quad \forall j\in\{0,\dots,K\}:\; Y_j(u,v)\in\mathcal P.$$
The right-hand side is a finite conjunction of conditions each constant on connected $R$, hence $\chi_{ij}(u,v)=\mathbf 1_{[P,Q]\subset\mathcal P}$ is constant on $R$. $\blacksquare$

**Lemma L9 (Exact rational segment-in-polygon decision `seg_in_poly` — soundness and completeness).** The procedure `seg_in_poly(p, q)` in `verify_visibility_certificate.py` (identical to `scripts/poly_exact.py`, pure `fractions.Fraction` arithmetic) returns `True` **if and only if** the closed segment $[p,q]$ is contained in the closed polygon $\mathcal P=\operatorname{int}(\mathcal P)\cup\partial\mathcal P$, for **every** pair of rational points $p,q\in\mathbb Q^2$.

*Proof.* First consider the helper `point_in_closed_poly(pt)`:
- If `pt` lies on any closed edge segment (`on_seg` checks exact $\det(b-a,pt-a)=0$ and exact coordinate bounding box $\min\le\cdot\le\max$, which together are equivalent to $pt\in e_k$), it returns `True`. Correct, since $e_k\subset\mathcal P$.
- Otherwise `pt` is not on any edge of $C=\partial\mathcal P$. By the Jordan Curve Theorem, `pt` lies in exactly one of the two connected components of $\mathbb R^2\setminus C$: $\operatorname{int}(\mathcal P)$ or $\mathbb R^2\setminus\mathcal P$. The horizontal ray $\rho=\{(x,p_y):x>p_x\}$ from `pt` to $+\infty$ crosses $C$ transversely except possibly at vertices. The half-open counting rule `(y1 > py) != (y2 > py)` selects precisely those edges $e_k=(V_k,V_{k+1})$ having one endpoint strictly above $y=p_y$ and the other at or below $y=p_y$. For each such edge, $y_2\ne y_1$, so the intersection with the horizontal line $y=p_y$ is the unique point with exact rational abscissa $x_i=x_1+(p_y-y_1)(x_2-x_1)/(y_2-y_1)$; requiring $x_i>p_x$ counts intersections strictly to the right of `pt`. At a vertex $V_k$ of height $p_y$: if both neighbors of $V_k$ are at or below $p_y$, neither incident edge satisfies `(y1 > py) != (y2 > py)` (a tangency, contributing $0$, correct); if one neighbor is strictly above and one is at or below $p_y$, exactly one incident edge satisfies the strict-above/at-or-below condition (a monotone pass-through, contributing $1$, correct). Hence `cnt` equals the exact parity of transverse crossings of ray $\rho$ with $C$, which by the Jordan Curve Theorem (connecting `pt` by $\rho$ to a point far away in the unbounded exterior) is odd iff `pt` lies in $\operatorname{int}(\mathcal P)$. This is the classical ray-casting parity theorem for simple polygons. So `point_in_closed_poly` is exact for every rational `pt`.

Now for `seg_in_poly(p, q)` with $p\ne q$ (the case $p=q$ reduces to `[p,q]={p}` decided by `point_in_closed_poly(p)`): write $X(s)=p+s(q-p)$ for $s\in\mathbb R$, a bijection onto line $\ell=\operatorname{line}(pq)$, and let $(dx,dy)=(q_x-p_x,q_y-p_y)\ne(0,0)$. The code builds a finite set `svals` of exact rationals initially containing $0$ and $1$, plus:
- for each edge $e_k$ with $\det((dx,dy),W_k)=den\ne0$: the unique intersection parameter $s=\det(A-p,W_k)/den$ of line $\ell$ with line $L(e_k)$, and $r=(s\,dy-(a_y-p_y))/w_y$ if $w_y\ne0$ else $(s\,dx-(a_x-p_x))/w_x$. These $r$ formulas solve the edge-parameter equation $X(s)=a+rW_k$ exactly: in the first case ($w_y\ne0$) the $y$-component gives $p_y+s\,dy=a_y+r\,w_y\iff r=(s\,dy-(a_y-p_y))/w_y$; in the second case ($w_y=0$), $den=dx\,w_y-dy\,w_x=-dy\,w_x\ne0$ forces $w_x\ne0$ and $dy\ne0$, and $s=\det(A-p,W_k)/den=\big((a_x-p_x)w_y-(a_y-p_y)w_x\big)/(-dy\,w_x)=(a_y-p_y)/dy$, so the $y$-equation $p_y+s\,dy=a_y=a_y+r\cdot0$ holds automatically while the $x$-equation $p_x+s\,dx=a_x+r\,w_x$ gives $r=(s\,dx-(a_x-p_x))/w_x$. Thus $X(s)=a+rW_k$ holds identically for this $s,r$, and Hence $s$ added to `svals` when $0\le s\le1$ and $0\le r\le1$ is **exactly** the set of parameters $s\in[0,1]$ for which $X(s)\in[p,q]\cap e_k$ on a non-collinear edge line;
- for each edge $e_k$ with $den=0$ and $\det(A-p,(dx,dy))=0$ (collinear lines): the parameters $s\in(0,1)$ of edge endpoints $A$ and $B$ along $p+s(q-p)$ (computed as $s=(x_{pt}-p_x)/dx$ if $dx\ne0$ else $(y_{pt}-p_y)/dy$, exact since the point is collinear).

Let $0=s_0<s_1<\dots<s_M=1$ be the sorted distinct elements of `svals`. **Key claim (no unrecorded boundary endpoints inside gaps):** for every $k\in\{1,\dots,M\}$, the open interval $I_k=(s_{k-1},s_k)$ contains **no endpoint of any overlap subsegment $[p,q]\cap e_m$** other than possibly $p$ or $q$ themselves (and $0,1$ are already endpoints of $I_1,I_M$). More precisely, every $\sigma\in(0,1)$ for which $X(\sigma)$ is an endpoint of the closed overlap segment $O_m:=[p,q]\cap e_m$ for some edge $e_m$ belongs to `svals` (hence equals some $s_j$). *Proof of key claim:* fix an edge $e_m$; since $O_m$ is the intersection of two closed segments it is a closed (possibly degenerate) subinterval of $[p,q]$, parameterized by a closed interval $[\alpha,\beta]\subseteq[0,1]$ with $O_m=\{X(\sigma):\sigma\in[\alpha,\beta]\}$.
- If $e_m$'s line is not collinear with $\ell$: lines $\ell$ and $L(e_m)$ meet in at most one point, so $O_m$ is either empty or a single point $\{X(\sigma_*)\}$. If $\sigma_*\in(0,1)$, then $X(\sigma_*)\in e_m$ gives $s=\sigma_*\in[0,1]$, $r\in[0,1]$ in the non-parallel branch, so $\sigma_*$ was appended to `svals`.
- If $e_m$'s line is collinear with $\ell$: $O_m$ is the intersection of $[0,1]$ with the parameter interval of $e_m$, i.e. $[\alpha,\beta]=[0,1]\cap[s_A,s_B]$ (or $[s_B,s_A]$), where $s_A,s_B$ are the segment parameters of endpoints $A,B$. Every $\sigma\in\{\alpha,\beta\}$ with $\sigma\in(0,1)$ is strictly between $0$ and $1$, hence cannot equal $0$ or $1$, so it must come from the interval $[s_A,s_B]$ endpoint ($\sigma=s_A$ or $\sigma=s_B$). Since $\sigma\in(0,1)$, the collinear branch appended $\sigma$ to `svals`.

This proves the key claim: no endpoint of any $[\alpha,\beta]$ (as a subset of $[0,1]$) lies strictly inside any open gap $I_k=(s_{k-1},s_k)$, because such an endpoint would belong to `(0,1) ∩ svals` and hence be one of the $s_j$.

Now fix one gap $I_k=(s_{k-1},s_k)$ and consider the set $J=\{\sigma\in I_k: X(\sigma)\in\partial\mathcal P\}$. $J$ is closed in $I_k$ (preimage of closed $\partial\mathcal P$ under continuous $\sigma\mapsto X(\sigma)$). We show $J$ is also **open in $I_k$**. Let $\sigma_1\in J$. Then $X(\sigma_1)\in e_m$ for some edge $e_m$, so $\sigma_1\in[\alpha,\beta]$ where $O_m=\{X(\sigma):\sigma\in[\alpha,\beta]\}$. Because $I_k=(s_{k-1},s_k)$ contains no endpoint of $[\alpha,\beta]$ in $(0,1)$ and $\alpha,\beta\in[0,1]$, the connected interval $I_k$ cannot straddle an endpoint of $[\alpha,\beta]$ without containing that endpoint (for if $\alpha\in I_k$ then $\alpha\in(0,1)\cap[\alpha,\beta]$, contradiction; hence either $\alpha\le s_{k-1}$ or $\alpha\ge s_k$; likewise $\beta\le s_{k-1}$ or $\beta\ge s_k$). Since $\sigma_1\in I_k\cap[\alpha,\beta]\ne\emptyset$, we must have $\alpha\le s_{k-1}$ and $\beta\ge s_k$, i.e. $[s_{k-1},s_k]\subseteq[\alpha,\beta]$. Hence $X(\sigma)\in e_m$ for **all** $\sigma\in\bar I_k=[s_{k-1},s_k]$, which means $J=I_k$. Thus $J$ is open in $I_k$.

Because $I_k$ is a non-empty open interval (hence connected) and $J\subseteq I_k$ is both open and closed in $I_k$, either $J=\emptyset$ or $J=I_k$. Therefore for each $k=1,\dots,M$, the open subsegment $\Gamma_k=\{X(\sigma):\sigma\in I_k\}$ satisfies **exactly one** of:
- (Type I) $J=\emptyset$: $\Gamma_k\cap\partial\mathcal P=\emptyset$, so $\Gamma_k$ is a connected subset of $\mathbb R^2\setminus\partial\mathcal P=\operatorname{int}(\mathcal P)\sqcup(\mathbb R^2\setminus\mathcal P)$. Either $\Gamma_k\subset\operatorname{int}(\mathcal P)$ or $\Gamma_k\subset\mathbb R^2\setminus\mathcal P$. In either case, for the midpoint $\sigma_m=(s_{k-1}+s_k)/2\in I_k$, `point_in_closed_poly(X(\sigma_m))` returns `True` $\iff X(\sigma_m)\in\operatorname{int}(\mathcal P)\iff \Gamma_k\subset\mathcal P$ (noting $\Gamma_k\cap\partial\mathcal P=\emptyset$).
- (Type II) $J=I_k$: for all $\sigma\in I_k$, $X(\sigma)\in\partial\mathcal P$, and in fact we showed $X(\sigma)\in e_m$ for a single edge $e_m$ independent of $\sigma\in I_k$ (fix one $\sigma_0\in I_k$ and its $e_m$: above applied to $\sigma_0$ gives $X(\sigma)\in e_m$ for all $\sigma\in I_k$). Hence $\Gamma_k\subset e_m\subset\mathcal P$ and `point_in_closed_poly(X(\sigma_m))` returns `True` via `on_seg`. So again `True` $\iff\Gamma_k\subset\mathcal P$.

Now write $[p,q]=\{p\}\cup\{q\}\cup\bigcup_{k=1}^M\{X(s_k):k=1,\dots,M-1\}\cup\bigcup_{k=1}^M\Gamma_k$. Every interior partition point $X(s_k)$ ($k=1,\dots,M-1$) lies in $\partial\mathcal P\subset\mathcal P$: either $s_k$ came from an edge intersection with $X(s_k)\in e_m$, or from a collinear endpoint $s_A/s_B\in(0,1)$ with $X(s_k)=A$ or $B$. So:
- If $p\in\mathcal P$ and $q\in\mathcal P$: $[p,q]\subset\mathcal P\iff$ for every $k$, $\Gamma_k\subset\mathcal P\iff$ all midpoint `point_in_closed_poly` tests return `True` $\iff$ `seg_in_poly(p,q)` returns `True`.
- If $p\notin\mathcal P$: since $\mathcal P$ is closed, $\mathbb R^2\setminus\mathcal P$ is open and contains $p=X(0)$, so there exists $\delta>0$ with $X(\sigma)\notin\mathcal P$ for all $\sigma\in[0,\delta)$. Hence $\Gamma_1\not\subset\mathcal P$ (points of $I_1=(0,s_1)$ arbitrarily close to $0$ map outside $\mathcal P$). By our proved dichotomy, either $J=I_1$ (giving $\Gamma_1\subset\partial\mathcal P\subset\mathcal P$, contradiction) or $J=\emptyset$ ($\Gamma_1\cap\partial\mathcal P=\emptyset$). In the case $J=\emptyset$, connected $\Gamma_1$ lies in the disjoint union $\operatorname{int}(\mathcal P)\sqcup(\mathbb R^2\setminus\mathcal P)$; since $\Gamma_1\not\subset\mathcal P=\operatorname{int}(\mathcal P)\cup\partial\mathcal P$ and $\Gamma_1\cap\partial\mathcal P=\emptyset$, we must have $\Gamma_1\subset\mathbb R^2\setminus\mathcal P$. Therefore the midpoint $X(\sigma_{m,1})$ lies outside $\mathcal P$, `point_in_closed_poly` returns `False`, and `seg_in_poly` returns `False` — matching $[p,q]\not\subset\mathcal P$.
- Symmetrically if $q\notin\mathcal P$: the last midpoint test returns `False` and `seg_in_poly` returns `False`.

Hence in all cases `seg_in_poly(p,q)` is `True` $\iff [p,q]\subset\mathcal P$. Every operation used only exact rational arithmetic (`Fraction` comparisons, arithmetic, sorting). $\blacksquare$

**Lemma L10 (Exhaustive and pairwise disjoint classification of the visibility event — certificate theorem).** Let `geometry_certificate.json` and `visibility_certificate.json` pass their respective pure-stdlib verifiers (`verify_geometry_certificate.py` and `verify_visibility_certificate.py`, both PASS; outputs in Section 5). Then for every ordered pair $(i,j)\in\{0,\dots,8\}^2$:

1. **Openness, non-emptiness, and pairwise disjointness:** the labeled regions $R_c=\{(u,v):u_{c,a}<u<u_{c,b},\,L_c(u)<v<R_c(u)\}$ listed in the certificate for pair $(i,j)$ are non-empty open connected subsets of $(0,1)^2$, and are pairwise disjoint (their closures meet only on shared boundary curves/segments).
2. **Exhaustiveness up to a measure-zero boundary set:** the union $U_{ij}^{\mathrm{cert}}=\bigcup_c R_c$ satisfies
   $$[0,1]^2\setminus U_{ij}^{\mathrm{cert}}\subseteq B_{ij},$$
   where $B_{ij}$ is a finite union of vertical segments $\{u=u_r\}\times[0,1]$ at rational partition points $u_r$, horizontal lines $v=0$ and $v=1$, and finitely many curve graphs $\{(u,F(u)):u\in(u_a,u_b)\}$ of rational functions $F$ with no pole on $(u_a,u_b)$. Consequently $B_{ij}$ has 2D Lebesgue measure zero: $m_2(B_{ij})=0$.
3. **Exact label correctness on every open region:** on each open region $R_c$ with label `chi` $=1$ we have $\chi_{ij}(u,v)=1$ for **every** $(u,v)\in R_c$, and on each $R_c$ with label `chi` $=0$ we have $\chi_{ij}(u,v)=0$ for **every** $(u,v)\in R_c$.
4. **Almost-everywhere indicator identity and exact integral reduction:** consequently
   $$\chi_{ij}(u,v)=\sum_{c:\,\text{label}=1}\mathbf 1_{R_c}(u,v)\qquad\text{for Lebesgue-almost every }(u,v)\in[0,1]^2,$$
   and therefore (using integrability from Lemma L4 and Fubini–Tonelli)
   $$I_{0,ij}=\sum_{c:\,\text{label}=1}\int_{u_a}^{u_b}\big(R_c(u)-L_c(u)\big)\,du,\qquad I_{1,ij}=\sum_{c:\,\text{label}=1}\int_{u_a}^{u_b}\int_{L_c(u)}^{R_c(u)}\ln|P_i(u)-Q_j(v)|\,dv\,du.$$
   Both formulas are exact equalities of real numbers, not approximations.
5. **1-to-1 identity with exact-integration input:** the 389 regions labeled `chi` $=1$ are identical (1-to-1 matched `(ua, ub)` and identical rational functions `L(u), R(u)` under exact polynomial cross-multiplication) to the 389 integration cells in `out/cells.json` (`scripts/check_certificate_matches_cells.py` proves this and passed in clean reproduction; its output is in Section 5).

*Proof.* We trace every check performed by `verify_visibility_certificate.py` and prove why it implies each conclusion.

*Step A (Diagonal pairs $i=j$).* The verifier asserts `diagonal is True`, exactly one cell with `ua == 0`, `ub == 1`, `chi == 1`, `L` equal as rational function to `CONST0` ($0$), `R` equal to `CONST1` ($1$), and `seg_in_poly(P_i(1/2), Q_i(1/2))` True. By Lemma L5, $\chi_{ii}(u,v)=1$ on all of $[0,1]^2$, and $\int_0^1(R-L)du=1$. The single open region $(0,1)^2$ is open connected and $[0,1]^2\setminus(0,1)^2$ is the boundary of the unit square (4 line segments, measure $0$).

*Step B (Slab partition, root-freeness, non-crossing, and exact interval cover on off-diagonal pairs $i\ne j$).* For each of the 72 off-diagonal pairs the verifier checks:
- `us = [Fraction(x) for x in entry['u_partition']]` satisfies `us[0] == 0`, `us[-1] == 1`, and `us[k] < us[k+1]` for all consecutive indices. Hence the open slabs $(u_a,u_b)=(u_{r-1},u_r)$ are pairwise disjoint non-empty open intervals covering $(0,1)\setminus\{u_0,\dots,u_m\}$.
- `len(by_slab) == len(us) - 1` and `(ua, ub) in by_slab` for every partition slab, where `by_slab` groups the certificate cells by exact `Fraction` `(F(c['ua']), F(c['ub']))`. Together with `len(cc) == len(expected)` and bijective `used` matching per slab, this proves the certificate cells on pair $(i,j)$ are partitioned into groups whose `(ua, ub)` intervals are **exactly** the open slabs $(u_{r-1},u_r)$ (no extra slabs, no missing slabs, no overlapping slabs).
- **Candidate finiteness on open slabs:** `cands` is the exact 11-element list `[CONST0, CONST1, phi_0, ..., phi_8]` with `phi_k` computed by the exact integer formulas of Lemma L6. For each `rc` in `cands`, `root_status(den_p(rc), ua, ub)` is asserted to equal `'NO_ROOT'`. By Lemma L7 this proves $\gamma_k u+\delta_k\ne0$ for every $u\in(u_a,u_b)$ (and denominator $1\ne0$ for constants). Hence every candidate curve is continuous and real-valued on the whole open interval $(u_a,u_b)$.
- **Pairwise non-crossing:** for every pair $0\le a_c<b_c\le10$ of the $\binom{11}{2}=55$ candidate pairs, `dn = diff_num_p(f, g)` is computed as the exact polynomial $N_f(u)D_g(u)-N_g(u)D_f(u)$ (degree $\le2$ since numerators and denominators are linear or constant). `root_status(dn, ua, ub)` is asserted either `'ZERO_IDENT'` (counted in `curve_pairs_identical_detected`) or `'NO_ROOT'`. If `'ZERO_IDENT'`, $N_fD_g-N_gD_f\equiv0$, and since denominators $D_f,D_g$ are nonzero on $(u_a,u_b)$, $f(u)=N_f/D_f=N_g/D_g=g(u)$ for all $u\in(u_a,u_b)$: $f$ and $g$ are the **same function** on the slab. Otherwise `'NO_ROOT'` (by Lemma L7) proves $N_f(u)D_g(u)-N_g(u)D_f(u)\ne0$ for all $u\in(u_a,u_b)$, and dividing by $D_f(u)D_g(u)\ne0$ proves $f(u)\ne g(u)$ for all $u\in(u_a,u_b)$. Across the 377 slabs there were 19,505 non-identical pairwise root-freeness checks passed plus all identical-function detections (exact numbers reported in Section 5.2).

*Step C (Consequence: exact ordered interval cover of $v\in(0,1)$ on each slab).* By Step B, on open connected interval $(u_a,u_b)$ the set of candidate functions $\mathcal F=\{f_1,\dots,f_r\}$ (distinct rational functions among `cands`) satisfies: each $f_t$ is continuous on $(u_a,u_b)$; distinct $f_t,f_{t'}$ never take equal values on $(u_a,u_b)$. By the Intermediate Value Theorem applied to continuous nonvanishing $f_t-f_{t'}$, their difference has **constant strict sign** on $(u_a,u_b)$. In particular, comparing each $f_t$ against constant functions $0$ and $1$ (which are themselves in `cands`), $f_t(u)-0$ and $f_t(u)-1$ either vanish identically on $(u_a,u_b)$ (meaning $f_t\equiv0$ or $f_t\equiv1$) or never vanish and have constant sign. Hence the subset of distinct candidate functions whose values lie in $[0,1]$ is **constant over all $u\in(u_a,u_b)$**, and their strict ordering on the real line is **constant over all $u\in(u_a,u_b)$**.

The verifier evaluates all 11 candidate curves at the rational midpoint $u_m=(u_a+u_b)/2\in(u_a,u_b)$ (safe: denominators proven nonzero on $(u_a,u_b)$, checked by `assert d != 0` in `eval_r`), groups those with $0\le v\le1$ by exact rational value, sorts the distinct values into $0=v_0<v_1<\dots<v_s=1$ (asserting `vals[0] == 0` and `vals[-1] == 1` — guaranteed since `CONST0` and `CONST1` are always in range and distinct), and picks a representative curve $F_t$ for each $v_t$ via `pick_representative` (which picks a constant representative `n1==0, d1==0` if one exists in the group — in particular `CONST0` for $v_0=0$ and `CONST1` for $v_s=1$ are constant and first in canonical list order, and the verifier explicitly asserts `same_curve(reps[0], CONST0)` and `same_curve(reps[-1], CONST1)` — otherwise the first curve in group). For each $t=0,\dots,s-1$ it verifies:
- `root_status(diff_num_p(Fnext, Ft), ua, ub) == 'NO_ROOT'` and `eval_r(Fnext, um) > eval_r(Ft, um)`: by Lemma L7 the numerator difference has no root on $(u_a,u_b)$ and is positive at $u_m$, so by continuity and IVT $F_{t+1}(u)-F_t(u)>0$ for **all** $u\in(u_a,u_b)$;
- `root_status(diff_num_p(Ft, CONST0), ua, ub) != 'HAS_ROOT'` and `eval_r(Ft, um) >= 0`: since $F_t(u)$ never equals $0$ inside $(u_a,u_b)$ unless identically $0$ (`ZERO_IDENT` case, where $F_t\equiv0\ge0$), and is $\ge0$ at $u_m$, nonnegativity at all $u\in(u_a,u_b)$ follows (if $F_t(u_0)<0$ for some $u_0$, IVT between $u_0$ and $u_m$ would produce a root of $F_t$ in $(u_a,u_b)$, contradiction). Similarly `R` bound satisfies $F_{t+1}(u)\le1$ on all of $(u_a,u_b)$.

Because $F_0,\dots,F_s$ are distinct functions in the ordered set of distinct candidate functions and their strict order and $[0,1]$-membership are invariant across $(u_a,u_b)$, $\{F_0(u),F_1(u),\dots,F_s(u)\}$ is **the exact sorted list of all candidate curve values lying in $[0,1]$** at every $u\in(u_a,u_b)$, with $F_0(u)=0$, $F_s(u)=1$, and $F_0(u)<F_1(u)<\dots<F_s(u)$. By elementary 1D interval decomposition of $(0,1)$ by $s-1$ strictly ordered interior points,
$$(0,1)\setminus\{F_1(u),\dots,F_{s-1}(u)\}=\bigsqcup_{t=0}^{s-1}\big(F_t(u),\,F_{t+1}(u)\big),$$
a disjoint union of non-empty open intervals. Finally, the verifier proves the certificate's list `cc` of cells on slab $(u_a,u_b)$ has `len(cc) == len(expected)` and there is an injective (`used` set) assignment matching each expected triple `(Ft, Fnext, chi_exact)` to a distinct certificate cell with `same_curve(L, Ft)` and `same_curve(R, Fnext)`. `same_curve(f,g)` returns `not diff_num_p(f,g)` — exact zero of cross-multiplied polynomial $N_L D_{F_t}-N_{F_t}D_L$, which with nonzero denominators on $(u_a,u_b)$ is equivalent to $L(u)=F_t(u)$ for all $u\in(u_a,u_b)$. Since counts are equal and matching is injective into a finite set of equal cardinality, it is a **bijection**. Hence the certificate regions on slab $(u_a,u_b)$ are precisely
$$R_{(t)}=\{(u,v):u_a<u<u_b,\;F_t(u)<v<F_{t+1}(u)\},\qquad t=0,\dots,s-1,$$
up to ordering. Each is non-empty ($F_t<F_{t+1}$ on the slab), open in $\mathbb R^2$ (preimage of open conditions under continuous maps on $(u_a,u_b)\times\mathbb R$ intersected with open strip $u_a<u<u_b$), and connected: the map $\psi_t:(u_a,u_b)\times(0,1)\to R_{(t)}$, $\psi_t(u,w)=(u,F_t(u)+w(F_{t+1}(u)-F_t(u)))$ is a continuous bijection with continuous inverse $\psi_t^{-1}(u,v)=(u,(v-F_t(u))/(F_{t+1}(u)-F_t(u)))$ (denominator $>0$ on the slab), so $R_{(t)}$ is homeomorphic to the connected rectangle $(u_a,u_b)\times(0,1)$.

Different slabs give disjoint $u$-ranges; different $t$ on the same slab give disjoint $v$-intervals $(F_t(u),F_{t+1}(u))$. Hence **all open regions $R_c$ of pair $(i,j)$ are pairwise disjoint**. Moreover,
$$[0,1]^2\setminus\bigcup_c R_c\subseteq\Big(\bigcup_{r=0}^m\{u_r\}\times[0,1]\Big)\cup\big(\,[0,1]\times\{0\}\cup[0,1]\times\{1\}\,\big)\cup\bigcup_{r=1}^m\bigcup_{t=1}^{s_r-1}\{(u,F_{r,t}(u)):u\in(u_{r-1},u_r)\}.$$
Each vertical segment and horizontal segment is a compact 1D line segment, which has 2D Lebesgue measure $0$. Each curve graph $G_{r,t}=\{(u,F_{r,t}(u)):u\in(u_{r-1},u_r)\}$ has indicator $\mathbf 1_{G_{r,t}}$ measurable (Borel graph of a continuous function on an open interval) and for every fixed $u$ its vertical cross-section is a single point $\{F_{r,t}(u)\}$, whose 1D Lebesgue measure is $0$. By Tonelli's theorem for nonnegative measurable functions,
$$m_2(G_{r,t})=\int_{u_{r-1}}^{u_r}\left(\int_{\mathbb R}\mathbf 1_{G_{r,t}}(u,v)\,dv\right)du=\int_{u_{r-1}}^{u_r}0\,du=0.$$
A finite union of measure-zero sets has measure $0$, so $m_2([0,1]^2\setminus U_{ij}^{\mathrm{cert}})=0$. This proves items (1) and (2).

*Step D (Verification of Constancy Lemma hypotheses and exact label on each $R_c$).* For each open region $R=R_{(t)}$ on an off-diagonal slab $(u_a,u_b)$ the verifier proves:
- **(H0) $0<v<1$:** we proved $0=F_0(u)\le F_t(u)<v<F_{t+1}(u)\le F_s(u)=1$ for all $(u,v)\in R$ (using the root-free nonnegativity/$\le1$ proofs above plus $F_t<F_{t+1}$ strictly). Also $v_m=(F_t(u_m)+F_{t+1}(u_m))/2$ satisfies $0<v_m<1$, explicitly asserted.
- **(H3) $P_i(u)\notin L(e_m)$ for all $m\ne i$ (equivalently H3a):** for each $m\in\{0,\dots,8\}\setminus\{i\}$, verifier constructs the exact linear polynomial $u\mapsto\det(V_m-P_i(u),W_m)$ with constant term `cross(V_m - V_i, W_m)` and linear coefficient `cross(-W_i, W_m)` (`cross(V_m - (V_i+uW_i), W_m) = cross(V_m-V_i,W_m) - u*cross(W_i,W_m) = cross(V_m-V_i,W_m) + u*cross(-W_i,W_m)` — exact) and asserts `root_status(l_poly, ua, ub) == 'NO_ROOT'`. By Lemma L7 this proves $\det(V_m-P_i(u),W_m)\ne0$ for all $u\in(u_a,u_b)$, i.e. $P_i(u)\notin L(e_m)$ for every $m\ne i$. Taking $m=j\ne i$ also gives $P_i(u)\notin L(e_j)$, hence $P_i(u)\ne Q_j(v)$ (`h1_hypothesis_checks`).
- **(H2) No vertex on line $PQ$:** for each $k\in\{0,\dots,8\}$, let $\phi_k$ be the $k$-th collinearity curve (`phik = cands[2+k]`). The verifier asserts `le_L or ge_R`, where
  - `le_L` = (`root_status(Ft - phik)` $\ne$ `'HAS_ROOT'`) and $\phi_k(u_m)\le F_t(u_m)$;
  - `ge_R` = (`root_status(phik - Fnext)` $\ne$ `'HAS_ROOT'`) and $\phi_k(u_m)\ge F_{t+1}(u_m)$.
  Suppose `le_L` holds. If `root_status(diff_num_p(Ft, phik)) == 'ZERO_IDENT'`, then $F_t(u)=\phi_k(u)$ for all $u\in(u_a,u_b)$, so $v>F_t(u)=\phi_k(u)$ gives $v\ne\phi_k(u)$ strictly. Otherwise `root_status` is `'NO_ROOT'`, so $F_t(u)-\phi_k(u)$ is continuous and never zero on connected $(u_a,u_b)$, and $F_t(u_m)-\phi_k(u_m)\ge0$ (in fact $>0$ since nonzero at $u_m$) forces $F_t(u)-\phi_k(u)>0$ for all $u\in(u_a,u_b)$ by IVT. Hence $v>F_t(u)>\phi_k(u)$ (or $\ge$ in the ZERO_IDENT case, still $v>F_t(u)=\phi_k(u)$ strictly because $v>F_t(u)$!). Thus $v\ne\phi_k(u)$ for all $(u,v)\in R$. The symmetric argument for `ge_R` gives $\phi_k(u)\ge F_{t+1}(u)>v$, so again $v\ne\phi_k(u)$. Since denominators $\gamma_k u+\delta_k\ne0$ on $(u_a,u_b)$ were proven in Step B, Lemma L6 gives the exact equivalence $\det(P_i(u)-V_k,Q_j(v)-V_k)=0\iff v=\phi_k(u)$. Hence $\det(P_i(u)-V_k,Q_j(v)-V_k)\ne0$ for every $k$ and all $(u,v)\in R$ — (H2) holds!

Thus $R$ satisfies all hypotheses (open, non-empty, connected, H0, H2, H3) of Lemma L8, together with polygon simplicity (proved in Lemma L1 and certified by `verify_geometry_certificate.py`). By Lemma L8, $\chi_{ij}$ is **constant on all of $R$**. The verifier computes the exact rational midpoint $(u_m,v_m)\in R$ and computes `chi_exact = 1 if seg_in_poly(P_at(i, um), Q_at(j, vmid)) else 0`. By Lemma L9, `chi_exact` $=1\iff[P_i(u_m),Q_j(v_m)]\subset\mathcal P\iff\chi_{ij}(u_m,v_m)=1$. Since $\chi_{ij}$ is constant on $R$, `chi_exact` equals $\chi_{ij}(u,v)$ for **every** $(u,v)\in R$. Finally, the verifier bijectively matches certificate cells to `expected` triples and asserts `c['chi'] in (0, 1) and c['chi'] == chi_exact`. Therefore the certificate label `c['chi']` equals $\chi_{ij}$ identically on $R_c$. This proves item (3).

*Step E (Almost-everywhere identity, exact integral formulas, and match with `cells.json`).* Combining items (1)–(3) with diagonal pairs gives, for every $(i,j)$,
$$\chi_{ij}(u,v)=\sum_{c:\text{label}=1}\mathbf 1_{R_c}(u,v)\qquad\text{for all }(u,v)\in[0,1]^2\setminus B_{ij},\quad m_2(B_{ij})=0.$$
Since $[0,1]^2\setminus U_{ij}^{\mathrm{cert}}\subseteq B_{ij}$ has measure zero, changing $\chi_{ij}$ on $B_{ij}$ does not change any Lebesgue integral (Lemma L4 establishes integrability of $\chi_{ij}\ln|P_i-Q_j|$ and $\chi_{ij}$). By Tonelli's theorem applied to nonnegative measurable functions on $R_c$ (and Fubini for the log-integrand via L4), for each open region $R_c$:
$$\iint_{R_c}du\,dv=\int_{u_a}^{u_b}\int_{L_c(u)}^{R_c(u)}dv\,du=\int_{u_a}^{u_b}\big(R_c(u)-L_c(u)\big)\,du$$
(cross-section at $u\in(u_a,u_b)$ is the open interval $(L_c(u),R_c(u))$ of length $R_c(u)-L_c(u)$, and $u\notin(u_a,u_b)$ contributes $0$), and
$$\iint_{R_c}\ln|P_i(u)-Q_j(v)|\,du\,dv=\int_{u_a}^{u_b}\int_{L_c(u)}^{R_c(u)}\ln|P_i(u)-Q_j(v)|\,dv\,du.$$
Summing over the finitely many `chi` $=1$ regions proves item (4). Item (5) is checked independently by `scripts/check_certificate_matches_cells.py` (in the bundle at `scripts/check_certificate_matches_cells.py`), which loads `certificates/visibility_certificate.json` (re-verifying `chi=1` labels) and `out/cells.json`, and proves exact 1-to-1 matching of `(ua, ub)` and `same_curve` equality of both `L` and `R` for all 389 cells, printing `matched_visible_cells_between_certificate_and_cells_json: 389` and `status: PASS` (actual clean-run output in Section 5.5). $\blacksquare$

**Corollary L10.1 (Exact reduction of $D$ and $N$ to finitely many 1D closed-form integrals).**
$$D=\sum_{i=0}^8 L_{2,i}+\sum_{c\in\mathcal V_{\mathrm{off}}}\ell_{i_c}\ell_{j_c}\,J_{0,c},\qquad N=\sum_{i=0}^8 L_{2,i}\Big(\tfrac12\ln L_{2,i}-\tfrac32\Big)+\sum_{c\in\mathcal V_{\mathrm{off}}}\ell_{i_c}\ell_{j_c}\,J_{1,c},$$
where $\mathcal V_{\mathrm{off}}$ is the set of 380 off-diagonal `chi` $=1$ cells and for $c=(i,j,u_a,u_b,L_c,R_c)$,
$$J_{0,c}=\int_{u_a}^{u_b}\big(R_c(u)-L_c(u)\big)\,du,\qquad J_{1,c}=\int_{u_a}^{u_b}\int_{L_c(u)}^{R_c(u)}\ln|P_i(u)-Q_j(v)|\,dv\,du.$$
Here $\ell_{i_c}\ell_{j_c}=\sqrt{L_{2,i_c}L_{2,j_c}}$ is exact algebraic. This reduces the original conditional expectation to **exact 1D antiderivative evaluation** over 380 explicit cells with rational/Möbius endpoints.

### 4.4 Exact Per-Cell Integration (Derivation Contains No Numerical Approximation)

By Corollary L10.1 the problem reduces to computing
$$J_{0,c}=\int_{u_a}^{u_b}\big(R_c(u)-L_c(u)\big)\,du,\qquad J_{1,c}=\int_{u_a}^{u_b}\int_{L_c(u)}^{R_c(u)}\ln|P_i(u)-Q_j(v)|\,dv\,du$$
for each of the 380 off-diagonal `chi` $=1$ cells $c=(i,j,u_a,u_b,L_c,R_c)$, plus the exact diagonal values of Lemma L5. Here $u_a,u_b\in\mathbb Q$ with $0\le u_a<u_b\le1$, and each bound $B\in\{L_c,R_c\}$ is either a rational constant or a Möbius function $(\alpha u+\beta)/(\gamma u+\delta)$ with integer/rational coefficients whose denominator has **no root on the open interval $(u_a,u_b)$** and which satisfies $0\le B(u)\le1$ for all $u\in(u_a,u_b)$ (both proved in Lemma L10, Steps B and C). Throughout Section 4.4, all polynomial and rational-function coefficients are exact rational numbers (`sympy.Rational`), and "antiderivative on $(a,b)$" means an exact identity $F'(u)=f(u)$ holding pointwise for every $u\in(a,b)$.

#### 4.4.1 Endpoint-Limit Principle and Exact Rational Antiderivatives

**Lemma L11 (Endpoint-limit evaluation of definite integrals).**
1. Let $B$ be a rational function continuous and satisfying $|B(u)|\le 1$ on a non-empty bounded open interval $(a,b)\subset\mathbb R$. Then any antiderivative $F(u)$ of $B$ on $(a,b)$ satisfies $|F(u_2)-F(u_1)|\le |u_2-u_1|$ on $(a,b)$, extends uniquely to a continuous function on $[a,b]$, and
   $$\int_a^b B(u)\,du=F(b^-)-F(a^+).$$
2. Let $h$ be Lebesgue integrable on $(a,b)$ and $G$ differentiable on $(a,b)$ with $G'(u)=h(u)$ for every $u\in(a,b)$. Suppose the one-sided limits $G(a^+),G(b^-)\in\mathbb R$ exist and are finite. Then
   $$\int_a^b h(u)\,du=G(b^-)-G(a^+).$$

*Proof.* (1) For $u_1<u_2$ in $(a,b)$, $B$ is continuous on $[u_1,u_2]$, so the classical Fundamental Theorem of Calculus (FTC) gives $F(u_2)-F(u_1)=\int_{u_1}^{u_2}B(u)\,du$ and $|F(u_2)-F(u_1)|\le\int_{u_1}^{u_2}|B(u)|\,du\le u_2-u_1$. If $u_n\to a^+$, $(u_n)$ is Cauchy and hence $(F(u_n))$ is Cauchy in $\mathbb R$ (complete), so $\lim F(u_n)$ exists and is finite; independence of sequence follows from $|F(u)-F(u_n)|\le|u-u_n|\to0$. Fix $c\in(a,b)$: for $a<a'<c$, $\int_{a'}^c B(u)\,du=F(c)-F(a')$. Letting $a'\to a^+$, DCT with dominating function $|B(u)|\mathbf 1_{(a,c)}\le1$ gives $\int_a^c B(u)\,du=F(c)-F(a^+)$. Repeating at $b^-$ proves (1).

(2) For $a<a_1<b_1<b$, FTC on $[a_1,b_1]$ gives $\int_{a_1}^{b_1}h(u)\,du=G(b_1)-G(a_1)$. Taking $a_1\to a^+$ and $b_1\to b^-$, pointwise convergence $h\mathbf 1_{(a_1,b_1)}\to h\mathbf 1_{(a,b)}$ and domination by $|h|\mathbf 1_{(a,b)}\in L^1$ give $\int_{a_1}^{b_1}h\to\int_a^b h$ by DCT, while $G(b_1)-G(a_1)\to G(b^-)-G(a^+)$. $\blacksquare$

**How code implements these limits.** `eval_interval_of_prim(Fexpr, ua, ub)` computes `hi = eval_prim_at_endpoint(Fexpr, ub, -1)` and `lo = eval_prim_at_endpoint(Fexpr, ua, +1)` and returns `sp.expand(hi - lo)`. In `eval_prim_at_endpoint`:
- `combine_log_terms` combines logarithms with rational coefficients `c` into `log(prod_arg, evaluate=False)` (justified below);
- non-`polylog` terms (`t_rest`) are substituted at `u=pt`; if substitution gives a finite value free of `zoo`, `nan`, `AccumBounds`, `Limit` and containing no `log(0)` subterm, that value is used; otherwise SymPy's exact symbolic `sp.limit(t_rest, u, pt, dir='+')` (at left endpoint) or `dir='-'` (at right endpoint) is computed — always the one-sided limit **from inside $(ua,ub)$**;
- `polylog` terms (`t_poly`) are evaluated by direct substitution `t_poly.subs(u, pt)` (keeping `evaluate=False`), and Lemma L14/L15 below prove every `t_poly` term is continuous from inside `(ua,ub)` at `pt` with that exact finite value.

**Justification of `combine_log_terms` (exact on open interval).** Every `log` atom present in an antiderivative on an interval `(a,b)` has an argument `x(u)` that is **strictly positive for all $u\in(a,b)$**: in `primitive_rat_on_interval` log arguments are `sQ*Q` with `sQ*Q > 0` on `(a,b)` (proved in Lemma L12 below); in `log_t` they are `t` or `-t` with `t` of constant nonzero sign on `(a,b)`; in `log(lc_P)` the argument is a positive rational constant; in `log(abs_a2)` the argument is a positive rational constant; in `log(Abs(aa))` it is `|aa|` with `aa ≠ 0` (positive); in `log(sp.Abs(den_w))` it is `|d_w| > 0`; and in `log(x)` for `real_F` branch 2, `x > 1 > 0` on `(a,b)` (Lemma L14 below). For positive real numbers $x_k(u)>0$ and rational exponents $c_k$, the real power rule $x_k^{c_k}=\exp(c_k\ln x_k)$ gives $c_k\ln x_k=\ln(x_k^{c_k})$ **pointwise on $(a,b)$**, and since a finite sum of real logs of positive numbers satisfies $\sum_k \ln y_k=\ln(\prod_k y_k)$, we have
$$\sum_k c_k\ln x_k(u)=\ln\!\Big(\prod_k x_k(u)^{c_k}\Big)\qquad\text{for every }u\in(a,b).$$
Hence `combine_log_terms` leaves the function unchanged on the open interval `(a,b)` (it may alter how the endpoint limit is computed — by combining individual logarithmic infinities into a single log of a product whose limit is then taken by SymPy — and this combined limit is the exact limit of the original sum whenever the original sum has a limit, because the two functions are **identical on all of $(a,b)$**!). This identity-on-the-open-interval property is precisely why `combine_log_terms` is rigorous: it never needs `log(x*y)=log x + log y` at the endpoint itself, only on `(a,b)`.

**Lemma L12 (Exact rational-function antiderivatives on denominator-root-free intervals).**
Let $P_{\mathrm{num}},P_{\mathrm{den}}\in\mathbb Q[u]$ with $P_{\mathrm{den}}\not\equiv0$, and $(a,b)$ a bounded open interval on which $P_{\mathrm{den}}(u)\ne0$ for all $u\in(a,b)$. Then `primitive_rat_on_interval(P_num, P_den, a, b)` returns a symbolic expression $\mathcal R(u)$ such that $\mathcal R'(u)=P_{\mathrm{num}}(u)/P_{\mathrm{den}}(u)$ for every $u\in(a,b)$, built only from rational functions, real logarithms of functions strictly positive on $(a,b)$, real arctangents of real functions on $(a,b)$, and positive rational log constants.

*Proof.*
*Step 1 (Division and monic factorization).* Euclidean division in $\mathbb Q[u]$ gives $P_{\mathrm{num}}=q(u)P_{\mathrm{den}}+r(u)$ with $\deg r<\deg P_{\mathrm{den}}$. The polynomial part $q(u)$ is integrated by `sp.integrate(q,u)` (power rule, exact derivative $q$ on $\mathbb R$). `factor_rational` factors $P_{\mathrm{den}}$ over $\mathbb Q$, makes each factor monic by absorbing its leading coefficient into `lc_total`, and **asserts** the exact polynomial identity $P_{\mathrm{den}}\equiv lc\prod_{j}Q_j^{m_j}$ in $\mathbb Q[u]$ (verified by `sp.expand(chk - Pp.as_expr()) == 0`, exact rational polynomial expansion). Since $P_{\mathrm{den}}\ne0$ on $(a,b)$, every factor $Q_j$ is nonzero on $(a,b)$. In all calls arising in our 389 cells every $Q_j$ has degree $d_j\in\{1,2\}$: if $d_j\notin\{1,2\}$ the code raises `RuntimeError` and halts, and no cell failed (`ok=389/389`). This degree restriction is an exact finite algebraic property of the specific denominator polynomials arising here, certified by re-expanding the factorizations (see Section 4.6).

*Step 2 (Partial fractions).* For pairwise distinct monic irreducible $Q_j$ over $\mathbb Q$, classical partial fraction theory in the PID $\mathbb Q[u]$ gives a unique representation
$$\frac{r(u)}{P_{\mathrm{den}}(u)}=\sum_{j}\sum_{k=1}^{m_j}\frac{N_{j,k}(u)}{Q_j(u)^k},\qquad \deg N_{j,k}<\deg Q_j,\quad N_{j,k}\in\mathbb Q[u].$$
*(Existence proof sketch: Bézout in $\mathbb Q[u]$ writes $1=\sum_j A_j (D_{\mathrm{no\_lc}}/Q_j^{m_j})$ after scaling by leading constants, where $D_{\mathrm{no\_lc}}=\prod Q_j^{m_j}=P_{\mathrm{den}}/lc$; multiplying by $r/(lc\,D_{\mathrm{no\_lc}})$ and dividing numerators by $Q_j^k$ yields the stated form.)* The code solves for the unknown rational coefficients of $N_{j,k}$ from `linsolve` over $\mathbb Q$ and then **asserts exact polynomial identity** `lhs - lc * sum(Nu * exact_quotient(D_no_lc, Q^k)) == 0` (`sp.expand(lhs - chk_rhs) == 0`), where `Poly(D_no_lc, u).div(Poly(Q**k, u))[0]` is the exact quotient with zero remainder since $Q_j^k\mid D_{\mathrm{no\_lc}}$ for $k\le m_j$. Consequently, for all $u\in(a,b)$,
$$\frac{P_{\mathrm{num}}(u)}{P_{\mathrm{den}}(u)}=q(u)+\sum_{j,k}\frac{N_{j,k}(u)}{Q_j(u)^k}.$$

*Step 3 (Linear factors $Q=u-r$ of degree 1, $N=c\in\mathbb Q$).* $Q$ has constant nonzero sign on $(a,b)$; `sQ` is $+1$ if exact rational comparison `Q(um) > 0` holds else $-1$ (`Q(um)` is exact rational since $Q$ has rational coefficients and $um=(a+b)/2\in\mathbb Q$). Because $Q$ never vanishes on connected $(a,b)$, `sQ*Q(u) > 0` for all $u\in(a,b)$. For $k=1$ derivative of `c*log(sQ*Q)` is $c\frac{s_Q Q'}{s_Q Q}=c\frac{Q'}{Q}=\frac{c}{Q}$ (using $Q'=1$). For $k\ge2$ derivative of `-c/((k-1)*Q**(k-1))` is $-\frac{c}{k-1}\cdot(-(k-1))Q^{-k}Q'=\frac{c}{Q^k}$ wherever $Q\ne0$.

*Step 4 (Quadratic factors $Q=u^2+pu+q$ monic irreducible over $\mathbb Q$).* Irreducibility of a quadratic over $\mathbb Q$ forces discriminant $\mathrm{disc}=p^2-4q<0$ (if $\mathrm{disc}=0$, $Q=(u+p/2)^2$ is reducible; if $\mathrm{disc}>0$, quadratic formula factors it over $\mathbb Q$). Therefore
$$c_0:=q-\frac{p^2}{4}=-\frac{\mathrm{disc}}{4}>0\quad\text{strictly rational},$$
and $Q(u)=s^2+c_0$ with $s=u+p/2$, which satisfies $Q(u)\ge c_0>0$ for **all real $u$**. In particular $s_Q=+1$ and $\ln(s_Q Q)=\ln Q$ is a real log of a positive function everywhere, and the code's `c0 < 0` branch in `prim_term_quad` is mathematically unreachable (empirically confirmed: 0 executions across all 389 cells in `audit_branch_thresholds_result.json`).

Write $N(u)=au+b=a\,s+\beta$ with $\beta=b-ap/2\in\mathbb Q$. For $k\ge1$:
- `prim` includes `a/2 * ln(Q)` when $k=1$, else `-a/(2*(k-1)*Q**(k-1))`. Differentiating: for $k=1$, $\frac{a}{2}\frac{Q'}{Q}=\frac{a(2s)}{2Q}=\frac{as}{Q}$; for $k\ge2$, $-\frac{a}{2(k-1)}(-(k-1))Q^{-k}Q'=\frac{a s}{Q^k}$ (since $Q'=2s$, $ds/du=1$). Together these integrate $\frac{a s}{Q^k}$ for every $k\ge1$.
- For $\beta/Q^k$ code builds `I_prev` starting with $J_1=\operatorname{atan}(s/\sqrt{c_0})/\sqrt{c_0}$ ($c_0>0$, $\sqrt{c_0}$ positive real). Since principal real `atan` is $C^\infty$ on all of $\mathbb R$ with derivative $1/(1+x^2)$, $J_1'(u)=\frac{1}{\sqrt{c_0}}\cdot\frac{1/\sqrt{c_0}}{1+s^2/c_0}=\frac{1}{s^2+c_0}=\frac{1}{Q}$.
  For $k=2,\dots,K$ the loop computes $J_k=\frac{s}{(2k-2)c_0 Q^{k-1}}+\frac{2k-3}{(2k-2)c_0}J_{k-1}$. Assuming $J_{k-1}'=1/Q^{k-1}$ on $(a,b)$, differentiate using $\frac{dQ}{du}=Q'=2s$ and $\frac{ds}{du}=1$:
$$\frac{d}{du}\Big(\frac{s}{Q^{k-1}}\Big)=\frac{1}{Q^{k-1}}-\frac{2(k-1)s^2}{Q^k}=\frac{Q-2(k-1)s^2}{Q^k}.$$
Since $s^2=Q-c_0$, the numerator is $Q-2(k-1)(Q-c_0)=(3-2k)Q+2(k-1)c_0$. Dividing by $(2k-2)c_0$ (nonzero since $k\ge2$ and $c_0>0$) gives
$$\frac{3-2k}{(2k-2)c_0}\cdot\frac{1}{Q^{k-1}}+\frac{2(k-1)}{2k-2}\cdot\frac{1}{Q^k}=\frac{3-2k}{(2k-2)c_0\,Q^{k-1}}+\frac{1}{Q^k}.$$
Adding $\frac{2k-3}{(2k-2)c_0}J_{k-1}'=\frac{2k-3}{(2k-2)c_0\,Q^{k-1}}$ cancels the $1/Q^{k-1}$ terms because $(3-2k)+(2k-3)=0$, leaving exactly $\frac{1}{Q^k}=J_k'(u)$ on $(a,b)$. Multiplying by $\beta$ integrates $\beta/Q^k$. $\blacksquare$


#### 4.4.2 Inner Antiderivative $\Phi(u,v)$ and Reduction of Outer Integrals

**Lemma L13 (Inner $v$-integral and positivity of $\Delta$ on each cell).** Fix an off-diagonal cell on slab $(u_a,u_b)$ with bounds $L,R$, and let $b=L_{2,j}>0$, $m(u)$, $c_{\mathrm r}(u)$ be as in Lemma L3, $\Delta(u,v)=b(v-m(u))^2+c_{\mathrm r}(u)^2/b$.
1. $c_{\mathrm r}(u)=\det(W_j,P_i(u)-V_j)$ equals the linear polynomial $\det(V_j-P_i(u),W_j)$ tested root-free on $(u_a,u_b)$ by H3a at $m=j\ne i$ in Lemma L10 (indeed $\det(V_j-P,W_j)=-\det(W_j,V_j-P)=\det(W_j,P-V_j)$). Hence $c_{\mathrm r}(u)\ne0$ for **every** $u\in(u_a,u_b)$, and consequently
   $$\Delta(u,v)\ge \frac{c_{\mathrm r}(u)^2}{b}>0\qquad\text{for all }u\in(u_a,u_b)\text{ and all }v\in\mathbb R.$$
   In particular $P_i(u)\ne Q_j(v)$ for all $u\in(u_a,u_b)$ and all $v\in\mathbb R$.
2. Define
   $$\Phi(u,v)=\frac{w}{2}\ln\!\Big(bw^2+\frac{c_{\mathrm r}(u)^2}{b}\Big)-w+\frac{c_{\mathrm r}(u)}{b}\operatorname{atan}\!\Big(\frac{bw}{c_{\mathrm r}(u)}\Big),\qquad w=v-m(u).$$
   For every $u\in(u_a,u_b)$ and $v\in\mathbb R$, $\Phi(u,v)$ is real, smooth in $v$, and
   $$\frac{\partial\Phi}{\partial v}(u,v)=\frac12\ln\Delta(u,v)=\ln|P_i(u)-Q_j(v)|.$$
3. Consequently, on $(u_a,u_b)$ define $h(u)=\int_{L(u)}^{R(u)}\ln|P_i(u)-Q_j(v)|\,dv=\Phi(u,R(u))-\Phi(u,L(u))$. Then $h$ is continuous on $(u_a,u_b)$, bounded in absolute value by the explicit constant $C_{\mathrm{unif}}=\frac12\big(|\ln b|+U_0^++4(M|\ln M|+M)\big)$ of Lemma L4 (hence Lebesgue integrable on $[u_a,u_b]$), and for any antiderivative $G$ of $h$ on $(u_a,u_b)$ with finite one-sided limits $G(u_a^+),G(u_b^-)$,
   $$J_{1,c}=\int_{u_a}^{u_b}h(u)\,du=G(u_b^-)-G(u_a^+).$$

*Proof.* Item 1 follows from L3 and positivity of $b(v-m)^2\ge0$ plus $c_{\mathrm r}(u)^2/b>0$. For item 2, compute $\partial\Phi/\partial v$ using $dw/dv=1$:
$$\frac{\partial}{\partial w}\Big[\frac w2\ln\big(bw^2+\tfrac{c_{\mathrm r}^2}{b}\big)-w\Big]=\frac12\ln\big(bw^2+\tfrac{c_{\mathrm r}^2}{b}\big)+\frac{w}{2}\cdot\frac{2bw}{bw^2+c_{\mathrm r}^2/b}-1=\frac12\ln\Delta+\frac{bw^2}{\Delta}-1,$$
and since $b$ is a constant integer, $\frac{\partial}{\partial w}\big[\frac{c_{\mathrm r}}{b}\operatorname{atan}\frac{bw}{c_{\mathrm r}}\big]=\frac{c_{\mathrm r}}{b}\cdot\frac{b/c_{\mathrm r}}{1+b^2w^2/c_{\mathrm r}^2}=\frac{c_{\mathrm r}^2}{b^2w^2+c_{\mathrm r}^2}=\frac{c_{\mathrm r}^2/b}{bw^2+c_{\mathrm r}^2/b}=\frac{c_{\mathrm r}^2/b}{\Delta}$. Adding the non-log terms gives $\frac{bw^2+c_{\mathrm r}^2/b}{\Delta}-1=0$, leaving $\frac12\ln\Delta=\ln|P_i(u)-Q_j(v)|$ by L3. All denominators $\Delta(u,v)$ are positive by item 1, so differentiation is classical $C^\infty$ on $\mathbb R$.

For item 3: for $u\in(u_a,u_b)$, $\Delta(u,v)\ge c_{\mathrm r}(u)^2/b>0$ on compact interval $v\in[L(u),R(u)]\subset[0,1]$, so FTC in $v$ gives $\int_{L(u)}^{R(u)}\ln|P_i-Q_j|\,dv=\Phi(u,R(u))-\Phi(u,L(u))=h(u)$. Continuity of $h$ on $(u_a,u_b)$ follows from smoothness of $\Phi$ and continuity of $L,R$. Since $(L(u),R(u))\subset(0,1)$ (or endpoints $0,1$ with interval still inside $[0,1]$), $\int_{L(u)}^{R(u)}|\ln\Delta|\,dv\le\int_0^1|\ln\Delta|\,dv$, and Lemma L4's pointwise bound $|\ln\Delta|\le|\ln b|+U_0^++2|\ln|t||$ integrated over $v\in[0,1]$ (where $t=v-m(u)\in[-M,M]$ with $M=1+\max(|m(0)|,|m(1)|)$) gives $\int_0^1|\ln\Delta|\,dv\le|\ln b|+U_0^++4(M|\ln M|+M)$. Multiplying by $\frac12$ (since integrand is $\frac12\ln\Delta$) yields $|h(u)|\le C_{\mathrm{unif}}$. A bounded measurable function on finite $[u_a,u_b]$ is Lebesgue integrable and Lemma L11(2) applies. $\blacksquare$

**Splitting at `u_cr` in code.** `cell_exact_value` splits `[ua, ub]` at `ucr = -cr0/cr1` if `ua < ucr < ub`. By item 1 `cr` has no root in `(ua, ub)`, so this condition is **never true** for any of our 380 off-diagonal cells (confirmed exactly: 0 roots inside open slabs, 48 roots coinciding with a slab endpoint `ua` or `ub`, and every cell produces exactly one subinterval `[ua, ub]`). We nevertheless keep the general subinterval notation `[a, bb]` ($a,b\in\{u_a,u_b\}$ endpoints of such subintervals) below so every code path is covered; the `cr` root-free property holds on every open subinterval `(a, bb)` by construction.

#### 4.4.3 Outer Antiderivative $G_B(u)$ for One Bound $B$ (Lemma L14)

Fix a subinterval $(a,bb)\subset(u_a,u_b)$ on whose open interior $c_{\mathrm r}(u)\ne0$ (true for all of `(u_a,u_b)` here), and let $B\in\{L,R\}$. Write $w(u)=B(u)-m(u)=\mathrm{Nm}(u)/d_w(u)$ in reduced rational form via `sp.cancel` (`num_w`, `den_w`), where $\deg d_w\le1$ and $d_w(u)\ne0$ on $(u_a,u_b)\supset(a,bb)$ (poles of $B$ equal poles of its $\phi_k$ representative, proven absent from `(u_a,u_b)` in L10). Define
$$\eta(u)=\frac{c_{\mathrm r}(u)^2}{b^2},\qquad \sigma=\operatorname{sgn}\big(c_{\mathrm r}(u_m)\big)\in\{+1,-1\},\qquad H(u)=\frac{\sigma\,c_{\mathrm r}(u)}{b},\qquad D_m(u)=d_w(u)H(u),\qquad M(u)=\frac{\mathrm{Nm}(u)}{D_m(u)},\qquad P_4(u)=\mathrm{Nm}(u)^2+\eta(u)d_w(u)^2.$$
Because $c_{\mathrm r}$ is root-free on connected `(a,bb)`, its sign on `(a,bb)` equals $\operatorname{sgn}(c_{\mathrm r}(u_m))$ by IVT. Here $u_m=(a+bb)/2\in\mathbb Q$ and $c_{\mathrm r}(u_m)$ is an exact rational satisfying $|c_{\mathrm r}(u_m)|\ge 3/46$ across all 380 cells (exact rational minimum certified by `Fraction` comparisons in `audit_branch_thresholds_result.json`, Section 5.4, which proves every `sp.N` call in `exactlib.py` has an exact rational argument with $|{\arg}|\ge3/46$ — over $10^{10}$ times the $10^{-12}$ rounding bound — and every sign decision equals the exact rational sign; in the proof we use the exact mathematical value $\sigma=\operatorname{sgn}(c_{\mathrm r}(u_m))$). Hence $H(u)=\frac{\sigma c_{\mathrm r}(u)}{b}=\frac{|c_{\mathrm r}(u)|}{b}>0$ for every $u\in(a,bb)$.

**Algebraic properties of $P_4$ and factor signs on $(a,bb)$:**
1. **Polynomial identity $D_m^2+\mathrm{Nm}^2=P_4$:** $D_m^2+\mathrm{Nm}^2=d_w^2 H^2+\mathrm{Nm}^2=d_w^2\frac{\sigma^2 c_{\mathrm r}^2}{b^2}+\mathrm{Nm}^2=d_w^2\eta+\mathrm{Nm}^2=P_4$, since $\sigma^2=1$. This is a polynomial identity in $\mathbb Q[u]$ (also asserted in code via `assert sp.expand(Dm**2 + Nm**2 - P4) == 0`).
2. **Strict positivity $P_4(u)>0$ on $(a,bb)$:** $P_4(u)=\mathrm{Nm}(u)^2+\big(\frac{c_{\mathrm r}(u)}{b}\big)^2d_w(u)^2\ge\frac{c_{\mathrm r}(u)^2 d_w(u)^2}{b^2}>0$ because $c_{\mathrm r}(u)\ne0$, $d_w(u)\ne0$, $b>0$ and squares are nonnegative. In particular $P_4\not\equiv0$ and **no irreducible factor $Q_m$ of $P_4$ has any root in $(a,bb)$**.
3. **Positive leading coefficient $\mathrm{lc}_P>0$:** $P_4=\mathrm{Nm}^2+(c_{\mathrm r}/b)^2 d_w^2$ is a sum of squares of rational polynomials, so its leading coefficient is $\mathrm{lc}(\mathrm{Nm})^2+(c_{\mathrm r,1}/b)^2 d_1^2$ (where $d_1=\mathrm{lc}(d_w)$ if $\deg d_w=1$ else $0$), a sum of rational squares with at least one nonzero because $P_4\not\equiv0$. Hence $\mathrm{lc}_P\in\mathbb Q_{>0}$.
4. **Factorization and exact log decomposition:** `factor_rational` returns monic factors $Q_m$ (degrees in $\{1,2\}$, verified by code's degree check and exact product identity `P4 == lc_P * prod Q_m**e_m`) with $e_m\ge1$. Each $Q_m$ is continuous and nonzero on connected $(a,bb)$, so it has constant sign $s_{Q_m}\in\{+1,-1\}$ on $(a,bb)$ (`sQ` from `Q(um)` exact rational sign; for degree-2 $s_{Q_m}=+1$ by L12 Step 4), and $s_{Q_m}Q_m(u)>0$ on $(a,bb)$. Since $s_{Q_m}^2=1$, $Q_m=s_{Q_m}(s_{Q_m}Q_m)$, so
   $$P_4=\mathrm{lc}_P\prod_m Q_m^{e_m}=\mathrm{lc}_P\Big(\prod_m s_{Q_m}^{e_m}\Big)\prod_m (s_{Q_m}Q_m)^{e_m}.$$
   Every factor $(s_{Q_m}Q_m)^{e_m}>0$, and $\mathrm{lc}_P>0$ and $P_4>0$, which forces $\prod_m s_{Q_m}^{e_m}=+1$. Therefore on **all of $(a,bb)$** we have the exact identity of positive numbers
   $$P_4(u)=\mathrm{lc}_P\prod_m\big(s_{Q_m}Q_m(u)\big)^{e_m},$$
   and taking natural logarithms of positive numbers gives the exact identity on $(a,bb)$:
   $$\ln P_4(u)=\ln\mathrm{lc}_P+\sum_m e_m\ln\big(s_{Q_m}Q_m(u)\big).$$
   Also `d_w(u)` has constant sign `sD` on `(a,bb)` (`d_w` root-free), so `ln|d_w(u)| = ln(sD*d_w(u))` with `sD*d_w > 0` on `(a,bb)`.

**Decomposition of $\Phi(u,B(u))$ on $(a,bb)$.** Substituting $w=\mathrm{Nm}/d_w$ and $\eta=c_{\mathrm r}^2/b^2$ gives
$$bw^2+\frac{c_{\mathrm r}^2}{b}=b\frac{\mathrm{Nm}^2}{d_w^2}+\frac{c_{\mathrm r}^2}{b}=\frac{b}{d_w^2}\Big(\mathrm{Nm}^2+\frac{c_{\mathrm r}^2}{b^2}d_w^2\Big)=\frac{b\,P_4(u)}{d_w(u)^2}.$$
Since $b>0$, $P_4(u)>0$, and $d_w(u)^2>0$ on $(a,bb)$, real logarithm rules give
$$\ln\Big(bw^2+\frac{c_{\mathrm r}^2}{b}\Big)=\ln b+\ln P_4(u)-2\ln|d_w(u)|.$$
Also, using oddness of `atan` and $H=|c_{\mathrm r}|/b$, $M=w/H=\frac{bw}{|c_{\mathrm r}|}$:
- if $c_{\mathrm r}(u)>0$ ($\sigma=1$): $H\operatorname{atan}(M)=\frac{c_{\mathrm r}}{b}\operatorname{atan}\frac{bw}{c_{\mathrm r}}$;
- if $c_{\mathrm r}(u)<0$ ($\sigma=-1$): $H=-c_{\mathrm r}/b$, $M=-bw/c_{\mathrm r}$, so $H\operatorname{atan}(M)=(-c_{\mathrm r}/b)\operatorname{atan}(-bw/c_{\mathrm r})=\frac{c_{\mathrm r}}{b}\operatorname{atan}\frac{bw}{c_{\mathrm r}}$.
Hence $H(u)\operatorname{atan}(M(u))=\frac{c_{\mathrm r}(u)}{b}\operatorname{atan}\big(\frac{bw}{c_{\mathrm r}(u)}\big)$ identically on `(a,bb)`. Combining with $-w=-w$ and $\frac{w}{2}(\ln b+\ln P_4-2\ln|d_w|)$ gives the exact decomposition valid for every $u\in(a,bb)$:
$$\Phi(u,B(u))=\Big(\tfrac12\ln b-1\Big)w(u)\;+\;\frac12 w(u)\ln P_4(u)\;-\;w(u)\ln|d_w(u)|\;+\;H(u)\operatorname{atan}M(u).$$

**Lemma L14 (Exact antiderivative `boundary_prim_subinterval` for $\Phi(u,B(u))$ on `(a,bb)`).**
The expression $G_B(u)$ returned by `boundary_prim_subinterval(i, j, B_cc, a, bb)` satisfies
$$\frac{dG_B}{du}(u)=\Phi(u,B(u))\qquad\text{for every }u\in(a,bb),$$
and $G_B$ has **finite one-sided limits** $G_B(a^+),G_B(bb^-)\in\mathbb R$ at both endpoints.

*Proof.* We prove that each of the four summed pieces of $G_B$ has the required derivative on `(a,bb)`; summation by linearity gives the derivative identity.

*Piece A (`(1/2*log(b) - 1) * prim_w`):* `prim_w = primitive_rat_on_interval(num_w, den_w, a, bb)` is an antiderivative of $w=\mathrm{Nm}/d_w$ on `(a,bb)` by Lemma L12 (denominator `den_w` root-free on `(a,bb)`). Multiplying by constant $(\frac12\ln b-1)$ integrates $\big(\frac12\ln b-1\big)w$.

*Piece B1 (`1/2 * (partA_p + partB_p)`):* Polynomial division in $\mathbb Q[u]$ gives $\mathrm{Nm}(u)=q(u)d_w(u)+E_{\mathrm{rem}}(u)$ with $\deg E_{\mathrm{rem}}<\deg d_w\le1$, so $q(u)=q_{\mathrm{expr}}$ is a polynomial of degree $\le1$ and $E_{\mathrm{rem}}$ is a **rational constant** (zero if $\deg d_w=0$). Hence $w(u)=q(u)+\frac{E_{\mathrm{rem}}}{d_w(u)}$.

- **`partA_p` integrates $q(u)\ln P_4(u)$ (times constant absorbed):** code forms
  $$P_A=Q_{\mathrm{int}}(u)\ln\mathrm{lc}_P+\sum_m m_Q\Big(Q_{\mathrm{int}}(u)\ln(s_{Q_m}Q_m)-\mathrm{prim}_{\mathrm{rat},m}(u)\Big),$$
  where $Q_{\mathrm{int}}'=q$ (`sp.integrate(q,u)`) and $\mathrm{prim}_{\mathrm{rat},m}=\text{`primitive\_rat\_on\_interval`}(Q_{\mathrm{int}}\cdot Q_m',Q_m,a,bb)$. By Lemma L12 applied with numerator $R_{\mathrm{num}}=Q_{\mathrm{int}}\cdot Q_m'$ and denominator $P_{\mathrm{den}}=Q_m$ (nonzero on `(a,bb)` and having only its irreducible factor $Q_m$ of multiplicity 1 — degrees 1 or 2, so L12 applies!), $\mathrm{prim}_{\mathrm{rat},m}'=Q_{\mathrm{int}}Q_m'/Q_m$ on `(a,bb)`. Differentiating term by term on `(a,bb)` (where $s_{Q_m}Q_m>0$ so chain rule of real log gives $\frac{d}{du}\ln(s_{Q_m}Q_m)=\frac{s_{Q_m}Q_m'}{s_{Q_m}Q_m}=\frac{Q_m'}{Q_m}$):
  $$P_A'=q(u)\ln\mathrm{lc}_P+\sum_m m_Q\Big(q(u)\ln(s_{Q_m}Q_m)+Q_{\mathrm{int}}\frac{Q_m'}{Q_m}-Q_{\mathrm{int}}\frac{Q_m'}{Q_m}\Big)=q(u)\Big(\ln\mathrm{lc}_P+\sum_m m_Q\ln(s_{Q_m}Q_m)\Big)=q(u)\ln P_4(u).$$
- **`partB_p` integrates $E_{\mathrm{rem}}\ln P_4(u)/d_w(u)$ when `deg d_w = 1` (zero when `d_w` constant, since then `E_rem = 0`):** Write $d_w(u)=d_1u+d_0$ with $d_1\ne0$, $u_p=-d_0/d_1\in\mathbb Q$, $t=u-u_p$. Because `d_w(u) != 0` on `(u_a,u_b)` and `(a,bb) ⊆ (u_a,u_b)`, we have $u_p\notin(a,bb)$, so $t(u)\ne0$ on `(a,bb)`. Since `t` is continuous on connected `(a,bb)` and `t_mid = um - u_p ≠ 0` (as `um ∈ (a,bb)` and `u_p ∉ (a,bb)`), `t` has constant sign `sgn(t_mid)` on `(a,bb)`. Thus `log_t` $=L_t(u)=\ln(t)$ if `t_mid > 0` else $\ln(-t)$ equals $\ln|t|$ on `(a,bb)` and satisfies $L_t'(u)=1/t$ in both cases ($d/dt\ln(-t)=-1/(-t)=1/t$). Also `d_w = d_1*t`.
  Code's `pB` is
  $$pB=R_{\mathrm{lin}}(u)\ln\mathrm{lc}_P+\sum_{Q,m_Q}\frac{m_Q}{d_1}\,\mathrm{prim}_Q(u),$$
  where $R_{\mathrm{lin}}=\text{`primitive\_rat\_on\_interval`}(1, d_w, a, bb)$ has $R_{\mathrm{lin}}'=1/d_w=\frac{1}{d_1 t}$ by L12, and `partB_p` $=E_{\mathrm{rem}}\cdot pB$ (later multiplied by outer $1/2$). So we need each `prim_Q` to integrate `ln(sQ*Q)` with respect to `t` divided by... specifically we prove $\frac{d}{du}\mathrm{prim}_Q=\frac{\ln(sQ\cdot Q(u))}{t}$ on `(a,bb)`. Then summing $m_Q/d_1$ times `prim_Q` and adding $R_{\mathrm{lin}}\ln\mathrm{lc}_P$ gives derivative $\frac{1}{d_1 t}\big(\ln\mathrm{lc}_P+\sum m_Q\ln(sQ Q)\big)=\frac{\ln P_4(u)}{d_w(u)}$, and multiplying by $E_{\mathrm{rem}}$ gives $E_{\mathrm{rem}}\ln P_4(u)/d_w(u)$ (and outer $1/2$ combines with `partA_p` to give $\frac12 w\ln P_4$). It remains to verify $\mathrm{prim}_Q'=\frac{\ln(sQ Q)}{t}$ for each monic irreducible factor `Q` of `P4`:
  - **Degree 1:** $Q(u)=u-r$ monic with rational root $r=-Q(0)\in\mathbb Q$ (root of `P4`, so $r\notin(a,bb)$). Set `aa` $=a_r=r-u_p\in\mathbb Q$. Note $Q(u)=u-r=t-a_r$ (check: $t-a_r=(u-u_p)-(r-u_p)=u-r$, yes) and $a_r-t=r-u=-(u-r)$. Recall `sQ*Q(u) > 0` on `(a,bb)` and `L_t = ln|t|`.
    - If $a_r=0$ (i.e. $r=u_p$): then $Q(u)=t$ and `sQ` satisfies `sQ*t > 0` on `(a,bb)`, so `sQ = sgn(t)` and `ln(sQ*Q) = ln(sQ*t) = ln|t| = L_t`. Code `prim_Q = (1/2)*L_t^2` has derivative $L_t\cdot\frac{1}{t}=\frac{\ln(sQ Q)}{t}$. Exact.
    - If $a_r\ne0$: define $X(u)=\frac{t}{a_r}=\frac{u-u_p}{a_r}$ (an **affine linear function of `u`** with rational slope $1/a_r\ne0$). Code computes `x_mid = t_mid/aa` (exact rational) and chooses `F(x) = real_F(x, gt1)` with `gt1 = (x_mid > 1)` (exact: `|x_mid - 1| ≥ 1/96` as certified by exact `Fraction` comparisons in `audit_branch_thresholds_result.json` (Section 5.4), so the `sp.N` decision provably equals the exact rational comparison). Since `X(u)` is affine with slope `1/a_r ≠ 0`, `X(u) = 1` iff `u = r` (check: `X(r) = (r - u_p)/a_r = a_r/a_r = 1`). Because `r ∉ (a,bb)`, `X(u) ≠ 1` for all `u ∈ (a,bb)`. As `X` is continuous on connected `(a,bb)` and never equals `1`, either `X(u) < 1` for all `u ∈ (a,bb)` or `X(u) > 1` for all `u ∈ (a,bb)`; evaluating at `um` shows the branch corresponds exactly to `gt1 = False` (`X < 1`) or `gt1 = True` (`X > 1`).
      Code `prim_Q = ln|a_r| * L_t + F(X(u))` (written `sp.log(sp.Abs(aa))*log_t + Fx`). Compute its derivative using $\frac{d}{du}L_t=\frac1t$ and $X'=\frac{1}{a_r}$:
      - *Case `gt1=False` (`X(u) < 1` on `(a,bb)`):* `F(x) = -polylog(2, x, evaluate=False)` $=-\operatorname{Li}_2(x)$. Principal `Li_2` is analytic on $\mathbb C\setminus[1,\infty)$ (in particular at all real $x<1$) with $\frac{d}{dz}\operatorname{Li}_2(z)=-\frac{\operatorname{Log}(1-z)}{z}$ (proved at start of Section 4.4.4 below: for $|z|<1$ power series $\operatorname{Li}_2(z)=\sum_{n\ge1}z^n/n^2$ differentiates termwise to $\sum_{n\ge1}z^{n-1}/n=-\ln(1-z)/z$, and both sides are analytic on simply connected $\mathbb C\setminus[1,\infty)$ agreeing on $\{|z|<1\}$, so identity theorem extends equality to the whole domain). On `X(u) < 1` we have $1-X(u)>0$ so principal `Log(1-X) = ln(1-X)` real log. Then
        $$\frac{d}{du}\big[-\operatorname{Li}_2(X(u))\big]=-\frac{d}{dz}\operatorname{Li}_2(z)\Big|_{z=X}\cdot X'(u)=-\Big(-\frac{\ln(1-X)}{X}\Big)\cdot\frac{1}{a_r}=\frac{\ln(1-X(u))}{a_r X(u)}=\frac{\ln(1-X(u))}{t}$$
        (since $a_r X = a_r\cdot t/a_r=t$). Adding $\frac{d}{du}[\ln|a_r| L_t]=\frac{\ln|a_r|}{t}$ gives $\frac{1}{t}\big(\ln|a_r|+\ln(1-X(u))\big)$. Since $1-X(u)>0$, $\ln(1-X)=\ln|1-X|$ and $|a_r|\cdot(1-X)=|a_r(1-X)|$ (positive factor). And $a_r(1-X)=a_r-t=r-u$, so $|a_r(1-X)|=|r-u|=|u-r|=sQ\,Q(u)$ (because `sQ*Q > 0` and $|u-r| = |Q|$ equals `sQ*Q` — check: if `sQ=+1` then `Q>0` so `sQ*Q=Q=|Q|=|u-r|`; if `sQ=-1` then `Q<0` so `sQ*Q=-Q=|Q|=|u-r|`). Hence total derivative is $\frac{1}{t}\ln(sQ\,Q(u))$ — exact!
      - *Case `gt1=True` (`X(u) > 1` on `(a,bb)`):* `F(x) = polylog(2, 1/x, evaluate=False) + (1/2)*log(x)**2` $=\operatorname{Li}_2(1/x)+\frac12(\ln x)^2$. On `X > 1` we have $x>1>0$ (so `ln x` is ordinary real log and `log(x)**2` in code is $(\ln x)^2$ — verify code: `sp.Rational(1,2)*sp.log(x)**2` where `x = t/a` is real and `>1` on `(a,bb)` so `sp.log(x)` is real natural log of positive `x` — yes) and $1/x\in(0,1)$, which avoids the branch cut $[1,\infty)$ of `Li_2` (so principal `Log(1-1/x) = ln(1-1/x)` real log). Compute derivative w.r.t. $u$:
        $$\frac{d}{du}\operatorname{Li}_2(1/X)=-\frac{\ln(1-1/X)}{1/X}\cdot\Big(-\frac{1}{X^2}\cdot X'\Big)=\frac{\ln(1-1/X)}{X}\cdot X'=\frac{\ln(1-1/X)}{t}$$
        (using $X'=\frac{1}{a_r}$ and $X\cdot a_r = t$ so $\frac{1}{X}\cdot\frac{1}{a_r}=\frac{1}{X a_r}=\frac{1}{t}$ — verify: $\frac{1}{X}\cdot X' = \frac{a_r}{t}\cdot\frac{1}{a_r}=\frac{1}{t}$, yes!), and $\frac{d}{du}\big[\frac12(\ln X)^2\big]=\ln X\cdot\frac{1}{X}\cdot X'=\frac{\ln X}{t}$. Adding $\frac{\ln|a_r|}{t}$ gives
        $$\frac{1}{t}\Big(\ln|a_r|+\ln X+\ln(1-1/X)\Big)=\frac{1}{t}\Big(\ln|a_r|+\ln\big(X(1-1/X)\big)\Big)=\frac{1}{t}\Big(\ln|a_r|+\ln(X-1)\Big)$$
        (both $X>0$ and $1-1/X>0$ so log sum rule is exact real log identity). Since $X-1>0$, $|a_r|(X-1)=|a_r(X-1)|$, and $a_r(X-1)=a_r(\frac{t}{a_r}-1)=t-a_r=u-r$, so $|a_r(X-1)|=|u-r|=sQ\,Q(u)$. Derivative is again $\frac{1}{t}\ln(sQ\,Q(u))$ — exact!

    Both branches give the **same** exact derivative $\frac{\ln(sQ Q(u))}{t}$ on all of `(a,bb)` with real-valued expressions throughout (every `log` argument positive, every `Li_2` argument off `[1,∞)` — `X < 1` or `1/X ∈ (0,1)`). This also explains why the `1/x` transformation branch is essential: it keeps `Li_2` arguments inside `(0,1)` instead of crossing the branch cut at `x=1` and avoids `ln(1-x)` singularities.

  - **Degree 2:** $Q(u)=u^2+pu+q$ monic irreducible over $\mathbb Q$ with $\mathrm{disc}=p^2-4q<0$. Then `sQ = +1` and $Q(u)>0$ for all real `u`. Complex conjugate roots are $\rho=\frac{-p+i\sqrt{-\mathrm{disc}}}{2}$ and $\bar\rho=\frac{-p-i\sqrt{-\mathrm{disc}}}{2}$ (code writes `sp.I*sq` with `sq = sp.sqrt(-disc)` positive real). Let `aa` $=a_r=\rho-u_p$: since $u_p\in\mathbb Q$, $\operatorname{Re}(a_r)=-p/2-u_p\in\mathbb Q$ and $\operatorname{Im}(a_r)=\sqrt{-\mathrm{disc}}/2\ne0$. Then `abs_a2` $=|a_r|^2=\operatorname{re}(a_r)^2+\operatorname{im}(a_r)^2=(p/2+u_p)^2+(-\mathrm{disc}/4)\in\mathbb Q_{>0}$ — an **exact positive rational**! Code `prim_q = -2*sp.re(sp.polylog(2, t/a_r, evaluate=False)) + sp.log(abs_a2)*log_t` (note `sp.re(...)` is principal real part `Re`).
    Along real $u\in(a,bb)$ with real $t=u-u_p$, the complex argument $z(u)=t/a_r=\frac{t\,\overline{a_r}}{|a_r|^2}$ has imaginary part
    $$\operatorname{Im}(z(u))=\frac{-t\,\operatorname{Im}(a_r)}{|a_r|^2}\ne0\qquad\text{for all }u\in(a,bb)$$
    (since $t\ne0$ and $\operatorname{Im}(a_r)\ne0$ and $|a_r|^2>0$). Points on the branch cut `[1, ∞)` are real (`Im = 0`), so $z(u)$ **never touches `[1, ∞)`** anywhere on `(a,bb)`, nor equals `0` (`t ≠ 0`). Hence `Li_2(z(u))` is single-valued and analytic along the entire path. Using $\operatorname{Re}(\operatorname{Log}w)=\ln|w|$ for all $w\ne0$ (true for principal `Log` because `Log(w) = ln|w| + i Arg(w)` with real `Arg(w)`), and real-linearity/continuity of `Re` commuting with real differentiation $\frac{d}{du}=\lim_{h\in\mathbb R,\,h\to0}\frac1h[\cdot]$, we get:
    $$\frac{d}{du}\Big[-2\operatorname{Re}\operatorname{Li}_2\Big(\frac{t}{a_r}\Big)\Big]=-2\operatorname{Re}\Big(-\frac{\operatorname{Log}(1-t/a_r)}{t/a_r}\cdot\frac{1}{a_r}\Big)=\frac{2}{t}\operatorname{Re}\operatorname{Log}\Big(1-\frac{t}{a_r}\Big)=\frac{2}{t}\ln\Big|1-\frac{t}{a_r}\Big|.$$
    Adding the derivative of $\ln(|a_r|^2)L_t(u)$, which is $\frac{\ln(|a_r|^2)}{t}$ (since `abs_a2` is positive rational so `sp.log(abs_a2)` is real constant $\ln|a_r|^2$), and multiplying by $t\ne0$ gives
    $$2\ln\Big|1-\frac{t}{a_r}\Big|+\ln(|a_r|^2)=\ln\Big(|a_r|^2\cdot\Big|1-\frac{t}{a_r}\Big|^2\Big)=\ln\Big(|a_r|^2\Big(1-\frac{t}{a_r}\Big)\overline{\Big(1-\frac{t}{a_r}\Big)}\Big).$$
    Cleaner via complex modulus multiplicativity $|zw|=|z||w|$: $|a_r|^2|1-t/a_r|^2=(|a_r|\cdot|1-t/a_r|)^2=|a_r(1-t/a_r)|^2=|a_r-t|^2$. Now compute the complex number
    $$a_r-t=(\rho-u_p)-(u-u_p)=\rho-u,$$
    so $|a_r-t|^2=|\rho-u|^2=(\rho-u)\overline{(\rho-u)}=(u-\rho)(u-\bar\rho)=u^2-(\rho+\bar\rho)u+\rho\bar\rho=u^2+pu+q=Q(u)$ (since $\rho+\bar\rho=-p$ and $\rho\bar\rho=(-p/2)^2+(\sqrt{-\mathrm{disc}}/2)^2=p^2/4-\mathrm{disc}/4=q$). Therefore
    $$\mathrm{prim}_Q'(u)=\frac{1}{t}\ln(|a_r-t|^2)=\frac{\ln Q(u)}{t}=\frac{\ln(sQ\,Q(u))}{t}$$
    on all of `(a,bb)`. Since $Q(u)>0$ real, $\ln Q$ is real. This is the sole origin of `re(polylog(2, ...))` terms (and of `I` inside their arguments) in the final answer.

  Combining all degree-1 and degree-2 `prim_Q` terms with their multiplicities `mQ` and factor `1/d1`, together with `R_lin * ln(lc_P)`, yields `partB_p` integrating $E_{\mathrm{rem}}\ln P_4(u)/d_w(u)$ on `(a,bb)`. Adding `partA_p` and multiplying by `1/2` gives Piece B1's exact derivative $\frac12 w(u)\ln P_4(u)$.

*Piece B2 (`-w(u) ln|d_w(u)|`):*
- If `deg d_w == 0`: `d_w` is a nonzero rational constant, `w = num_w/d_w` has constant denominator, and code's `prim_d = primitive_rat_on_interval(w, 1, a, bb)` — careful: code calls `primitive_rat_on_interval(w, sp.Integer(1), a, bb)` passing `w` (already the rational expression `num_w/den_w`) as numerator `R_expr` and `1` as `P_expr`. Check `partial_fractions_over_Q(R_expr=w, P_expr=1)`: `Rp = sp.Poly(sp.expand(w), u, domain='QQ')` — if `dw_p.degree() == 0` then `w` is a polynomial (division by nonzero constant `d_w` clears denominator!) so `sp.Poly(w, u, domain='QQ')` succeeds, `q = w`, `r = 0`, `primitive_rat_on_interval` returns `sp.integrate(w, u)` whose derivative is `w` on `R`. Multiplying by `-log(Abs(den_w))` (constant real since `|d_w|>0`) gives derivative `-w(u)*ln|d_w|`.
- If `deg d_w == 1`: let `Ld = ln(sD*d_w)` (code `Ld = sp.log(sD*den_w)`), with `sD*d_w > 0` on `(a,bb)` so `Ld = ln|d_w|` on `(a,bb)` and `Ld' = (sD*d_1)/(sD*d_w) = d_1/d_w = 1/t` (since `d_w = d_1*t`). Code sets `Qq = sp.integrate(q_expr, u)` (`Qq' = q` polynomial quotient of `w`) and `prim_T3a = Qq*Ld - primitive_rat_on_interval(Qq*d1, den_w, a, bb)`. By L12 (denominator `den_w` root-free on `(a,bb)`), the subtracted primitive has derivative `Qq*d1/d_w` on `(a,bb)`. Hence
  $$\mathrm{prim}_{\mathrm{T3a}}'=q\cdot\mathrm{L}d+Qq\frac{d_1}{d_w}-Qq\frac{d_1}{d_w}=q(u)\ln|d_w(u)|.$$
  And `prim_T3b = E_rem * Ld**2 / (2*d1)` differentiates to $\frac{E_{\mathrm{rem}}}{2d_1}\cdot2\,\mathrm{L}d\cdot\frac{d_1}{d_w}=\frac{E_{\mathrm{rem}}}{d_w(u)}\ln|d_w(u)|$. Summing and negating (`-(prim_T3a + prim_T3b)` in code) gives derivative $-\big(q(u)+\frac{E_{\mathrm{rem}}}{d_w(u)}\big)\ln|d_w(u)|=-w(u)\ln|d_w(u)|$, which is Term B2. Exact.

*Piece C (`H(u)*atan(M(u))`):*
`H(u) = sigma*cr(u)/b` is a linear polynomial in `u` with rational coefficients, and `QH = sp.integrate(H, u)` satisfies `QH'(u) = H(u)` on all of $\mathbb R$. `Dm = den_w*H = d_w*H` is a polynomial in `Q[u]` with `Dm(u) != 0` on `(a,bb)` (product of `d_w ≠ 0` and `H > 0`). With `Nm = num_w` and `M = Nm/Dm` (note `M = Nm/Dm = w/H`, and code writes `M = Nm/Dm` — exact), quotient rule gives `M' = (Nm'*Dm - Nm*Dm')/Dm^2 = dM_num/Dm^2` where `dM_num = sp.expand(sp.diff(Nm, u)*Dm - Nm*sp.diff(Dm, u))` (polynomial in `Q[u]`). Using the verified polynomial identity `Dm^2 + Nm^2 = P4` we have `1 + M^2 = (Dm^2 + Nm^2)/Dm^2 = P4/Dm^2` on `(a,bb)` (where `Dm ≠ 0`). Hence on `(a,bb)`:
$$\frac{d}{du}\operatorname{atan}(M(u))=\frac{M'(u)}{1+M(u)^2}=\frac{dM_{\mathrm{num}}/D_m^2}{P_4/D_m^2}=\frac{dM_{\mathrm{num}}(u)}{P_4(u)}.$$
Therefore `prim_atan = QH*atan(M) - primitive_rat_on_interval(QH*dM_num, P4, a, bb)` differentiates on `(a,bb)` to
$$H(u)\operatorname{atan}(M(u))+QH(u)\frac{dM_{\mathrm{num}}(u)}{P_4(u)}-QH(u)\frac{dM_{\mathrm{num}}(u)}{P_4(u)}=H(u)\operatorname{atan}(M(u)),$$
using Lemma L12 for `primitive_rat_on_interval` with denominator `P4` (proven `P4 > 0` on `(a,bb)` and factoring into degrees 1 and 2 only, verified by code). This is Term C.

Summing Pieces A + B1 + B2 + C gives `G = sum(prims)` in `boundary_prim_subinterval`, with `G_B'(u) = Phi(u, B(u))` on all of `(a,bb)` — **derivative identity proved**.

It remains to prove `G_B` has finite one-sided limits at `a^+` and `bb^-` (and consequently `G_R - G_L` satisfies L11(2)). We prove directly that the **outer integrand `Phi(u, B(u))` itself has finite limits at `u → a^+` and `u → bb^-`** and is bounded on `(a,bb)`; then since `G_B'(u) = Phi(u,B(u))` on `(a,bb)` and `G_B(u) = G_B(c) + ∫_c^u Phi(t,B(t)) dt` for `c, u` inside `(a,bb)` (FTC on `[c,u]` where `Phi(t,B(t))` is continuous), boundedness of `Phi(t,B(t))` by `M_h` near endpoints makes `G_B` Cauchy as `u → a^+` (`|G_B(u_2)-G_B(u_1)| ≤ M_h|u_2-u_1|`), proving finite limits `G_B(a^+), G_B(bb^-)` exist (and equal `G_B(c) + ∫_a^c Phi(t,B(t)) dt` etc.). So it suffices to show `Phi(u, B(u))` has a finite limit at each endpoint `u* ∈ {a, bb}`:

Set $S(u)=\Delta(u,B(u))=b\,w(u)^2+\frac{c_{\mathrm r}(u)^2}{b}$ and $w(u)=B(u)-m(u)$, for $u\in(a,bb)\subset(u_a,u_b)$. Since $B$ is bounded in $[0,1]$ and $m$ is bounded on $[u_a,u_b]$, both $w(u)$ and $S(u)$ are bounded rational functions on `(a,bb)` (note `cr` is polynomial, `m` polynomial, `B` Möbius/constant — `S(u)` is a rational function of `u` because `w` and `cr` are rational in `u`!). A bounded rational function on an open interval `(a,bb)` has finite limits at both endpoints `a^+` and `bb^-`: write $w=W_1(u)/W_2(u)$ in lowest terms over $\mathbb Q[u]$; if $W_2(u^*)=0$ at an endpoint `u*`, then since $W_1(u^*)\ne0$ (lowest terms) L'Hôpital or factor `u-u*` shows $|w(u)|\to+\infty$ as `u → u*` from inside `(a,bb)`, contradicting boundedness of `w` on `(a,bb)` (if `u*` is a double root of `W_2` still `W_2(u*)=0` and `|w| ∼ C/|u-u*|^k → ∞`). Hence `W_2(u*) ≠ 0`, so `w(u*) := lim_{u→u*} w(u) = W_1(u*)/W_2(u*)` exists and is finite. Likewise `cr(u*)` is finite (polynomial), so `S(u) → S(u*) = b w(u*)^2 + cr(u*)^2/b ≥ 0` finite.
- If `S(u*) > 0`: `ln S(u) → ln S(u*)` finite (continuity of real log at positive argument), `atan` argument `bw/cr` — if `cr(u*) ≠ 0` then `atan(bw/cr) → atan(bw(u*)/cr(u*))` finite; if `cr(u*) = 0` then `|(cr/b) atan(bw/cr)| ≤ (π/(2b))|cr(u)| → 0` (using `|atan x| ≤ π/2` for all real `x`) so the `atan` term tends to `0` regardless. Either way `Phi(u,B(u))` has a finite limit at `u*`.
- If `S(u*) = 0`: then `w(u) → 0` and `cr(u) → 0` (since `0 ≤ b w^2 ≤ S → 0` and `cr^2/b ≤ S → 0`). As above `-w → 0` and `|(cr/b)atan(bw/cr)| ≤ (π/(2b))|cr| → 0`. For the log term: `S(u)` is a nonnegative rational function on `(a,bb)` with `S(u*)=0` and `S` bounded. Write `S = \tilde N/\tilde D` in lowest terms; `S` bounded implies `\tilde D(u*) ≠ 0` (else `|S| → ∞`). Then `\tilde N(u*) = 0`. Let $k=\operatorname{ord}_{u^*}(\tilde N)\ge1$ be the integer order of vanishing of $\tilde N$ at $u^*$ (finite because $\tilde N\not\equiv0$: indeed $S(u)\ge c_{\mathrm r}(u)^2/b>0$ for every $u\in(a,bb)$ by L13 item 1, since $u^*\in\{a,bb\}\subset[u_a,u_b]$ and $u\in(a,bb)\subset(u_a,u_b)$). Since $\tilde D(u^*)\ne0$, writing the one-sided interior neighborhood of $u^*$ as $I_*=(u^*,u^*+\delta)$ for $u^*=a$ (or $I_*=(u^*-\delta,u^*)$ for $u^*=bb$), we can write $S(u)=|u-u^*|^{k}H(u)$ on $I_*$, where $H(u)$ is a rational function with finite nonzero limit $H(u^*)$ at $u^*$ and $H(u)>0$ on $I_*$ because $S(u)>0$ on $I_*$ (this holds for every integer $k\ge1$, regardless of parity, since we only take the one-sided interval $I_*$). Also $b\,w(u)^2\le S(u)=O(|u-u^*|^{k})$ gives $|w(u)|=O(|u-u^*|^{k/2})$ with $k/2\ge\tfrac12>0$. Therefore, setting $x=|u-u^*|\to0^+$,
  $$\Big|\frac{w(u)}{2}\ln S(u)\Big|\le C\,x^{k/2}\Big(k|\ln x|+\big|\ln H(u)\big|\Big)\longrightarrow 0\quad\text{as }u\to u^*,$$
  because $\lim_{x\to0^+}x^{p}|\ln x|=0$ for every real $p>0$ (with $y=x^p\to0^+$, $x^p\ln x=\frac1p\,y\ln y$, and $\lim_{y\to0^+}y\ln y=0$ by L'Hôpital's rule applied to $\frac{\ln y}{1/y}$: derivative ratio $\frac{1/y}{-1/y^2}=-y\to0$) and $\ln H(u)\to\ln H(u^*)$ is finite. Hence the log term tends to `0` and `Phi(u,B(u)) → 0`, a finite limit!

Thus every hypothesis of Lemma L11(2) holds for `G_R - G_L` on `(a,bb)`, and `eval_interval_of_prim(GR - GL, a, bb)` — which computes exact one-sided limits from inside the interval whenever direct substitution is singular or indeterminate, and exact direct substitution otherwise (and for `polylog` terms direct substitution equals the one-sided limit by the continuity argument in Section 4.4.4 below) — **equals the exact definite integral $\int_a^{bb}\big(\Phi(u,R(u))-\Phi(u,L(u))\big)\,du = \int_a^{bb}\int_{L(u)}^{R(u)}\ln|P_i(u)-Q_j(v)|\,dv\,du$**. $\blacksquare$

#### 4.4.4 Continuity of `polylog` Terms at Endpoints and Exact Antiderivative Cleanliness (Lemma L15)

**Lemma L15 (Dilogarithm branch-cut safety, derivative identity, and endpoint continuity of `polylog` terms).** (a) Principal $\operatorname{Li}_2$ is analytic on $\mathbb C\setminus[1,\infty)$, satisfies $\frac{d}{dz}\operatorname{Li}_2(z)=-\frac{\operatorname{Log}(1-z)}{z}$ on $\mathbb C\setminus[1,\infty)$, is real-valued on $(-\infty,1)$, is continuous on $(-\infty,1]$, and principal $\operatorname{Log}$ satisfies $\operatorname{Re}\operatorname{Log}w=\ln|w|$ for every $w\ne0$. (b) Every `Li_2` argument appearing in the outer primitives of Lemma L14 stays off the branch cut $[1,\infty)$ for all $u\in(a,bb)$ (proved in L14 Piece B1 and restated below). (c) Every `polylog` term `t_poly` in $G_B$ has a finite one-sided limit at $pt\in\{a,bb\}$ as $u\to pt$ from inside $(a,bb)$, equal to `t_poly.subs(u, pt)`. Consequently, `eval_interval_of_prim` evaluating `polylog` terms by direct substitution is exact.

**Proof of part (a): derivative and branch-cut facts for principal $\operatorname{Li}_2$ (used in Lemma L14 and Theorem D4).** By definition $\operatorname{Li}_2(z)=\sum_{n\ge1}z^n/n^2$ on $|z|\le1$ (absolutely convergent by comparison with $\sum 1/n^2$) and its principal analytic continuation to $\mathbb C\setminus[1,\infty)$. For $|z|<1$ termwise differentiation is justified by uniform convergence of the derived series on compact subdisks of $\{|z|<1\}$: $\frac{d}{dz}\sum_{n\ge1}z^n/n^2=\sum_{n\ge1}z^{n-1}/n=\frac1z\sum_{n\ge1}z^n/n=-\frac{\operatorname{Log}(1-z)}{z}$, where the last equality uses the Taylor series $-\operatorname{Log}(1-z)=\sum_{n\ge1}z^n/n$ valid for $|z|<1$ (principal `Log` because for $|z|<1$, $1-z$ lies in right half-plane $\operatorname{Re}(1-z)>0$ so principal $\operatorname{Arg}(1-z)\in(-\pi/2,\pi/2)$ matches real log on positive real axis). Both $\frac{d}{dz}\operatorname{Li}_2(z)$ and $-\operatorname{Log}(1-z)/z$ are analytic on the connected domain $\mathbb C\setminus[1,\infty)$ (note $1-z\notin(-\infty,0]$ iff $z\notin[1,\infty)$, so principal $\operatorname{Log}(1-z)$ is analytic exactly on $z\in\mathbb C\setminus[1,\infty)$), and they agree on non-discrete set $\{|z|<1\}$, hence agree everywhere on $\mathbb C\setminus[1,\infty)$ by the identity theorem. Also principal $\operatorname{Log}w$ satisfies $\operatorname{Re}\operatorname{Log}w=\ln|w|$ for every complex $w\ne0$ (definition $\operatorname{Log}w=\ln|w|+i\operatorname{Arg}w$ with $\operatorname{Arg}w\in(-\pi,\pi]\subset\mathbb R$; on cut excluded $[1,\infty)$ for $1-z$ we have $1-z\notin(-\infty,0]$ so $\operatorname{Arg}\in(-\pi,\pi)$ real and imaginary part irrelevant for `Re`). Finally $\operatorname{Li}_2$ is continuous on $(-\infty,1]$: analytic on $(-\infty,1)$ and continuous at $z=1$ by uniform convergence of power series on $[-1,1]$ via Weierstrass M-test (`1/n^2` summable). Real-valuedness of `Li_2` on all real $z<1$ follows by Schwarz reflection (`Li_2(\bar z) = overline{Li_2(z)}` analytic on symmetric domain `C \ [1,∞)`) and agreement with real series on `(-1,1)` (also stated in Theorem D4).

**Proof of parts (b) and (c): branch-cut avoidance along paths and endpoint continuity of `t_poly` (why `t_poly.subs(u, pt)` without limit is exact).** Part (b) was proved inside Lemma L14 Piece B1: for degree-1 factors with $X(u)=t/a_r$ affine, $X(u)\ne1$ on $(a,bb)$, so either $X(u)<1$ throughout (`gt1=False`, `Li_2(X)` argument in $(-\infty,1)$) or $X(u)>1$ throughout (`gt1=True`, `Li_2` argument $1/X(u)\in(0,1)$); for degree-2 factors $\operatorname{Im}(t/a_r)\ne0$ on $(a,bb)$, so $t/a_r\notin[1,\infty)$. It remains to prove part (c), which also completes the endpoint-continuity justification for `t_poly.subs(u, pt)`. In `G_B` the only `polylog` atoms come from `prim_Q` in Piece B1 and have arguments `X(u) = (u-u_p)/a_r` (degree-1 `Q`, `a_r ≠ 0` rational) or `z(u) = (u-u_p)/a_r` (degree-2 `Q`, `a_r` complex algebraic with `Im(a_r) ≠ 0`), both **affine linear in `u`** with coefficients independent of `u`. At any finite endpoint `pt ∈ {a, bb}`:
- Degree 1, `gt1=False` (`X(u) < 1` on `(a,bb)`): `X(pt)` is a finite real number and `X(pt) ≤ 1` (limit of strict inequality `X(u) < 1` as `u → pt` inside `(a,bb)` gives non-strict `≤ 1`). Principal `Li_2` is continuous on `(-∞, 1]` — analytic on `(-∞,1)` and at `z=1` continuous because power series `Li_2(z) = sum_{n≥1} z^n/n^2` converges uniformly on `[-1,1]` by Weierstrass M-test (`|z^n/n^2| ≤ 1/n^2` and `sum 1/n^2 < ∞`), so continuous on `[-1,1]` including `z=1` (and analytic continuation from `(-1,1)` to `(-1,1]` matches). Hence `Li_2(X(u)) → Li_2(X(pt))`, finite.
- Degree 1, `gt1=True` (`X(u) > 1` on `(a,bb)`): `X(pt)` finite and `X(pt) ≥ 1`, so `1/X(pt) ∈ (0,1] ⊆ (-∞,1]` where `Li_2` is continuous, and `ln X(u) → ln X(pt)` finite since `X(pt) ≥ 1 > 0` (`ln` continuous at positive `X(pt)`). Hence `F(X(u)) → F(X(pt))` finite, equal to `Fx.subs(u, pt)` (`log(X(pt))` with `X(pt) ≥ 1 > 0` is finite positive/rational-real log — never `log(0)`).
- Degree 2 complex pair: `z(u) = t/a_r` with `Im(z(u)) = -t(u) Im(a_r)/|a_r|^2`, an affine linear function of `u` that is never `0` on `(a,bb)` (`t ≠ 0`). At endpoint `pt`, either `Im(z(pt)) ≠ 0` — then `z(pt)` is non-real so `z(pt) ∉ [1,∞)` and `Li_2` is analytic (hence continuous) at `z(pt)` — or `Im(z(pt)) = 0`, which for affine linear `Im(z(u))` forces `t(pt) = pt - u_p = 0` (`Im(a_r) ≠ 0`), hence `z(pt) = 0`, and `0 ∉ [1,∞)` where `Li_2` is analytic (`Li_2(0)=0`). In **all cases** `z(pt) ∈ C \ [1,∞)` and `z(pt)` is finite, so `Li_2(z(u)) → Li_2(z(pt))` finite. Direct substitution `polylog(2, z(pt))` (`evaluate=False` keeps exact symbolic constant) is therefore the exact limit value of that term at `pt`.

In all three cases `t_poly` is continuous from inside `(a,bb)` at `pt` with finite value `t_poly.subs(u, pt)`. Together with parts (a) and (b), this proves Lemma L15. $\blacksquare$

**Cleanliness of cell integrals and exact J_0 formulas (completing Section 4.4).** `run_all_exact_v2.py` asserts for every one of the 389 cells that `I0` and `I1` have no free symbols and contain no `Float`, `Integral`, `Sum`, `Product`, `Limit`, `Derivative`, `RootOf`, `CRootOf`, `AccumulationBounds`, `nan`, `zoo`, `oo` nodes (`bad` list empty, `ok=True` for all 389 cells — clean run summary `ok=389/389` and `assembly_exact_certificate` checks `r['ok'] is True and r['bad'] == []`).

**Exact area integrals `J_0` (`cell_I0_val`).** `cell_I0_val` computes `R_c(u) - L_c(u)` term by term: for a constant bound `c`, `c*(ub-ua)` (exact rational `∫_{ua}^{ub} c\,du`); for a Möbius bound `(al*u+be)/(ga*u+de)`, `int_rational_def(numer, denom, ua, ub)` = `eval_interval_of_prim(primitive_rat_on_interval(numer, denom, ua, ub), ua, ub)`. By Lemma L12 the primitive differentiates to the bound on `(ua,ub)` (denominator root-free on open slab by L10). Explicitly, for a Möbius bound $(\alpha u+\beta)/(\gamma u+\delta)$ with $\gamma\ne0$, partial fractions give $\frac{\alpha u+\beta}{\gamma u+\delta}=\frac{\alpha}{\gamma}+\frac{\beta\gamma-\alpha\delta}{\gamma^2}\cdot\frac{\gamma}{\gamma u+\delta}$, whose exact primitive on `(ua,ub)` is $\frac{\alpha}{\gamma}u+\frac{\beta\gamma-\alpha\delta}{\gamma^2}\ln(s_\gamma(\gamma u+\delta))$ with constant sign $s_\gamma\in\{+1,-1\}$ making $s_\gamma(\gamma u+\delta)>0$ on `(ua,ub)` (and for $\gamma=0$, $(\alpha u+\beta)/\delta$ integrates to the polynomial $\frac{\alpha}{2\delta}u^2+\frac{\beta}{\delta}u$). On `(ua,ub)` the bound satisfies `0 ≤ B(u) ≤ 1` (proved in L10 Step C), so Lemma L11(1) applies (`|B| ≤ 1` and finite continuous extension to `[ua,ub]`): `F(ub^-) - F(ua^+)` equals `∫_{ua}^{ub} B(u) du` exactly. Subtracting the `L_c` integral from `R_c` integral gives exact `J_{0,c}`. (Constants differing by additive integration constants cancel in `F(ub^-) - F(ua^+)` because `F` is a single function continuous on `(ua,ub)` with limits at both ends — for two functions differing by constant `C` on `(ua,ub)`, their limits differ by `C` at both ends so the difference of limits is unchanged.)

Combining diagonal values (Lemma L5) with off-diagonal `J_{0,c}, J_{1,c}` and multiplying by exact arc-length weights `ell_i ell_j = sqrt(L2_i * L2_j)` yields exact symbolic expressions for all 389 cell contributions to `D` and `N`. In `exact_cells_v2.json` these are stored as strings `sI0`, `sI1`.

### 4.5 Exact Assembly of $N$ and $D$ (Lemma L16) and Exact Real-Valuedness/Well-Definedness of the Final Answer (Theorem D4)

**Lemma L16 (Exact ring assembly and symbolic equality certificate).** Let $I_{0,c}^{\mathrm{sym}}, I_{1,c}^{\mathrm{sym}}$ be the exact symbolic expressions `sI0, sI1` computed above for the 389 cells, and set
$$D_{\mathrm{sum}}=\sum_{c=1}^{389}\sqrt{L_{2,i_c}L_{2,j_c}}\;I_{0,c}^{\mathrm{sym}},\qquad N_{\mathrm{sum}}=\sum_{c=1}^{389}\sqrt{L_{2,i_c}L_{2,j_c}}\;I_{1,c}^{\mathrm{sym}}.$$
The strings `D_compact` (2,500 characters) and `N_compact` (40,524 characters) produced by `combine_compact.py`, and `answer_compact_v1` $= $ `f"({N_compact})/({D_compact})"` (43,029 characters), satisfy:
1. `answer_compact_v1` is byte-identically equal to `f"({N_compact})/({D_compact})"`, i.e. `'(' + N_compact + ')/(' + D_compact + ')'` with no line breaks and no omitted characters.
2. The pure commutative-ring expansions of `D_compact - D_sum` and `N_compact - N_sum` are both structurally equal to exact `Integer(0)`, using only ring identities (distributivity of multiplication over addition and $x^a x^b = x^{a+b}$ for algebraic bases), **never** logarithm identities and **never** numerical equality tests.

*Proof.* We prove (2) mathematically and note it is also verified independently by exact symbolic ring expansion in `verify_assembly_exact.py`.

In `combine_compact.py`, each cell's `I0_ex`/`I1_ex` (`sp.sympify(r['sI0'])`) is expanded at the top level only: `sp.expand(expr, mul=True, log=False, power_exp=False, power_base=False, deep=False)`. With `log=False, power_exp=False, power_base=False, deep=False`, SymPy expands only multiplication over addition at the top level (`(A+B)*C → A*C + B*C` and products of sums of outer factors) without rewriting inside `log`, `atan`, `polylog`, `re`, `sqrt` arguments. Every resulting additive term `t` is a finite product of factors `f` (`t.args` if `Mul` else `(t,)`). The weight `w = sqrt(L2_i*L2_j)` is decomposed into rational factors (`w_rat`, a rational number since `sqrt` of integer factorizations like `sqrt(16)=4` get simplified, or rational parts) and non-rational factors (`w_nonrat`, e.g. `sqrt(2)*sqrt(5)` or `sqrt(10)`). `process_clean` forms for each term `t` an exact rational coefficient `coeff` (product of `w_rat` and all rational factors `f.is_Rational` of `t`) and a basis tuple `key` consisting of the sorted non-rational factors of `w` together with all non-rational factors of `t` (sorted by `sp.sstr` for deterministic canonical order), accumulating `groups[key] += coeff` over all 389 cells separately for `D` and `N`. Terms with `coeff == 0` (exact rational zero) are skipped.

Why is this exact over the commutative ring of functions? Every non-rational factor `f` in `t` and `w_nonrat` is treated as an indeterminate generator of a polynomial ring over `Q`. For any commutative ring `R` and finite set of generators `{g_α}`, the map sending a formal product `c * ∏ g_α` (with `c ∈ Q`) to `(c, multiset{g_α})` and collecting like basis monomials `∑_m c_m e_m ↦ ∑_m (∑_{basis(e_m)=β} c_m) β` is a **ring homomorphism identity** (collecting like terms in a polynomial ring over a commutative ring). Because `sqrt(a)*sqrt(b) = sqrt(a*b)` holds for `a,b > 0` (all `L2_i > 0` and all square roots here are positive real roots of positive integers — in particular `sqrt(x)^2 = x` and `sqrt(x)*sqrt(y) = sqrt(x*y)` for `x,y > 0` hold unconditionally without absolute-value caveats!), representing `sqrt(L2_i*L2_j)` as a product of positive-real `sqrt` factors and treating identical `sqrt` factors as equal basis elements is exact equality of positive real algebraic numbers (and SymPy's `evaluate=True` canonicalizes `sqrt(n)` consistently when re-parsed). Grouping identical basis products and summing their exact rational coefficients is therefore an exact algebraic rearrangement of finite sums of products. Writing each nonzero group `(coeff)*(factor1)*(factor2)...` (parenthesized factors prevent precedence ambiguity; rational coefficients written by `sp.sstr(coeff)` like `-7/16` or `3`) and joining with `+` inside outer parentheses gives a SymPy-parseable string `D_compact` equal to `D_sum` and `N_compact` equal to `N_sum` wherever defined. `verify_assembly_exact.py` independently re-parses `D_compact.txt`, `N_compact.txt` from scratch and computes
`sp.expand(D_comp - D_sum, mul=True, log=False, power_exp=True, power_base=True, deep=True)` and analogously for `N`, obtaining **exact `Integer(0)`** for both (clean-run `assembly_exact_certificate.json`: `D_difference_after_pure_ring_expansion_is_zero: true`, `N_difference_after_pure_ring_expansion_is_zero: true`, `cells_matched_one_to_one: 389`, `status: PASS`). Here `power_exp=True, power_base=True` merge only powers of identical bases (`x^a x^b = x^{a+b}` for our positive real `sqrt` bases — exact since positive bases never have branch cuts for integer/half-integer powers with equal bases: for positive real $x>0$, $x^p x^q = x^{p+q}$ holds for all real $p,q$ by definition $x^p=e^{p\ln x}$!) and `log=False` forbids expanding or contracting logarithms of products. Since every generator factor in `D_compact` is identical (as a parsed SymPy subexpression) to a generator in `D_sum` after expansion, pure distributive expansion and like-term collection prove formal polynomial identity in those common subexpression generators — hence **exact equality of real numbers wherever the common generators are real numbers** (proved for all of them in Theorem D4 next).

Finally, `answer_compact_v1.txt` is literally constructed as `f"({N_str})/({D_str})"`, so as a string it is `'(' + N_compact + ')/(' + D_compact + ')'` — length `1 + 40524 + 3 + 2500 + 1 = 43029` characters (`len(')/(') == 3`), matching `D_compact` 2,500 chars and `N_compact` 40,524 chars. By field arithmetic for real numbers, since `D > 0` (proven nonzero below — and already bounded below by 202 mathematically in Lemma L2!), `(N)/(D)` equals `N / D`. Hence the single rational expression `(N_compact)/(D_compact)` is **exactly equal** to the conditional expectation `N/D = E[ln|PQ| | A]`. $\blacksquare$

**Theorem D4 (Domain Certificate D4 — exact well-definedness and real-valuedness of the 43,029-character final expression).** Let `E_expr` be the expression parsed from the `FINAL ANSWER:` line of `submission.txt` by SymPy `parse_expr` with `ALLOWED_NAMES` and `standard_transformations`, `evaluate=True` (the exact same parser configuration used by `grade_short`). Then:
1. `E_expr` denotes a **well-defined, finite, real number** (no undefined point, no branch-cut crossing, no division by zero, no non-real value).
2. Specifically, every leaf function call in `E_expr` is of one of the following five exact types (counts verified by exact AST inspection in `verify_expression_exact_leaves.py`, which uses **zero floating-point arithmetic in any PASS/FAIL check**):
   - **`sqrt` (`Pow` with exponent `1/2`):** all **24** such `Pow` nodes have base an exact rational number $>0$ (ordinary positive real square root);
   - **`log`:** all **171** distinct `log` atoms have argument an exact rational number $>0$ (ordinary real natural logarithm; range check — all arguments are specific positive rationals, smallest/largest can be read from expression, none equals 0 or negative or non-rational);
   - **`atan`:** all **57** distinct `atan` atoms have argument an **exact rational number** (principal real `atan` on `Q`, values in $(-\pi/2,\pi/2)$);
   - **unwrapped `polylog`:** all **28** `polylog` atoms outside `re(...)` have order $2$ and exact rational argument $z\in[-13/3,\,-3/13]\subset(-\infty,1)$ (minimum $-13/3$, maximum $-3/13$, exact rational bounds), where principal $\operatorname{Li}_2(z)$ is real-valued and analytic;
   - **`re(polylog(2, z))`:** all remaining **44** `polylog` atoms occur **directly** as the sole argument of one of the 44 `re` atoms (`re(polylog(2, z))`), with order $2$ and argument $z$ an **exact Gaussian rational** $z=a+b\,I$ with $a,b\in\mathbb Q$ (`z.as_real_imag()` returns exact `Rational` components) such that $z$ is **not** on the principal branch cut $[1,\infty)$ (i.e., not $(b=0 \text{ and } a\ge1)$; verified for all 44: `on_cut` count $=0$). For such $z$, principal `Li_2(z)` is a well-defined single-valued complex number and `re(...)` is its real part — manifestly real.
3. All **67** `Pow` nodes in the parsed expression are partitioned into exactly three classes (no other `Pow` exists):
   - 24 with exponent $1/2$ and exact rational base $>0$ (positive real square roots);
   - 42 with integer exponent $2$ whose bases are real-valued (`log(rational > 0)**2` — squares of real numbers, always well-defined real numbers even if base were negative, though here `log` of positive rational);
   - **exactly 1** with exponent $-1$, whose base is the denominator $D$ itself (we verify `expr * base` expands to a numerator expression containing no `Pow(..., -1)` and matches the assembled `N/D` structure). This unique denominator base is a real-valued expression whose **rigorous exact rational interval evaluation** (`Fraction` interval arithmetic with exact rational Taylor-remainder bounds for `ln` and `isqrt` bounds for `sqrt`, outward rounding at $10^{-60}$ to exact fractions) lies in the interval
     $$[lo,\;hi]=[854.032953102220647707924698501386610720977410755715044751569042,\;854.032953102220647707924698501386610720977410755723939715890481]$$
     where $lo$ and $hi$ are the exact rationals (terminating decimals shown, equal to the exact fractions with denominators $5\cdot10^{59}$ and $10^{60}$ respectively) recorded in `expression_exact_leaves_certificate.json` (verbatim JSON in Section 5.4):
     $$lo=\frac{427016476551110323853962349250693305360488705377857522375784521}{500000000000000000000000000000000000000000000000000000000000},\qquad
     hi=\frac{854032953102220647707924698501386610720977410755723939715890481}{1000000000000000000000000000000000000000000000000000000000000},$$
     with exact width $hi-lo=\frac{8894964321439}{10^{60}}\approx8.894964321439\times10^{-48}$, which is strictly positive and excludes `0` by a huge margin (`D ≈ 854.032953...`, consistent with and independently strengthening Lemma L2's hand proof `D ≥ 202`).
4. Every `I` (`ImaginaryUnit`) occurrence lies strictly inside the argument `z` of a `polylog(2, z)` within `re(polylog(2, z))` (replacing all `re(...)` subtrees by fresh symbols leaves **0** occurrences of `I`; inside each `re(polylog(2,z))` all `I` occurrences are inside `z` — verified counts 0 and 0). No other non-real constant or operation appears: AST node types present are exactly `{Add, Half, ImaginaryUnit, Integer, Mul, NegativeOne, One, Pi, Pow, Rational, atan, log, polylog, re}`, with `Pi` equal to real $\pi$, `Half/One/NegativeOne/Integer/Rational` exact rationals, no `Float`, no `Symbol`/free symbols (`free_symbols` empty), no `Abs` or `im` or unevaluated `Integral/Sum/Limit/Derivative/RootOf/Piecewise`, and no `oo/-oo/zoo/nan`.

*Proof of Theorem D4.* The checks listed are decidable finite predicates evaluated exactly by `verify_expression_exact_leaves.py` (in the bundle at `scripts/verify_expression_exact_leaves.py`; actual clean-run PASS output is given in Section 5.4 and stored at `reproduced_clean_run/out/expression_exact_leaves_certificate.json`). We prove mathematically why they imply conclusions (1)–(4):

- **Rational constants:** every `Rational`/`Integer` node is an exact rational $p/q$ with $q\ne0$ (SymPy `Rational` constructor enforces $q\ne0$ and reduces to lowest terms; division by zero at parse time would raise `ZeroDivisionError` and halt, not silently succeed). All are real. `Pi` is real $\pi>0$.
- **Square roots:** for rational $x>0$, positive square root $\sqrt x$ exists uniquely in $\mathbb R_{>0}$ by completeness of $\mathbb R$ (least upper bound of $\{y\in\mathbb R:y\ge0,\,y^2\le x\}$) and is a well-defined real number.
- **Logarithms:** for rational $x>0$, the natural logarithm $\ln x=\int_1^x \frac{dt}{t}$ is a well-defined real number (integrand $1/t$ continuous on interval between $1$ and $x$ not containing $0$ since $x>0$ and $1>0$). No complex logarithm branch is involved.
- **Arctangents:** for rational $x\in\mathbb Q$, principal real $\operatorname{atan}(x)$ is the unique $\theta\in(-\pi/2,\pi/2)$ with $\tan\theta=x$; it exists uniquely because $\tan:(-\pi/2,\pi/2)\to\mathbb R$ is continuous with limits $\mp\infty$ at endpoints and strictly increasing derivative $\sec^2\theta>0$. Well-defined real.
- **Unwrapped dilogarithms `Li_2(z)` with rational $z\in[-13/3,-3/13]\subset(-\infty,1)$:** principal `Li_2` is analytic on $\mathbb C\setminus[1,\infty)$, which contains $(-\infty,1)$ (all real $z<1$). Reality on $(-\infty,1)$ follows from Schwarz reflection: for $|z|<1$ real, $\operatorname{Li}_2(z)=\sum_{n\ge1}z^n/n^2$ is a convergent real series (absolute convergence by comparison with $\sum 1/n^2$ for $|z|\le1$), hence real; both $z\mapsto \operatorname{Li}_2(z)$ and $z\mapsto\overline{\operatorname{Li}_2(\bar z)}$ are analytic on the connected domain $\mathbb C\setminus[1,\infty)$ (symmetric about $\mathbb R$) and agree on the accumulation set $(-1,1)\subset\mathbb R$, so by the identity theorem they agree everywhere on $\mathbb C\setminus[1,\infty)$ — in particular $\operatorname{Li}_2(z)=\overline{\operatorname{Li}_2(z)}$ is real for every real $z\in(-\infty,1)$. Since $[-13/3,-3/13]\subset(-\infty,1)$, all 28 unwrapped values are well-defined real numbers.
- **Wrapped `re(polylog(2, z))` with Gaussian rational $z=a+bI$ off `[1, ∞)`:** membership of a point $z=a+bI$ in the closed ray $[1,\infty)=\{x+0i:x\ge1\}$ is equivalent to `b == 0` and `a >= 1`. The exact rational comparisons `zi == 0` and `zr >= 1` (both `Fraction`/`SymPy Rational` exact comparisons) prove `z ∉ [1, ∞)` for all 44 arguments. Also `1 - z ≠ 0` (since `z ≠ 1` as `1 ∈ [1, ∞)`). Principal `Li_2` is single-valued and analytic on `C \ [1, ∞)`, so `Li_2(z)` is a well-defined complex number; `re(...)` is `Re` which returns a well-defined real number.
- **No bare `I`:** outside the 44 `re(polylog(2,z))` subtrees there are 0 `ImaginaryUnit` nodes, and inside each such subtree `re` wraps `polylog(2,z)` directly so `re(...)` evaluates to a real number (any `I` inside `z` is absorbed inside the complex number `z` passed to `polylog`, and `re` of a complex number is real). Hence no non-real intermediate ever appears at any AST node outside a `polylog` argument!
- **Internal nodes `Add`, `Mul`, and the 67 `Pow`:** `Add` and `Mul` combine finitely many real numbers into real numbers (closed field operations on `R`). For `Pow`:
  - exponent $1/2$ cases have positive rational bases → real positive `sqrt` (already checked);
  - exponent $2$ cases have real bases (their base `log(rational>0)` is real by above) and exponent integer `2` → ordinary integer square $y^2=y\cdot y\in\mathbb R$ (no fractional/complex power branch);
  - the single exponent $-1$ case is reciprocal $1/D$. Its base is the `D_compact` expression (real-valued because it is built from rational constants, `log` of positive rationals, and `sqrt` of positive rationals via `+` and `*` only — `eval_real_interval` explicitly walks this AST and would raise `ValueError` on any `polylog`, `atan`, `I`, `re`, or non-positive rational `log`/`sqrt`, and it ran to completion). The exact rational interval evaluation is rigorous because:
    - `ln_pos_rational_interval` bounds $\ln q$ by writing $q=2^k y$ with $y=q/2^k\in[3/4,3/2)$ (exact integer `bit_length` and exact `Fraction` comparisons determine integer $k$), using `atanh` series $\ln y = 2\sum_{j\ge0}\frac{z^{2j+1}}{2j+1}$ with $z=(y-1)/(y+1)$ (converges for $|z|<1$ since power series of $\ln\frac{1+z}{1-z}=2\operatorname{atanh}z$ has radius of convergence $1$, obtained by termwise integration of $\frac{1}{1-z^2}=\sum_{j\ge0}z^{2j}$ valid for $|z|<1$). Here $|z|\le2/7<1$ (since $y\in[3/4,3/2)\Rightarrow |y-1|\le1/4$ and $y+1\ge7/4\Rightarrow|z|\le\frac{1/4}{7/4}=\frac17<\frac27$, even better!). The tail after $N=60$ terms is bounded by geometric series $\sum_{j=N}^\infty \frac{2|z|^{2j+1}}{2j+1}\le\frac{2}{2N+1}\frac{|z|^{2N+1}}{1-z^2}$ (exact rational inequality since $2j+1\ge2N+1$ and $\sum |z|^{2j+1}$ geometric). Applied also to $\ln 2$ with $z=1/3$ gives exact rational bounds for $k\ln 2$ (multiplying interval by integer $k$ with exact sign handling for $k<0$).
    - `iv_sqrt` bounds $\sqrt x$ for $x\ge0$ by integer `isqrt` of $\lfloor xM^2\rfloor$ with $M=10^{50}$: $r^2\le xM^2<(r+1)^2$ implies $\frac{r}{M}\le\sqrt x<\frac{r+1}{M}$ (exact rational inequalities after multiplying by $M^2>0$). `iv_mul` takes min/max of all four endpoint products (exact interval arithmetic over $\mathbb Q$), and `round_iv_outward` rounds lower bound down (`floor`) and upper bound up (`ceil`) to denominator $10^{60}$ — exact integer floor/ceiling on rationals, preserving $[\mathrm{lo}',\mathrm{hi}']\supseteq[\mathrm{lo},\mathrm{hi}]$. Hence every interval contains the true real value of its subexpression (by induction over the AST), and the final interval's lower bound $854.0329531022206477\ldots > 0$ **proves** the denominator base $>854.03>0$ and hence nonzero — with zero floating-point numbers in any inequality!
  Since $1/D$ divides by a proven nonzero real number, all 67 `Pow` nodes denote well-defined real numbers.
- By induction on the finite AST tree (root is `Add`/`Mul` tree of these leaves and operations), the entire parsed expression `E_expr` denotes a **single well-defined, finite real number**. $\blacksquare$

**Corollary D4.1 (The submitted string is exact and equals $N/D$).** Combining Lemmas L2, L5, L10, L13, L14, and L16 with Theorem D4: the 43,029-character expression on the `FINAL ANSWER:` line of `submission.txt` is a well-defined real number and equals $N/D=\mathbb E[\ln|PQ|\mid A]$. Its decimal expansion to 80 significant digits (computed by independent 130-dps `mpmath` evaluation in `build_submission.py` and cross-checked against 50-digit per-cell quadrature and exact per-cell totals) is given in Section 2, and the numerical agreement across independent methods (Section 6) provides strong corroboration but is **not** used in the proof that `E_expr` $=N/D$ (which rests on the exact ring identity of Lemma L16 plus exact integration and partition theorems).

### 4.6 Explicit Classification: Which Conclusions Depend on Hand Proof, Exact Symbolic Computation, Exact Rational Certificates, or Pure Numerics

For an explicit four-row separation of deterministic numerical integration from Monte Carlo/QMC into separate categories, see also Table 3.3 in Section 3.3; both are non-proof evidence and are grouped together in row (IV) below solely to emphasize that none enters the exact proof.

To make independent review completely transparent, Table 4.6 partitions **every** ingredient of the result into four disjoint categories and states the precise mathematical status and certificate for each. Nothing numerical is used to prove an exact identity.

| Category | Ingredients / conclusions in this category | Mathematical status & how independently verified without trusting bare assertions |
|---|---|---|
| **(III-sample) Exact rational arithmetic at a finite sample of points (independent cross-check only; NOT used in continuous proof)** | 1,166,400-point exact rational midpoint grid comparison (`verify_cells.py`): for every ordered edge pair `(i, j)` and each cell decomposition, compares visibility indicators from `cells.json` against exact rational `seg_in_poly` on a `120 x 120` rational midpoint grid. | Each of the 1,166,400 point tests uses exact `fractions.Fraction` arithmetic and is an exact mathematical statement **at that specific rational point** (`mismatches: 0`, `exact_point_checks: 1166400`). Because the points form a finite grid, passing it alone would not prove non-crossing or constancy everywhere on `[0,1]^2`; **Lemma L10's proof does not use this grid test at all** (it uses continuous root-freeness and Constancy Lemma arguments on open regions). Included as an independent exact-arithmetic cross-check of cell generator `cells.py` against `poly_exact.py`. |
| **(I) Pure hand proof (no computation beyond displayed elementary arithmetic)** | Problem formulation and conditioning well-definedness; measure push-forward $ds=\ell\,du$; diagonal event `chi_ii=1` and `I0_ii=1`, `I1_ii=1/2 ln L2_i - 3/2` (L2, L5); Cauchy–Schwarz bound `P(A) ≥ 1/9 > 0` and `D ≥ 202` (L2); Lagrange/Pythagoras squared-distance identity `Delta` (L3); uniform log-integrability bound and Fubini–Tonelli/DCT exchanges (L4); `J0` integral formulas, inner `Phi` derivative identity (L13), outer antiderivative derivative identities for rational/partial-fraction/`Li_2`/`atan` pieces and endpoint limit justification (L11–L14, modulo the finite polynomial factorization/partial-fraction identities placed in II); `Li_2` branch-cut avoidance on paths (L14, L15, D4); endpoint continuity of `t_poly` (4.4.4); Constancy Lemma L8 topological proof (given polygon simplicity and hypotheses H0/H2/H3 verified in III); `seg_in_poly` iff proof (L9, given exact rational input arithmetic); root-freeness classifier correctness L7 (given exact `Fraction` comparisons). | Standard mathematical proof from real analysis, measure theory (Tonelli/Fubini/DCT), topology of simple closed curves (Jordan Curve Theorem — stated explicitly and used only for interior/exterior decomposition of a simple closed curve and ray-casting parity), compactness (Bolzano–Weierstrass) and connectedness, power-series/identity-theorem properties of `Li_2`, and elementary field algebra. Every theorem hypothesis is stated and verified in the corresponding lemma. |
| **(II) Exact symbolic algebra over `Q` (finite deterministic rational polynomial/symbolic identities; zero floats)** | Exact factorization `P4 = lc_P * prod Q_m^e_m` and denominator factorizations into monic irreducibles **all of degrees 1 or 2** (L12 Step 1; not true for arbitrary quartics over `Q`, but true for the specific finitely many polynomials arising in these 380 cells, enforced by `RuntimeError` on degree not in `{1,2}` and `ok=389/389`); exact partial-fraction coefficient solutions and verified polynomial identities (L12 Step 2); exact ring assembly identities `D_compact == D_sum`, `N_compact == N_sum` after pure ring expansion (L16); AST node-type membership and exact rational/Gaussian-rational leaf arguments and branch-cut comparisons (Theorem D4 parts 1–4 except interval width). | Each claim is a finite exact identity or comparison in `Q[u]` or `Q` checked by `assert` in code (`sp.expand(lhs-rhs)==0`, `factor_rational` product check, `partial_fractions_over_Q` remainder/product checks, `assert Dm**2+Nm**2-P4==0`, `verify_assembly_exact.py` `diff == Integer(0)`). Reviewer can independently recompute or hand-expand any of these finite polynomial identities (degrees ≤ 4 for factors, partial-fraction numerators small). `clean_run` re-derived all `sI0, sI1` from `cells.json` and obtained identical strings (canonical SHA `62194038...`) for all 389 cells. |
| **(III) Exact rational / integer certificates (pure `Fraction`, `isqrt`, exact integer/SymPy `Rational` arithmetic; zero floats in decisions)** | Polygon simplicity (27 non-adjacent edge disjointness checks, 4 integer orientations each, tabulated in Section 5.1), shoelace area2 = 84, turning cross products and reflex vertices, no vertex on non-incident edge line, distinct edge lines (L1, `geometry_certificate.json` + pure-stdlib verifier). Full `chi ∈ {0,1}` partition over `[0,1]^2` for all 81 pairs: 377 slabs, 803 labeled open regions (389 `chi=1`, 414 `chi=0`), `u_partition` ordered `0..1` and complete for critical `u` equations, root-freeness of all denominators and all 55 candidate pairs per slab via Lemma L7 (`root_status`), H2 and H3a hypotheses root-free on each region, exact rational midpoint `seg_in_poly` labels (`visibility_certificate.json` + pure-stdlib verifier, ~2 seconds). Match of 389 `chi=1` regions to `cells.json` 1-to-1 (`check_certificate_matches_cells.py`, exact `Fraction` curve equality). Endpoint `seg_in_poly` and `point_in_closed_poly` exact rational decisions (L9). Exact rational interval nonvanishing of the single `Pow(-1)` denominator base in Theorem D4 (interval arithmetic with exact `Fraction` and `math.isqrt` — `isqrt` returns exact integer square root floor by integer comparison). Exact branch-threshold separation audit (1,123 `sp.N` args all exact rational, margins ≥ 3/46 and ≥ 1/96 vs rounding error < 10^-12). | **Standalone scripts included in the companion bundle at the relative paths listed here (SHA-256 hashes in Section 7.4).** Two primary verifiers (`certificates/verify_geometry_certificate.py`, `certificates/verify_visibility_certificate.py`) import **only Python standard library** (`json, time, fractions.Fraction, math.isqrt, pathlib, sys`) and run offline in ~2.1 seconds total from any clean extraction using relative paths. Their full outputs and exit codes in clean extraction are archived in `reproduced_clean_run/`. The interval nonvanishing and AST checks run in ~5.5 seconds with SymPy only for exact `Rational` AST representation (`Fraction` for interval arithmetic). |
| **(IV) Pure numerical evidence — NOT used to prove exact equality `E_expr = N/D`** | (a) 70-dps `mpmath` residuals `max abs(d(G_R-G_L)/du - (Phi(R)-Phi(L)))` over 1,900 points (max residual ~`4.0e-69`, `verify_antiderivatives.py`); (b) 50-digit `mpmath` tanh-sinh per-cell quadrature `hp_quad.py` (`max abs(I0 diff) ≈ 5.71e-51`, `max abs(I1 diff) ≈ 4.62e-50`, `E` difference `~1.03e-51`); (c) 120-dps `mpmath` round-trip evaluation of parsed final string matching cell totals to `< 1e-54` (`build_submission.py`); (d) 8×`2^20` Sobol QMC on whole boundary with 0.02–0.50 standard-error agreement (`qmc_direct.py`); (e) 90-dps `atan` imaginary-part check in `verify_expression_real_domains.py` (superseded for proof by exact rational `atan` argument check in `verify_expression_exact_leaves.py`, so even this is no longer needed!). | Reported in Section 6 strictly as corroboration, sanity checks against implementation bugs, and orientation for human reviewers. The exact value `N/D` and its equality with `E_expr` stand entirely on (I)+(II)+(III) even if every number in this row were ignored. |

**Clarification on the 1,166,400-point grid check (`verify_cells.py`):** every point test `seg_in_poly` and cell-containment comparison in `verify_cells.py` uses `fractions.Fraction` exact rational arithmetic (`M = 120` integer grid denominator, rational midpoints `(2k+1)/(2M)` — see `scripts/verify_cells.py` in the bundle for the exact grid formula: `120 x 120` grid with exact rational coordinates). So each of its 1,166,400 point comparisons is an **exact mathematical statement at that specific rational point**, with **0 mismatches** (clean-run `verify_cells_result.json`: `exact_point_checks: 1166400`, `mismatches: 0`). However, because 1,166,400 points form a finite grid, passing the grid test alone would not prove non-crossing/constancy everywhere on `[0,1]^2`; our proof of exhaustiveness and label correctness (Lemma L10) **does not rely on the grid test at all** — it relies on the root-freeness and Constancy Lemma hypotheses on open regions (Category III) plus L8/L9 (Category I). The grid check is an independent cross-check of `cells.py` (generator) against `poly_exact.seg_in_poly` on a dense exact grid. Including this distinction explicitly ensures no confusion between finite-grid testing and continuous proof.


---


---

## 5. Certificates and Key Intermediate Results (With Mathematical Meaning)

All outputs quoted in this section come from the clean-extraction run whose full summary is in Section 7 and whose complete files are stored in the companion bundle `MB14-OWN-P050-self-contained-bundle.zip` under `reproduced_clean_run/` (every SHA-256 hash is listed in Section 7.4). Primary geometric and visibility facts are certified by **pure Python standard-library exact arithmetic** (`fractions.Fraction`, `math.isqrt`, exact integer determinants) with **no floating point and no sampling** in the continuous proofs.

### 5.1 Polygon Geometry Certificate and Complete 27 Orientation Quadruples

`certificates/geometry_certificate.json` (verbatim `file=` block below) stores compact geometry claims; `certificates/verify_geometry_certificate.py` (source in the bundle at `certificates/verify_geometry_certificate.py`) recomputes them from the hard-coded integer vertex list and verifies the JSON matches, importing **only `json`, `sys`, `fractions.Fraction` / `pathlib` (stdlib)**. Clean-run verification output `out/geometry_certificate_verification.json`:

```json
{
  "status": "PASS",
  "n_vertices": 9,
  "signed_double_area": 84,
  "area": 42,
  "edge_direction_vectors_W": [
    [
      2,
      2
    ],
    [
      -1,
      3
    ],
    [
      -5,
      2
    ],
    [
      -3,
      2
    ],
    [
      4,
      -5
    ],
    [
      -4,
      1
    ],
    [
      -1,
      -5
    ],
    [
      7,
      2
    ],
    [
      1,
      -2
    ]
  ],
  "squared_lengths_L2": [
    8,
    10,
    29,
    13,
    41,
    17,
    26,
    53,
    5
  ],
  "cross_products_Wprev_Wi": [
    6,
    8,
    13,
    -4,
    7,
    -16,
    21,
    33,
    -16
  ],
  "reflex_vertices": [
    [
      4,
      7
    ],
    [
      5,
      4
    ],
    [
      7,
      2
    ]
  ],
  "nonadjacent_edge_pairs_proven_disjoint": 27
}
```

Geometric meaning of these verified facts:
- `signed_double_area = 84`, so enclosed area is `42 > 0` and vertices are listed counterclockwise (L1 item 2).
- All 27 non-adjacent unordered edge pairs proven disjoint (`nonadjacent_edge_pairs_proven_disjoint: 27`) → simple closed polygonal curve by Jordan Curve Theorem → well-defined interior/exterior and closed region $\mathcal P$.
- Turning cross products `det(W_{i-1}, W_i)` at vertices `i = 0..8` are `6, 8, 13, -4, 7, -16, 21, 33, -16`; the negative entries occur exactly at indices `3, 5, 8` giving **reflex vertices `(4,7), (5,4), (7,2)`**. No consecutive edges are collinear.
- No vertex lies on the line of a non-incident edge: across all 63 such `(edge j, vertex k)` incidences excluded by incidence, the minimum absolute integer cross product `|det(W_j, V_k - V_j)|` is **`1`** (`> 0`), and combined with adjacent non-collinearity and segment disjointness this proves all 36 supporting edge lines are pairwise distinct (L1 item 4).

**Complete table of exact integer orientation quadruples for all 27 non-adjacent edge pairs.**
For pair `(i, j)` with segments `e_i = [A1,B1] = [V_i, V_{i+1}]` and `e_j = [A2,B2] = [V_j, V_{j+1}]`, the four values are:
`o1 = det(B1-A1, A2-A1)`, `o2 = det(B1-A1, B2-A1)`, `o3 = det(B2-A2, A1-A2)`, `o4 = det(B2-A2, B1-A2)`.
Segments intersect iff they strictly straddle (`o1*o2 < 0` and `o3*o4 < 0`) or an endpoint lies on the other closed segment (checked by exact cross product = 0 plus min/max coordinate bounds). For all 27 pairs: `o1*o2` and `o3*o4` never straddle (`strict_straddle` never holds — note pairs where `o1*o2 < 0` without the other or vice versa fail `o1*o2 < 0 AND o3*o4 < 0`), and `touching` is False for all four endpoints. Every integer is displayed exactly so a reader can verify each row with a pocket calculator:

| Pair `(i, j)` | `o1` | `o2` | `o3` | `o4` | `o1*o2` | `o3*o4` | Endpoint touch? | Result |
|---|---|---|---|---|---|---|---|---|
| `(0, 2)` | 8 | 22 | 27 | 13 | 176 | 351 | No (checked) | **disjoint** |
| `(0, 3)` | 22 | 32 | 13 | 3 | 704 | 39 | No (checked) | **disjoint** |
| `(0, 4)` | 32 | 14 | -1 | 17 | 448 | -17 | No (checked) | **disjoint** |
| `(0, 5)` | 14 | 24 | 13 | 3 | 336 | 39 | No (checked) | **disjoint** |
| `(0, 6)` | 24 | 16 | 40 | 48 | 384 | 1920 | No (checked) | **disjoint** |
| `(0, 7)` | 16 | 6 | -16 | -6 | 96 | 96 | No (checked) | **disjoint** |
| `(1, 3)` | 13 | 20 | 3 | -4 | 260 | -12 | No (checked) | **disjoint** |
| `(1, 4)` | 20 | 13 | 17 | 24 | 260 | 408 | No (checked) | **disjoint** |
| `(1, 5)` | 13 | 24 | 3 | -8 | 312 | -24 | No (checked) | **disjoint** |
| `(1, 6)` | 24 | 32 | 48 | 40 | 768 | 1920 | No (checked) | **disjoint** |
| `(1, 7)` | 32 | 9 | -6 | 17 | 288 | -102 | No (checked) | **disjoint** |
| `(1, 8)` | 9 | 8 | 6 | 7 | 72 | 42 | No (checked) | **disjoint** |
| `(2, 4)` | -4 | 13 | 24 | 7 | -52 | 168 | No (checked) | **disjoint** |
| `(2, 5)` | 13 | 16 | -8 | -11 | 208 | 88 | No (checked) | **disjoint** |
| `(2, 6)` | 16 | 43 | 40 | 13 | 688 | 520 | No (checked) | **disjoint** |
| `(2, 7)` | 43 | 19 | 17 | 41 | 817 | 697 | No (checked) | **disjoint** |
| `(2, 8)` | 19 | 27 | 7 | -1 | 513 | -7 | No (checked) | **disjoint** |
| `(3, 5)` | 7 | 12 | -11 | -16 | 84 | 176 | No (checked) | **disjoint** |
| `(3, 6)` | 12 | 29 | 13 | -4 | 348 | -52 | No (checked) | **disjoint** |
| `(3, 7)` | 29 | 9 | 41 | 61 | 261 | 2501 | No (checked) | **disjoint** |
| `(3, 8)` | 9 | 13 | -1 | -5 | 117 | 5 | No (checked) | **disjoint** |
| `(4, 6)` | -16 | -41 | -4 | 21 | 656 | -84 | No (checked) | **disjoint** |
| `(4, 7)` | -41 | 2 | 61 | 18 | -82 | 1098 | No (checked) | **disjoint** |
| `(4, 8)` | 2 | -1 | -5 | -2 | -2 | 10 | No (checked) | **disjoint** |
| `(5, 7)` | 21 | 6 | 18 | 33 | 126 | 594 | No (checked) | **disjoint** |
| `(5, 8)` | 6 | 13 | -2 | -9 | 78 | 18 | No (checked) | **disjoint** |
| `(6, 8)` | 33 | 40 | -9 | -16 | 1320 | 144 | No (checked) | **disjoint** |

Also stored in the bundle at `certificates/geometry_certificate.json`, `reproduced_clean_run/out/geom_check.json`, and `reproduced_clean_run/out/geometry_certificate_verification.json` (SHA-256 hashes in Section 7.4). `geometry_certificate.json` is reproduced inline here for convenience:

```json
{
  "vertices": [
    [
      8,
      0
    ],
    [
      10,
      2
    ],
    [
      9,
      5
    ],
    [
      4,
      7
    ],
    [
      1,
      9
    ],
    [
      5,
      4
    ],
    [
      1,
      5
    ],
    [
      0,
      0
    ],
    [
      7,
      2
    ]
  ],
  "claimed_area2": 84,
  "claimed_reflex_vertices": [
    [
      4,
      7
    ],
    [
      5,
      4
    ],
    [
      7,
      2
    ]
  ]
}
```

### 5.2 Full `chi ∈ {0,1}` Partition Certificate, Exact Root-Freeness, and Pure-Stdlib Proofs

**Mathematical meaning of `visibility_certificate.json`.**
For each of the 81 ordered edge pairs `(i, j)` the certificate gives a complete decomposition of the visibility indicator $\chi_{ij}(u,v)$ on $(0,1)^2$ **including both visible (`chi=1`) and invisible (`chi=0`) regions** — not merely a list of visible cells. Its exhaustiveness, disjointness, non-crossing of boundaries, constancy-lemma hypotheses, and exact labels are all proved in Lemma L10 (Section 4.3) **without assuming that a heuristic enumeration of critical `u` values found all curves**, and **without sampling** (the finite critical-`u` completeness checks are only an additional cross-check; even ignoring them, L10 Steps B–E prove that the listed slabs partition `(0,1)` into disjoint open intervals and that on every slab the listed open regions cover `(0,1)` in `v` up to finitely many non-crossing candidate curves!).

Specifically, the certificate structure is:
- Top-level `schema = "MB14-OWN-P050-visibility-partition-v1"`, `pairs` is a list of 81 entries in order `(i, j)` for `i=0..8`, `j=0..8`.
- For `i == j`: `diagonal: true`, one cell `ua="0", ub="1", L=["const","0"], R=["const","1"], chi=1`.
- For `i != j`: `diagonal: false`; `u_partition` is a list of strings of exact rational numbers (parsed by `fractions.Fraction`, e.g. `"3/7"`), starting `"0"` ending `"1"`, strictly increasing. `cells` is a list of cell objects, each with `ua`, `ub` (rational strings equal to adjacent `u_partition` values), `L` and `R` bounds encoded either as `["const", "<rational>"]` or `["curv", ["<alpha>", "<beta>", "<gamma>", "<delta>"]]` representing `(alpha*u + beta)/(gamma*u + delta)` (integers encoded as strings; parsed by exact `Fraction`/`int`), and `chi` integer `0` or `1`.

**Clean-run verification summary (`out/visibility_certificate_verification.json`, verbatim stats):**
```json
{
  "pairs_checked": 81,
  "diagonal_cells": 9,
  "offdiagonal_u_slabs": 377,
  "labeled_regions_total": 803,
  "visible_cells_chi1": 389,
  "invisible_regions_chi0": 414,
  "curve_pairs_noncrossing_checks": 19505,
  "curve_pairs_identical_detected": 1230,
  "pole_root_free_checks": 4147,
  "h1_hypothesis_checks": 794,
  "h2_hypothesis_checks": 7146,
  "h3a_hypothesis_checks": 6352,
  "h3b_hypothesis_checks": 0,
  "exact_midpoint_seg_in_poly_checks": 803,
  "critical_u_completeness_checks": 447,
  "status": "PASS",
  "elapsed_seconds": 1.894
}
```

Explanation of each exact check counter in the clean run (all in `Fraction` / `isqrt` arithmetic):
- `pairs_checked = 81` (`9` diagonal, `72` off-diagonal); `offdiagonal_u_slabs = 377` open slabs across the 72 off-diagonal pairs; `labeled_regions_total = 803` open regions = `389` visible (`chi=1`: 380 off-diagonal + 9 diagonal) + `414` invisible (`chi=0`). Every one of the 803 labels matched the exact rational `seg_in_poly` test at the exact rational midpoint `(um, (L(um)+R(um))/2)` (`exact_midpoint_seg_in_poly_checks = 803`, 0 mismatches, and interior membership `0 < vmid < 1` asserted).
- `pole_root_free_checks = 4147`: performed once per open slab for each of the 11 candidate denominators (`377` slabs × `11` denominators = `4,147` exactly). Each `gamma_k u + delta_k` (and constant `1`) was certified `'NO_ROOT'` on the open slab via Lemma L7's exact quadratic/linear root-freeness algorithm.
- `curve_pairs_noncrossing_checks = 19505` and `curve_pairs_identical_detected = 1230`: across all $\binom{11}{2}=55$ candidate pairs on each slab (377 slabs × 55 = 20,735 total candidate pairs; `19,505 + 1,230 = 20,735` exactly!), `19,505` pairs were certified to have **no root of cross-multiplied difference** on the open slab (hence never cross or touch inside the slab) and `1,230` pairs were detected as **identical rational functions** (`diff_num_p` zero polynomial). None returned `HAS_ROOT` (assertion would fail).
- `h1_hypothesis_checks = 794`: once per off-diagonal region (`794` off-diagonal regions × `1` = `794`), testing linear polynomial `det(V_j - P_i(u), W_j)` root-free on the slab so `P_i(u) notin line(e_j)` and hence `P_i(u) != Q_j(v)`. (This is also implied by the `m=j` instance of H3a below, so H1 is verified twice independently.) `h2_hypothesis_checks = 7146` (`= 794` off-diagonal regions × `9` vertices = `7,146` exactly! For every vertex on every region either `phi_k <= L` or `phi_k >= R` root-free on slab so vertex never on line `PQ`), `h3a_hypothesis_checks = 6352` (`= 794` off-diagonal regions × `8` non-`i` edges `m != i` = `6,352` exactly! So `P_i(u) notin L(e_m)` for all `m != i`). Note `h3b_hypothesis_checks: 0` is a legacy counter name never incremented (the stricter `H3b` line-extension exclusion was neither needed nor used in Constancy Lemma L8 — only H0, H2, H3 are used, as proved in Section 4.3).
- `critical_u_completeness_checks = 447`: independent verification that all candidate critical `u` roots in `(0,1)` (vertex-pair lines, vertex hits on line `e_i`, poles, `phi_k = 0, 1` solutions) lie in `u_partition`. As emphasized in L10, **exhaustiveness of our partition does not depend on this completeness check**: L10 proves directly that on each certified slab all candidate curves are root-free in denominators and pairwise non-crossing, and the regions listed are exactly the open intervals between consecutive in-range curves, hence cover `(0,1)` up to the listed curves. (If a critical curve point had been omitted from `u_partition`, non-crossing on that slab would fail and verification would halt.)

**Independent cross-check of `root_status` exact classifier (20,000 seeded cases vs SymPy `real_roots`).**
L7 already proves `root_status` correct analytically using exact algebra. As an additional software audit, `root_status_crosscheck.py` (included at bundle root as `root_status_crosscheck.py`) tests `20,000` deterministic cases from `random.Random(20261222)` — linear, quadratic, repeated-root, identically zero, and `3610` endpoint-aligned intervals where a root sits exactly at `a` or `b` (must not count inside open `(a,b)`) — against SymPy's exact `real_roots` oracle. Result archived in the bundle at `reproduced_clean_run/root_status_crosscheck_result.json` (reproduced verbatim below):

```json
{
  "seed": 20261222,
  "cases": 20000,
  "mismatches_vs_sympy_real_roots": 0,
  "status_counts_from_root_status": {
    "HAS_ROOT": 5807,
    "NO_ROOT": 12215,
    "ZERO_IDENT": 1978
  },
  "endpoint_aligned_root_cases": 3610,
  "mismatch_examples": [],
  "status": "PASS"
}
```

**Proof that the primary verifiers use zero third-party libraries (isolated `python3 -I` run).**
We copied only `certificates/` into a fresh empty directory and ran the system `python3` in isolated mode (`python3 -I`, which ignores `PYTHONPATH` and user site-packages and runs outside any virtualenv). In that interpreter `python3 -I -c "import sympy"` fails with `ModuleNotFoundError: No module named 'sympy'` (exit code 1 — recorded in `environment_check.json`). Both primary verifiers ran there with `exit_code=0` and `"status": "PASS"` in ~2.25 s total wall time. Full log (`run.log`) and outputs are archived under `reproduced_clean_run/stdlib_only_check/` (SHA-256 hashes listed in Section 7.4), and the exact pass counters and isolated import test result are given above and in Section 7.5. This proves by direct execution, not assertion, that `verify_geometry_certificate.py` and `verify_visibility_certificate.py` require **only the Python standard library**.

### 5.3 Per-Pair Intermediate Tables: Slab Counts, Visible/Invisible Region Counts, and Weighted Contributions

`out/cells.json` (integration input) has schema: list of 81 entries in order `(i, j)` with fields `i`, `j`, and `cells` (list of cells). Each cell is a 4-element list `[ua_str, ub_str, L_enc, R_enc]` where `ua_str, ub_str` are rational strings (`Fraction`-parsable) and `L_enc, R_enc` are `["const", rational_str]` or `["curv", [al, be, ga, de]]` (integers). It contains the 380 off-diagonal `chi=1` regions plus the 9 diagonal full-square cells = 389 cells (`cell_build_summary.json` summary below). Clean-run `check_certificate_matches_cells.py` proved `cells.json` matches the 389 `chi=1` regions of the full partition certificate 1-to-1 (Section 5.5).

Below are complete `9 x 9` matrices over ordered edge pairs `(i, j)` (`i` = row `0..8`, `j` = column `0..8`), computed directly from `certificates/visibility_certificate.json` and clean-run `reproduced_clean_run/out/exact_cells_v2.json`:
#### 5.3.1 Open `u`-slab counts per ordered pair (`377` off-diagonal slabs total; diagonal shown as `1` full-square region)
```text
Open u-slabs for i != j (1 for diagonal i == j, which has single square (0,1)^2)
i\j |    0 |    1 |    2 |    3 |    4 |    5 |    6 |    7 |    8
------------------------------------------------------------------
 0  |    1 |    6 |    8 |    9 |    8 |    7 |    6 |    6 |    6
 1  |    5 |    1 |    4 |    4 |    4 |    4 |    4 |    4 |    4
 2  |    5 |    5 |    1 |    3 |    4 |    3 |    5 |    5 |    4
 3  |    4 |    3 |    3 |    1 |    4 |    3 |    3 |    3 |    4
 4  |    9 |    6 |    6 |    7 |    1 |    8 |    7 |    8 |    6
 5  |    5 |    4 |    3 |    4 |    4 |    1 |    4 |    3 |    4
 6  |    4 |    3 |    5 |    4 |    3 |    6 |    1 |    5 |    3
 7  |   10 |   10 |    9 |   10 |   10 |    9 |   10 |    1 |   12
 8  |    3 |    3 |    3 |    4 |    3 |    3 |    3 |    4 |    1

```
#### 5.3.2 Visible region counts (`chi=1`) per ordered pair (`389` total; equals cell count in `cells.json` for all 81 pairs)
```text
Number of chi=1 open regions per (i, j); row sums and column sums below
i\j |    0 |    1 |    2 |    3 |    4 |    5 |    6 |    7 |    8
------------------------------------------------------------------
 0  |    1 |    6 |    8 |    7 |    4 |    3 |    1 |    0 |   26
 1  |    5 |    1 |    5 |    3 |    6 |    2 |    4 |    3 |    5
 2  |    5 |   10 |    1 |    0 |   11 |    0 |    2 |    6 |    3
 3  |    4 |    3 |    0 |    1 |   17 |    0 |    0 |    5 |    0
 4  |    9 |    7 |    8 |   25 |    1 |    0 |    0 |    8 |    0
 5  |    5 |    4 |    0 |    0 |    0 |    1 |    9 |   11 |    0
 6  |    3 |    3 |    2 |    0 |    0 |   15 |    1 |   16 |    0
 7  |    0 |   10 |   10 |    8 |    2 |   22 |   25 |    1 |    0
 8  |   17 |    4 |    3 |    0 |    0 |    0 |    0 |    0 |    1

```
```text
Row sums of chi=1 over j: 56, 34, 38, 30, 58, 30, 40, 78, 25 (total 389)
Column sums of chi=1 over i: 49, 48, 37, 44, 41, 43, 42, 50, 35

```
#### 5.3.3 Invisible region counts (`chi=0`) per ordered pair (`414` off-diagonal total; `0` on diagonal)
```text
Number of chi=0 open regions per (i, j)
i\j |    0 |    1 |    2 |    3 |    4 |    5 |    6 |    7 |    8
------------------------------------------------------------------
 0  |    0 |    0 |    2 |    5 |    5 |    6 |    6 |   20 |    0
 1  |    0 |    0 |    0 |    1 |    1 |    2 |    3 |    1 |    0
 2  |    1 |    0 |    0 |    3 |    4 |    5 |    5 |    3 |    1
 3  |    5 |    3 |    3 |    0 |    0 |    5 |    3 |    6 |    5
 4  |   18 |    2 |    2 |    0 |    0 |   27 |    9 |   20 |   12
 5  |    6 |    4 |    5 |    6 |   17 |    0 |    0 |    0 |    5
 6  |    4 |    2 |    5 |    8 |   10 |    0 |    0 |    0 |    4
 7  |   24 |   10 |    4 |   10 |   14 |    0 |    0 |    0 |   41
 8  |    0 |    0 |    3 |    6 |    3 |    4 |    4 |   21 |    0

```

#### 5.3.4 Weighted per-pair contributions $D_{ij}=\ell_i\ell_j I_{0,ij}$ and $N_{ij}=\ell_i\ell_j I_{1,ij}$ (numerical display of exact sums)

These matrices are **approximate numerical displays of exact sums** (70-dps summation of the 55-digit exact-expression evaluations `nI0, nI1` in `exact_cells_v2.json`, with each table entry below displayed to 15 significant digits). The **exact** per-cell values are the symbolic strings `sI0`, `sI1` in `reproduced_clean_run/out/exact_cells_v2.json` (archived in the bundle, SHA-256 in Section 7.4), and their exact sums are `D` and `N` of Section 2. Internal consistency checks:
- Sum of the unrounded 81 values $D_{ij}$ = `854.03295310222064770792469850138661072097741075572` (matches $D \approx 854.0329531022206477\ldots$; summing the 15-significant-digit rounded entries displayed in the table gives agreement up to display rounding).
- Sum of the unrounded 81 values $N_{ij}$ = `1001.5415298630402858326601813248553514656592713646` (matches $N \approx 1001.5415298630402858\ldots$, likewise up to display rounding of individual entries).
- Diagonal sum $\sum_i D_{ii}$ = `202.0` — **exactly `202`** mathematically (Lemma L5).
- Symmetry $|D_{ij} - D_{ji}|$ maximum over off-diagonal pairs is `4.7964294e-54` (pure rounding of 55-digit per-cell values; exact symmetry $D_{ij}=D_{ji}$ holds because segment containment $[P,Q]\subset\mathcal P$ is symmetric in $P,Q$).
```text
D_ij (15 significant digits each)
i\j |        0         |        1         |        2         |        3         |        4         |        5         |        6         |        7         |        8
----------------------------------------------------------------------------------------------------------------------------------------------------------------
 0  | 8.00000000000000 | 8.94427190999916 | 15.1697517486929 | 8.79248634911786 | 14.3017030126836 | 6.90308759510760 | 2.38627196003824 |              0.0 | 6.32455532033676
 1  | 8.94427190999916 | 10.0000000000000 | 17.0293863659264 | 4.88646610756773 | 18.7657832315253 | 3.55592858465599 | 12.9917482151250 | 17.0160604665011 | 7.07106781186548
 2  | 15.1697517486929 | 17.0293863659264 | 29.0000000000000 |              0.0 | 26.3684959346314 |              0.0 | 3.61702773231424 | 25.3904652796444 | 10.5363952564433
 3  | 8.79248634911786 | 4.88646610756773 |              0.0 | 13.0000000000000 | 23.0867927612304 |              0.0 |              0.0 | 2.54869006396237 |              0.0
 4  | 14.3017030126836 | 18.7657832315253 | 26.3684959346314 | 23.0867927612304 | 41.0000000000000 |              0.0 |              0.0 | 2.16816037596403 |              0.0
 5  | 6.90308759510760 | 3.55592858465599 |              0.0 |              0.0 |              0.0 | 17.0000000000000 | 21.0237960416286 | 30.0166620396073 |              0.0
 6  | 2.38627196003824 | 12.9917482151250 | 3.61702773231424 |              0.0 |              0.0 | 21.0237960416286 | 26.0000000000000 | 37.1214223865412 |              0.0
 7  |              0.0 | 17.0160604665011 | 25.3904652796444 | 2.54869006396237 | 2.16816037596403 | 30.0166620396073 | 37.1214223865412 | 53.0000000000000 |              0.0
 8  | 6.32455532033676 | 7.07106781186548 | 10.5363952564433 |              0.0 |              0.0 |              0.0 |              0.0 |              0.0 | 5.00000000000000

```
```text
N_ij (15 significant digits each)
i\j |        0         |        1         |        2         |        3         |        4         |        5         |        6         |        7         |        8
----------------------------------------------------------------------------------------------------------------------------------------------------------------
 0  | -3.68223383328066 | 7.70215222864981 | 26.1633867571016 | 19.7767725299130 | 29.7791252155869 | 13.3342936138088 | 5.29484879019251 |              0.0 | 2.76077582468896
 1  | 7.70215222864981 | -3.48707453502977 | 21.4551300979648 | 10.7258805670193 | 36.2709236141442 | 6.95819165442084 | 28.9525507548028 | 31.1874224764059 | 8.45671481172239
 2  | 26.1633867571016 | 21.4551300979648 | 5.32578953480387 |              0.0 | 29.9527176802239 |              0.0 | 8.00647526335204 | 44.1989720274164 | 16.9544821704557
 3  | 19.7767725299130 | 10.7258805670193 |              0.0 | -2.82782917650001 | 13.6266072219911 |              0.0 |              0.0 | 4.95142407146851 |              0.0
 4  | 29.7791252155869 | 36.2709236141442 | 29.9527176802239 | 13.6266072219911 | 14.6282273674383 |              0.0 |              0.0 | 3.75167620495401 |              0.0
 5  | 13.3342936138088 | 6.95819165442084 |              0.0 |              0.0 |              0.0 | -1.41768657552216 | 24.0632753445784 | 42.4945312155999 |              0.0
 6  | 5.29484879019251 | 28.9525507548028 | 8.00647526335204 |              0.0 |              0.0 | 24.0632753445784 | 3.35525499427927 | 46.8870456618558 |              0.0
 7  |              0.0 | 31.1874224764059 | 44.1989720274164 | 4.95142407146851 | 3.75167620495401 | 42.4945312155999 | 46.8870456618558 | 25.7127357091312 |              0.0
 8  | 2.76077582468896 | 8.45671481172239 | 16.9544821704557 |              0.0 |              0.0 |              0.0 |              0.0 |              0.0 | -3.47640521891475

```

#### 5.3.5 `cell_build_summary.json` (generator summary from clean run)

```json
{
  "total_cells": 389,
  "build_seconds": 0.282,
  "visible_cell_counts_matrix": [
    [
      1,
      6,
      8,
      7,
      4,
      3,
      1,
      0,
      26
    ],
    [
      5,
      1,
      5,
      3,
      6,
      2,
      4,
      3,
      5
    ],
    [
      5,
      10,
      1,
      0,
      11,
      0,
      2,
      6,
      3
    ],
    [
      4,
      3,
      0,
      1,
      17,
      0,
      0,
      5,
      0
    ],
    [
      9,
      7,
      8,
      25,
      1,
      0,
      0,
      8,
      0
    ],
    [
      5,
      4,
      0,
      0,
      0,
      1,
      9,
      11,
      0
    ],
    [
      3,
      3,
      2,
      0,
      0,
      15,
      1,
      16,
      0
    ],
    [
      0,
      10,
      10,
      8,
      2,
      22,
      25,
      1,
      0
    ],
    [
      17,
      4,
      3,
      0,
      0,
      0,
      0,
      0,
      1
    ]
  ]
}
```

### 5.4 Expression Real-Domain and Exact-Leaf Certificates, and Exact Branch-Threshold Separation Audit

Three independent certificates prove that the 43,029-character final string is well-defined, finite, and real-valued with no branch ambiguity:

1. `out/expression_domain_certificate.json` (`scripts/verify_expression_real_domains.py`, PASS):
   - All 171 distinct `log` atoms have exact positive rational arguments (`171/171`).
   - All 24 distinct `sqrt` (`Pow` exponent `1/2`) bases are exact positive rationals (`24/24`).
   - All 72 `polylog` atoms have order `2` (`72/72`); all 44 `re` atoms wrap `polylog(2, ·)` directly (`44/44`).
   - `I` outside `re` = 0; `I` inside `re` but outside `polylog` argument = 0.
   - Forbidden node types (`Float`, `Integral`, `Sum`, `Product`, `Limit`, `Derivative`, `RootOf`, `CRootOf`, `Piecewise`, `Symbol`, `AccumulationBounds`) present: `[]`; `free_symbols` count: `0`.
   - `atan` arguments imaginary part at 90 dps: `0.0` — **superseded as proof by the stronger exact rational check below**.
   - Allowed names used: `['I', 'atan', 'log', 'pi', 'polylog', 're', 'sqrt']`.
```json
{
  "answer_expr_sha256": "6fc25cb704792f9fb6ca90cbf0281bf087e0dc31bb03cf7e53d31591adee528a",
  "answer_expr_length_chars": 43029,
  "allowed_names_used": [
    "I",
    "atan",
    "log",
    "pi",
    "polylog",
    "re",
    "sqrt"
  ],
  "parsed_node_types_present": [
    "Add",
    "Half",
    "ImaginaryUnit",
    "Integer",
    "Mul",
    "NegativeOne",
    "One",
    "Pi",
    "Pow",
    "Rational",
    "atan",
    "log",
    "polylog",
    "re"
  ],
  "forbidden_node_types_present": [],
  "free_symbols_count": 0,
  "log_atoms_distinct_count": 171,
  "log_args_exact_positive_rational_count": 171,
  "sqrt_Pow_half_distinct_count": 24,
  "sqrt_bases_exact_positive_rational_count": 24,
  "polylog_atoms_distinct_count": 72,
  "polylog_order_2_count": 72,
  "re_atoms_distinct_count": 44,
  "re_wrapping_polylog2_count": 44,
  "I_nodes_outside_re_count": 0,
  "I_nodes_inside_re_but_outside_polylog_count": 0,
  "atan_atoms_distinct_count": 57,
  "max_abs_imag_atan_arg_at_90dps": "0.0",
  "checks": {
    "log_all_args_exact_positive_rational": true,
    "sqrt_all_bases_exact_positive_rational": true,
    "polylog_all_order_2": true,
    "re_all_wrap_polylog2": true,
    "no_I_outside_re_or_polylog": true,
    "atan_args_real_at_90dps": true,
    "no_free_symbols_or_forbidden_nodes": true
  },
  "status": "PASS"
}
```

2. `out/expression_exact_leaves_certificate.json` (`scripts/verify_expression_exact_leaves.py`, PASS — **zero floating-point numbers in any PASS/FAIL check**):
   - Proves by exact AST structure and exact `SymPy Rational` / `fractions.Fraction` comparisons that every leaf is a well-defined real number (Theorem D4 in Section 4.5):
     - `Pow` total = `67` partitioned into `24` positive-rational square roots + `42` integer squares of real `log` expressions + `1` reciprocal of denominator `D`.
     - All `171` `log` args exact positive rationals; all `57` `atan` args exact rationals (`atan` of rational is real in `(-pi/2, pi/2)` — exact proof replacing the 90-dps imag check!).
     - `polylog` partition: `28` unwrapped `Li_2(z)` with exact rational `z` in range `-13/3 ... -3/13` (all inside `(-∞,1)` → real-valued), plus `44` directly `re(polylog(2, z))` with `z` exact Gaussian rational (`as_real_imag()` both `Rational`) and `not (b == 0 and a >= 1)` (off cut `[1, ∞)`). `28 + 44 = 72` = total `polylog` count (no unaccounted polylog hiding inside arithmetic under `re`).
     - Denominator nonvanishing by **exact `Fraction` interval arithmetic** (Taylor-remainder `ln` bounds and `isqrt` `sqrt` bounds with outward rounding to exact fractions with denominator `10^60`): the unique `Pow(..., -1)` base `D` lies in `[lo, hi]` with exact fractions
       - `lo = 427016476551110323853962349250693305360488705377857522375784521/500000000000000000000000000000000000000000000000000000000000`
       - `hi = 854032953102220647707924698501386610720977410755723939715890481/1000000000000000000000000000000000000000000000000000000000000`
       and `zero_strictly_excluded: true` (`lo ≈ 854.0329531022206477... > 0` strictly). Also `expr * base` expands without any remaining `Pow(-1)` (`single_reciprocal_base_is_exact_denominator_of_expr: true`).
   Full JSON verbatim below (also stored in the bundle at `reproduced_clean_run/out/expression_exact_leaves_certificate.json`):
```json
{
  "certificate": "exact rational branch-domain and real-valuedness certificate (zero floating-point in PASS/FAIL)",
  "answer_expr_sha256": "6fc25cb704792f9fb6ca90cbf0281bf087e0dc31bb03cf7e53d31591adee528a",
  "answer_expr_length_chars": 43029,
  "parsed_node_types_present": [
    "Add",
    "Half",
    "ImaginaryUnit",
    "Integer",
    "Mul",
    "NegativeOne",
    "One",
    "Pi",
    "Pow",
    "Rational",
    "atan",
    "log",
    "polylog",
    "re"
  ],
  "unexpected_node_types": [],
  "counts": {
    "Pow_total": 67,
    "Pow_half_sqrt_positive_rational": 24,
    "Pow_exponent_2_square_of_real_base": 42,
    "Pow_exponent_minus1_reciprocal": 1,
    "log_positive_rational": 171,
    "atan_exact_rational": 57,
    "polylog_total_order2": 72,
    "polylog_unwrapped_rational_le_1": 28,
    "polylog_re_wrapped_gaussian_rational_off_cut": 44,
    "re_atoms_total": 44
  },
  "unwrapped_polylog_rational_arg_range": [
    "-13/3",
    "-3/13"
  ],
  "reciprocal_base_exact_intervals": [
    {
      "lo_approx_float": 854.0329531022206,
      "hi_approx_float": 854.0329531022206,
      "lo_exact_fraction": "427016476551110323853962349250693305360488705377857522375784521/500000000000000000000000000000000000000000000000000000000000",
      "hi_exact_fraction": "854032953102220647707924698501386610720977410755723939715890481/1000000000000000000000000000000000000000000000000000000000000",
      "zero_strictly_excluded": true
    }
  ],
  "checks": {
    "no_forbidden_node_types": true,
    "no_nonfinite_constants": true,
    "no_free_symbols": true,
    "only_expected_ast_node_types": true,
    "all_pow_partitioned_into_half_two_minus1": true,
    "all_pow_half_bases_exact_positive_rational": true,
    "all_pow_minus1_bases_nonzero_by_exact_rational_intervals": true,
    "single_reciprocal_base_is_exact_denominator_of_expr": true,
    "all_log_args_exact_positive_rational": true,
    "all_atan_args_exact_rational": true,
    "all_polylog_order_2": true,
    "re_nodes_all_direct_polylog2": true,
    "polylog_partition_into_unwrapped_and_re_wrapped": true,
    "unwrapped_polylog_args_exact_rational_le_1": true,
    "re_wrapped_polylog_args_exact_gaussian_rational_off_cut": true,
    "no_I_outside_re": true,
    "no_I_in_re_outside_polylog_arg": true,
    "pi_nodes_are_real_pi": true
  },
  "status": "PASS"
}
```

3. `reproduced_clean_run/audit_branch_thresholds_result.json` (script `audit_branch_thresholds.py` at bundle root, PASS — exact rational `Fraction` PASS/FAIL checks):
   Audits every numeric `sp.N(...)` call made inside `exactlib.py` during evaluation of all 389 cells (`E.cell_exact_value`). Although exactness does not rely on floating-point rounding behavior, `exactlib.py` uses `sp.N` at default precision in two branch predicates: `sigma = sign(cr(um))` and `gt1 = (x_mid > 1)` for `real_F`. This audit proves with **exact rational arithmetic** that every such predicate is unambiguous by a margin exceeding float rounding error by more than 1,000-fold (in fact >`10^10`-fold):
   - `sp_N_total_calls_inside_exactlib` = `1123` calls, of which `sp_N_non_rational_args_count` = **`0`** non-rational arguments — **every `sp.N` argument is an exact rational**!
   - For `real_F` branch tests (363 decisions), every `x_mid` is an exact rational with exact minimum distance to threshold `1` equal to `1/96` (approx `0.0104166667`), and `real_F_all_decisions_equal_exact_rational_comparisons: true`.
   - For sign tests of `cr(um)` (all `1,123` rational `sp.N` args, covering both `sigma` and `x_mid` calls), exact minimum absolute value is `|arg| ≥ 3/46` (`3/46 ≈ 0.0652173913`).
   - Both margins (`3/46` and `1/96`) exceed the conservative absolute rounding bound `1/10^12` by factors `> 10^10` (`all_margins_exceed_float_rounding_bound_by_factor_gt_1000: true`), so 15-digit `sp.N` conversion **cannot** flip any branch decision.
   - `prim_term_quad_c0_negative_branch_executions` = **`0`** (confirms Lemma L12 Step 4's proof that `c0 < 0` is unreachable for monic irreducible quadratics over `Q`).
   - `max_abs_imaginary_part_of_I1_at_65dps` = **`"0"`** (exact string `"0"` at 65-dps `mpmath` evaluation of all 389 exact `I1` expressions).
```json
{
  "cells_evaluated": 389,
  "real_F_branch_decisions": 363,
  "real_F_exact_min_distance_to_threshold_1": "1/96",
  "real_F_all_decisions_equal_exact_rational_comparisons": true,
  "sp_N_total_calls_inside_exactlib": 1123,
  "sp_N_non_rational_args_count": 0,
  "sigma_cr_rational_args_count": 1123,
  "sigma_cr_exact_min_abs_value": "3/46",
  "float_rounding_absolute_error_bound_rational": "1/1000000000000",
  "all_margins_exceed_float_rounding_bound_by_factor_gt_1000": true,
  "prim_term_quad_c0_negative_branch_executions": 0,
  "max_abs_imaginary_part_of_I1_at_65dps": "0",
  "status": "PASS"
}
```

### 5.5 Certificate-to-Cells 1-to-1 Match and Exact Ring-Assembly Certificate

Two certificates close the gap between the visibility decomposition (Section 5.2) and the final `N/D` string (Section 2):

1. **`reproduced_clean_run/out/certificate_matches_cells.json`** (produced by `scripts/check_certificate_matches_cells.py`, exit code 0): proves the 389 `chi=1` open regions in `visibility_certificate.json` match the 389 cells in `out/cells.json` 1-to-1 with exact `ua, ub` and exact `same_curve` rational-function equality of `L` and `R`:
```json
{
  "matched_visible_cells_between_certificate_and_cells_json": 389,
  "status": "PASS"
}
```

   (`scripts/check_certificate_matches_cells.py` in the bundle; clean-run `logs/certificate_matches_cells.log` archived at `reproduced_clean_run/logs/certificate_matches_cells.log`.)

2. `out/assembly_exact_certificate.json` (produced by `scripts/verify_assembly_exact.py`, PASS): independently re-parses `D_compact.txt` and `N_compact.txt` and re-sums `sqrt(L2_i * L2_j) * sI0` / `sqrt(L2_i * L2_j) * sI1` over all 389 cells from `exact_cells_v2.json`, checking 1-to-1 unique cell keys (`cells_matched_one_to_one = 389`), `r['ok'] is True`, `r['bad'] == []`, no forbidden nodes (`Float, Integral, Sum, Product, Limit, Derivative, RootOf, CRootOf, Piecewise`), no free symbols, and no non-finite constants. Pure commutative-ring expansion `sp.expand(diff, mul=True, log=False, power_exp=True, power_base=True, deep=True)` gives exact structural `Integer(0)` for both `D_compact - D_sum` and `N_compact - N_sum`, and string structure of final answer equals `(N_compact)/(D_compact)` exactly:
```json
{
  "cells_matched_one_to_one": 389,
  "D_difference_after_pure_ring_expansion_is_zero": true,
  "N_difference_after_pure_ring_expansion_is_zero": true,
  "answer_string_exact_N_over_D_structure": true,
  "answer_sha256": "6fc25cb704792f9fb6ca90cbf0281bf087e0dc31bb03cf7e53d31591adee528a",
  "note": "Differences evaluated by exact symbolic ring expansion (mul=True, log=False, power_exp=True, power_base=True, deep=True), never numerically.",
  "status": "PASS"
}
```

Result of Section 5: the full chain from polygon coordinates → event `A` parameter indicator → 803 exact labeled open regions (up to measure-zero curves) → 389 exact visible cell regions → 389 exact closed-form cell integrals `sI0, sI1` → exact ring sums `D_compact, N_compact` → single real-valued expression `(N_compact)/(D_compact)` is certified by exact mathematics and independently executable certificates, with no bare "checked/verified" assertion replacing a proof or certificate.

---

---

## 6. Numerical and Statistical Evidence (Strictly Separate from Proof)

**Explicit evidence-type labels for Section 6:** Sections 6.1 and 6.3 report high-precision / floating-point numerical evaluations and derivative-residual sampling; Section 6.2 reports **deterministic numerical integration** (tanh-sinh quadrature); Section 6.4 reports a finite exact rational grid cross-check (exact at each sampled point, but not a continuous proof and not used in L10); Section 6.5 reports **Monte Carlo / quasi-Monte Carlo** statistical evidence. None of these is used in Section 4's exact derivation.

**Boundary statement:** Nothing in this section is used in the derivation or proof of Section 4. The equality of the submitted string with $\mathbb E[\ln|PQ|\mid A]$ is proved by exact reduction (L2, L10), exact integration (L11–L14), exact algebraic assembly (L16), and exact domain/branch analysis (D4). The checks below are independent numerical and finite-grid cross-checks that guard against implementation mistakes and give human intuition for the magnitude of the exact result.

### 6.1 High-Precision Round-Trip Numerical Evaluation vs Exact-Cell Expression Evaluations (mpmath, Numerical Check Only)

`build_submission.py` re-parses the `FINAL ANSWER:` string extracted from `submission.txt` from scratch with SymPy `parse_expr` and evaluates it with a custom recursive **`mpmath` evaluator at 130 decimal digits** (`exactlib.mp_eval`, which never calls SymPy `evalf` and never produces `AccumulationBounds` intervals). It also separately parses `D_compact.txt` and `N_compact.txt` and evaluates $D$, $N$, $N/D$, and $P(A)=D/L_{\mathrm{per}}^2$ at 130 dps. Clean-run `out/final_verify.json` verbatim:
```json
{
  "rebuilt_submission_byte_identical_to_bundled": true,
  "submission_sha256": "f6a723e8bb95b8eb49e2c4e012ffadb1452595e9f78603072ea91c75a137cd61",
  "submission_bytes": 75943,
  "answer_expr_length_chars": 43029,
  "answer_expr_sha256": "6fc25cb704792f9fb6ca90cbf0281bf087e0dc31bb03cf7e53d31591adee528a",
  "starts_with_PROOF": true,
  "final_answer_extract_meta": {
    "count": 1,
    "trailing": false
  },
  "grade_format_valid": true,
  "grade_verdict": "format-ok",
  "grade_checks": {
    "final_answer_line": true,
    "single_expression": true,
    "vocabulary_ok": true,
    "no_decimal": true,
    "no_unevaluated": true,
    "no_free_symbols": true,
    "parses": true
  },
  "grade_notes": [],
  "roundtrip_value_E_80sig_digits": "1.1727200059728422297096947353038953435583782719644231190224522885129911119852097",
  "N_over_D_80sig_digits": "1.1727200059728422297096947353038953435583782719644231190224522885129911119852097",
  "D_60sig_digits": "854.03295310222064770792469850138661072097741075571951596599",
  "N_60sig_digits": "1001.54152986304028583266018132485535146565927136455498968435",
  "P_A_60sig_digits": "0.530507002639216782559202795605943727256007354873527869735677",
  "abs_diff_roundtrip_vs_exact_totals_json": "2.2452288513e-56",
  "imag_part_abs_of_val": "0.0",
  "exact_cells_totals_json_E": "1.172720005972842229709694735303895343558378271964423119",
  "exact_cells_totals_json_D": "854.032953102220647707924698501386610720977410755719516",
  "exact_cells_totals_json_N": "1001.54152986304028583266018132485535146565927136455499",
  "ALL_VERIFIED": true
}
```

Interpretation:
- `rebuilt_submission_byte_identical_to_bundled: true` and `reproduced_sha256` in Section 7 confirm clean run regenerated `submission.txt` byte-identically.
- `roundtrip_value_E_80sig_digits` equals `N_over_D_80sig_digits` to all 80 digits (`ALL_VERIFIED` requires `abs(ratio_val - val) < 1e-100` at 130 dps, which passed).
- `abs_diff_roundtrip_vs_exact_totals_json = 2.2452288513e-56`: difference between the 130-dps evaluation of the final compact string and the 55-digit decimal string `E_exact` stored in `exact_totals_numeric.json` (itself computed by summing 55-digit rounded cell strings — `run_all_exact_v2.py` stores `nI0`/`nI1` to 55 digits before summing to `E_exact`). A residual of `2.25e-56` is fully explained by 55-digit input rounding (`55`-digit rounding error scale is `~10^-55`), confirming agreement to the full stored precision of `exact_totals_numeric.json`.
- `imag_part_abs_of_val = "0.0"` (zero imaginary part at 130-dps numerical evaluation, consistent with Theorem D4's exact proof).
- **Why `combine_compact.log` shows `4.231190224e-49` while `final_verify.json` shows `2.2452288513e-56`:** in `scripts/combine_compact.py` the intermediate round-trip sanity print evaluates `mp_eval(expr_p, 60)` at 60 dps but compares it against only the first **50 characters** of the stored `E_exact` string (`E_exact[:50]`, i.e. `1.1727...6423119` cut off at character 50, an exact prefix of `1.1727200059728422297096947353038953435583782719644`). The residual `4.231190224e-49` is simply the truncation of that 50-character prefix relative to the full 60-dps value (`1.172720005972842229709694735303895343558378271964423119...`), and its `value to 50 digits:` line prints `1.1727200059728422297096947353038953435583782719644`. The final verification in `scripts/build_submission.py` instead compares the full 130-dps evaluation against the entire 55-digit `E_exact` string, yielding `2.2452288513e-56` explained by 55-digit `nI0`/`nI1` input rounding. Both `submission.txt` files and all four answer strings are byte-identical between the two scripts (`ALL_VERIFIED: true`).

### 6.2 Deterministic Numerical Integration: Independent 50-Digit Per-Cell Quadrature (`hp_quad.py` — Uses No Antiderivatives for Off-Diagonal Cells)

Method (`scripts/hp_quad.py` in the companion bundle, SHA-256 `acefb45ccb5f0586309a79e27ba8c7a06b14576bf9e307afc1c358c96278220b`): for each of the 380 off-diagonal cells, integrate directly over `(u_a, u_b; L(u), R(u))` using `mpmath.quad` (default tanh-sinh quadrature, `mp.mp.dps = 50`, `maxdegree=8` inner, `maxdegree=12` outer). Inner integrand `f(v) = 0.5 * mp.log(b*(v-m)^2 + cr^2/b)` is split at the closest-approach point `m(u)` whenever `L < m < R` to assist quadrature near the minimum of distance (no singularities inside cell, only endpoint log behavior when `cr` vanishes at slab endpoint `u`). Outer interval `[ua, ub]` is split into 4 equal subintervals and outer `I0 = ∫ (R-L) du` also integrated by `mpmath.quad` independently of closed-form primitives. Diagonal cells use their exact closed forms (`1` and `ln(ell_i) - 3/2` — note using closed forms on diagonal means diagonal quadrature is analytic; off-diagonal 380 cells are integrated purely numerically by quadrature).

Clean-run `out/verify_against_hp.json` and `hp_quad_summary.json`:
```json
{
  "num_cells": 389,
  "max_abs_I0_diff": "5.7143e-51",
  "max_abs_I1_diff": "4.6163e-50",
  "max_abs_I0_cell": [
    0,
    2,
    6
  ],
  "max_abs_I1_cell": [
    1,
    7,
    2
  ],
  "D_hp_full": "854.032953102220647707924698501386610720977410755721339",
  "N_hp_full": "1001.541529863040285832660181324855351465659271364556248",
  "E_hp_full": "1.172720005972842229709694735303895343558378271964422089",
  "PA_hp_full": "0.5305070026392167825592027956059437272560073548735290021",
  "D_abs_diff_vs_exact": "1.8229695e-48",
  "N_abs_diff_vs_exact": "1.2576598e-48",
  "E_abs_diff_vs_exact": "1.0302624e-51"
}
```

```json
{
  "D": "854.032953102220647707924698501386610720977411",
  "N": "1001.54152986304028583266018132485535146565927",
  "D_over_L2": "0.530507002639216782559202795605943727256007355",
  "E": "1.17272000597284222970969473530389534355837827"
}
```

Agreement achieved:
- Per-cell maximum absolute discrepancies between exact-expression values (`nI0, nI1` at 55-digit strings) and 50-digit quadrature:
  - $\max |I_0^{\mathrm{exact}} - I_0^{\mathrm{quad}}| = 5.7143e-51$ (at cell `[0, 2, 6]`),
  - $\max |I_1^{\mathrm{exact}} - I_1^{\mathrm{quad}}| = 4.6163e-50$ (at cell `[1, 7, 2]`).
- Totals: $D_{\mathrm{quad}} = 854.032953102220647707924698501386610720977410755721339$, $N_{\mathrm{quad}} = 1001.541529863040285832660181324855351465659271364556248$, $E_{\mathrm{quad}} = N_{\mathrm{quad}}/D_{\mathrm{quad}} = 1.172720005972842229709694735303895343558378271964422089$.
- Differences from exact totals: $|D - D_{\mathrm{quad}}| = 1.8229695e-48$, $|N - N_{\mathrm{quad}}| = 1.2576598e-48$, $|E - E_{\mathrm{quad}}| = 1.0302624e-51$ — agreement to roughly **50 decimal places**, at the 50-digit working precision of quadrature. Also `hp_quad_cells.json` was **byte-identical** to reference in clean run (`reference_hashes.json` match `true`).

### 6.3 Floating-Point Outer Antiderivative Differentiation Residual Sampling (`verify_antiderivatives.py` — Numerical Evidence Only)

Method: recomputes $G_R$ and $G_L$ via `exactlib.boundary_prim_subinterval` for each of the 380 off-diagonal cells and each `cr`-sign subinterval (1 subinterval per cell here, so 380 subintervals). Substitutes $u \to u_{\mathrm{real}}$ (`real=True` symbol so SymPy differentiates `re`, `im`, `polylog`, `log` cleanly for real variable) and differentiates `G_R - G_L` symbolically with `sp.diff(..., u_real)`. Compares `dG/du` against `Phi(u, R(u)) - Phi(u, L(u))` at **5 exact rational interior points per subinterval** `ut = a + (bb - a)*2k/12` for `k = 1, 2, 3, 4, 5` (i.e., fractions `1/6, 1/3, 1/2, 2/3, 5/6` of the subinterval — all strictly inside `(a, bb)`), totaling `380 × 5 = 1,900` test points. Evaluation uses pure `mpmath` at **70 decimal digits** (`mp.polylog` and complex arithmetic directly, never SymPy `evalf`).

Also checked symbolically once: the inner `v`-antiderivative derivative residual `sp.simplify(sp.diff(Fs, vs) - log(Delta)/2)` is exact SymPy **`0`** (`inner_primitive_symbolic_derivative_residual: "0"`).

Clean-run `out/verify_antiderivatives.json`:
```json
{
  "cells_checked": 380,
  "total_test_points": 1900,
  "inner_primitive_symbolic_derivative_residual": "0",
  "max_residual": "4.0026102e-69",
  "worst_cell": [
    1,
    8,
    1
  ],
  "num_failures": 0,
  "failures_sample": [],
  "elapsed_sec": 51.25
}
```

Result: `num_failures: 0`, `max_residual = 4.0026102e-69` (at cell `[1, 8, 1]`) — pure roundoff at 70 decimal digits (`~10^-69`). This independently confirms that our outer antiderivative formulas (partial fractions, `log` by-parts terms, `atan` primitive, real `F(x)` `Li_2` formulas, and complex conjugate `re(polylog(2, t/a_r))` primitive) differentiate back to the correct integrand at all 1,900 sampled interior points. (As stated in Section 4.6, Lemma L14 proves this derivative identity analytically everywhere on each open subinterval; this test is numerical corroboration.)

### 6.4 Exact Rational 1,166,400-Point Finite Grid Cross-Check (`verify_cells.py` — Exact at Sampled Points, Not Used in Proof)

`scripts/verify_cells.py` (in the bundle at `scripts/verify_cells.py`, pure `Fraction` stdlib geometry from `poly_exact.py`) checks `out/cells.json` on the `120 × 120` grid of exact rational midpoints:
$$u_k = \frac{2k+1}{240}\quad(k=0,\dots,119),\qquad v_l = \frac{2l+1}{240}\quad(l=0,\dots,119).$$
For each `(i, j)` and each `(u_k, v_l)`, it computes `in_cells` (whether `v_l` lies in `[L(u_k), R(u_k)]` for a cell with `ua <= u_k <= ub` — closed-interval membership) and compares against exact `seg_in_poly(P_i(u_k), Q_j(v_l))`. Total exact rational point tests: `81 × 120 × 120 = 1,166,400` across all pairs (grid loop runs `120×120` per pair = `14,400` per pair × `81` = `1,166,400`). Clean-run `out/verify_cells_result.json`:
```json
{
  "grid_M": 120,
  "exact_point_checks": 1166400,
  "mismatches": 0,
  "elapsed_seconds": 371.19
}
```

`mismatches: 0` over all **1,166,400** exact rational point checks (each an exact `Fraction` statement, zero floats). As explained in Section 4.6 (row III-sample), this is an exact finite-grid cross-check and is **not** needed for — nor used in — the continuous exhaustiveness and disjointness proof of Lemma L10.

### 6.5 Monte Carlo / Quasi-Monte Carlo Evidence: Whole-Boundary Sobol Sampling Directly on Arc Length (No Cells Used)

Method (`scripts/qmc_direct.py` in the bundle, SHA-256 `f04a134d8397f248e646f391449fb3fc6e17f7e8bb598a652c02d01b931c9682`, numerical evidence only): samples pairs `(u1, u2)` from 8 independent scrambled Sobol sequences in dimension 2 (`scipy.stats.qmc.Sobol(d=2, scramble=True, seed=1000+r)` for `r = 0..7`, each generating `2^20 = 1,048,576` points via `random_base2(m=20)`, total **8,388,608** sampled pairs). Maps first coordinate `sP = U[:,0]*L` and second `sQ = U[:,1]*L` to boundary arc length (`L = sum ell_i` in float64) by locating edge via cumulative perimeter and local linear interpolation on that edge. Tests segment containment with a vectorized float segment-midpoint routine (`inside_poly_vec` / `visible_vec` with float tolerances `1e-18`, `1e-8`, `1e-12` — purely heuristic float visibility, appropriate only for QMC evidence). Computes per scramble `P(A) ≈ nA/N_points`, `E[ln|PQ| * 1_A] = sum_{visible} ln(dist) / N_points` (equals `N / L^2` in exact math), and `E[ln|PQ| | A]` = mean of `ln(dist)` over visible samples. Reports mean and standard error `std(ddof=1)/sqrt(8)` across the 8 scrambles.

Clean-run `out/qmc_direct.json`:
```json
{
  "PA_mean": 0.5305068492889404,
  "PA_se": 6.6336209332968435e-06,
  "N_over_L2_mean": 0.6221405576011712,
  "N_over_L2_se": 1.5520029767363678e-05,
  "E_cond_mean": 1.1727286045306293,
  "E_cond_se": 1.7302805973015915e-05,
  "reps": 8,
  "n_per_rep": 1048576,
  "PA_reps": [
    0.5305156707763672,
    0.5305013656616211,
    0.5304861068725586,
    0.5305109024047852,
    0.5304746627807617,
    0.5305328369140625,
    0.5305147171020508,
    0.5305185317993164
  ],
  "N_over_L2_reps": [
    0.6221818995053553,
    0.6221087401741747,
    0.6220767842523176,
    0.6221395754825703,
    0.6220882177978542,
    0.6221752857734032,
    0.6221698809135663,
    0.6221840769101273
  ],
  "E_cond_reps": [
    1.1727870330292824,
    1.1726807515345496,
    1.1726542433311309,
    1.1727177946059844,
    1.1727010947834,
    1.1727366196452516,
    1.1727664866908576,
    1.1727848126245777
  ]
}
```

Comparison with exact quantities (numerical comparison only):
- $\mathbb P(A)$: QMC mean `± SE` = `0.5305068493 ± 6.634e-06` (`0.53050685 ± 0.00001` to 5 decimals of SE) vs exact `P(A)` = `0.53050700264`; signed difference = `-1.534e-07`, about `-0.02` standard errors.
- Unnormalized expectation $\mathbb E[\ln|PQ|\,\mathbf 1_A]$ (that is `N/L_per^2`, where `L_per` is the perimeter length): QMC mean `± SE` = `0.6221405576 ± 1.552e-05` vs exact `N/L_per^2` ≈ `0.622136175304` (25 digits from clean-run exact totals: `0.6221361753036969337630548`; clean-run `D/L_per^2 = P(A)` exact string is `0.5305070026392167825592027956059437272560073548735278697`); difference ≈ `+4.38e-06` (about `+0.28` SE).
- Conditional mean $\mathbb E[\ln|PQ|\mid A]$: QMC mean `± SE` = `1.17272860 ± 0.00002` vs exact `1.17272001`; difference `+8.60e-06`, about `+0.50` standard errors.

All three QMC estimators agree with the exact value well within one standard error, independently of cell decomposition and antiderivatives. Clean-run `qmc_close` check against reference values (`< 1e-12` on means and SEs) also passed (`checks['qmc_reproduced']: true`).

---


## 7. Reproduction, Validation Evidence, Versions, Commands, Expected Outputs, and Artifact Index

### 7.0 Obtaining the Bundle and Verifying External Digests (Before Any Computation)

You do **not** need the bundle to read the proof or the exact answer in this report — they are complete here. To execute the scripts and machine-check the full JSON certificates from clean inputs, obtain the canonical bundle in either of two equivalent ways (both verified byte-identical to each other):

- **Way A — Companion zip `MB14-OWN-P050-self-contained-bundle.zip`.**
  From the directory containing `MB14-OWN-P050-self-contained-bundle.zip` and `MB14-OWN-P050-self-contained-bundle.zip.sha256` (before extracting), verify the outer SHA-256 and zip integrity, then extract:

  ```bash
  sha256sum -c MB14-OWN-P050-self-contained-bundle.zip.sha256
  python -c "import zipfile; z=zipfile.ZipFile('MB14-OWN-P050-self-contained-bundle.zip'); print(len([n for n in z.namelist() if not n.endswith('/')]), z.testzip()); z.extractall('.')"
  ```

  Expected outputs of the two commands: first line `MB14-OWN-P050-self-contained-bundle.zip: OK` (exit code `0`); second command prints `100 None` on its stdout line (`100` non-directory entries, `testzip()` returns `None`). After extraction, `cd MB14-OWN-P050-bundle` — every file lives under that single top-level folder, and all commands below are run with working directory set to `MB14-OWN-P050-bundle/`.

- **Way B — From `MB14-OWN-P050-self-contained-report.md` alone (pure Python standard library, no zip needed).**
  In the sibling canonical file `MB14-OWN-P050-self-contained-report.md` (SHA-256 `e013270359d38abc056d2315dc74d2a386c8a04360aa2206c99be4550c2ba37c`, 1,750,543 bytes), **Section 1.2** contains a self-contained standard-library extractor between the marker lines `# === BEGIN SELF-EXTRACTOR SCRIPT ===` and `# === END SELF-EXTRACTOR SCRIPT ===`. Save the Python code between (or including) those markers as `extract_from_report.py` and run:

  ```bash
  python3 -I extract_from_report.py MB14-OWN-P050-self-contained-report.md out_extracted
  ```

Expected output of Way B (JSON — exact byte count and 98-file manifest verification, also verified directly during the preparation of this final report):

```json
{
  "status": "PASS",
  "files_extracted": 99,
  "payload_bytes_total": 1475437,
  "manifest_verification": {
    "manifest_entries_checked": 98,
    "manifest_all_match": true
  }
}
```

`out_extracted/` then contains the 99 non-report files of the bundle (`scripts/`, `certificates/`, `submission.txt`, `proof_body.txt`, `SHA256SUMS.txt`, `reproduced_clean_run/`, etc.) byte-identical to Way A. Only `MB14-OWN-P050-self-contained-report.md` itself is not emitted by the extractor (it is the container).

**External non-circular digest files (siblings of the zip in `MB14-OWN-P050/`).**
`MB14-OWN-P050-self-contained-bundle.zip.sha256` (106 bytes, SHA-256 `65170fb90e770d7f923cce68b0de7d15f18cccab977d787a2a458ba5d45f14a2`) contains one line:
```text
247635c4dd0daf8ab44a044329260c582aacdb77905a10b33adf4a6df07ebb58  MB14-OWN-P050-self-contained-bundle.zip
```
`DELIVERY_SHA256.txt` (1,338 bytes, SHA-256 `9c36d1f2678674375933f9ddbff46c4db3454cb5e13074b5eda345a530bb662c`) contains verbatim:
```text
# External SHA-256 digests and byte sizes (non-circular, kept outside the zip).
# Verify in any directory containing these 3 sibling files by running: sha256sum -c DELIVERY_SHA256.txt
e013270359d38abc056d2315dc74d2a386c8a04360aa2206c99be4550c2ba37c  MB14-OWN-P050-self-contained-report.md
247635c4dd0daf8ab44a044329260c582aacdb77905a10b33adf4a6df07ebb58  MB14-OWN-P050-self-contained-bundle.zip
f6a723e8bb95b8eb49e2c4e012ffadb1452595e9f78603072ea91c75a137cd61  submission.txt

# Byte sizes:
# MB14-OWN-P050-self-contained-report.md: 1750543 bytes
# MB14-OWN-P050-self-contained-bundle.zip: 702048 bytes
# submission.txt: 75943 bytes

# Bundle-internal manifest (inside MB14-OWN-P050-bundle/SHA256SUMS.txt; verify inside extracted bundle root with: sha256sum -c SHA256SUMS.txt):
# SHA256SUMS.txt SHA-256: b348ce6985663683891530ccd482a37c74ae261d5e7952a262119b71d0d0c906 (10467 bytes, 98 listed files)

# Self-test status: PASS (99 non-report files extracted from the standalone report by its Section 1.2 extractor via isolated `python3 -I` with SymPy absent; every extracted file SHA-256 matched and `sha256sum -c SHA256SUMS.txt` exited 0; zip `testzip()` OK and all 100 zip entries verified byte-identical).
# Clean-extraction canonical run status: clean_run_all_passed=true in 374.778 s (17/17 pipeline steps exit 0, 14/14 checks true).
```

Running `sha256sum -c DELIVERY_SHA256.txt` in a directory containing those three sibling files prints:
```text
MB14-OWN-P050-self-contained-report.md: OK
MB14-OWN-P050-self-contained-bundle.zip: OK
submission.txt: OK
```
with exit code `0`. (Note: `DELIVERY_SHA256.txt` comments mention `SHA256SUMS.txt` and self-test results; its only non-comment lines are the three `<sha256>  <filename>` lines shown, so `sha256sum -c` checks exactly those 3 files.)

---

### 7.1 Clean-Extraction Procedure Executed for the Packaged Clean Run


The following procedure was actually executed for the clean run reported here (clean run of `p050_final_source_v3` source archive):

1. Created a clean source archive containing **only** the 47 canonical source files under top-level folder `MB14-OWN-P050-bundle/` (no `out/`, no `logs/`, no `__pycache__`, no `.pyc`, no report file). Archive SHA-256:
   `60fdef83b88a93e6d5d8c6072f718c456db451a8000a1790865c06cad55cdcf7` (recorded in `reproduced_clean_run/clean_source_manifest.json`).
2. Removed any previous test directory and created a **brand-new empty directory**, extracted only this archive into it, and verified the extracted tree contained **only** the top-level files and directories:
   `DEPENDENCIES.json`, `README.md`, `proof_body.txt`, `submission.txt`, `certificates/`, `expected/`, `inputs/`, `reference_logs/`, `scripts/` — **no `out/` and no `logs/` directories existed** prior to running.
3. Executed from inside the extracted `MB14-OWN-P050-bundle/` root (working directory = bundle root) with environment variable `PYTHONDONTWRITEBYTECODE=1` and Python 3.11.2 interpreter (`python` on `PATH` in the dependency environment; no absolute interpreter path is stored anywhere in scripts or clean-run logs — all displayed commands in `reproduce_all.py` and `logs/` use relative `python scripts/...`, and all script file paths resolve via `Path(__file__).resolve().parents[1]`):
   `PYTHONDONTWRITEBYTECODE=1 python -u scripts/reproduce_all.py`
4. `reproduce_all.py` runs 17 steps (several branches in parallel via `ThreadPoolExecutor(max_workers=3)`, with inner multiprocessing `Pool(8)` for cell-level jobs). All 17 steps exited with code `0`, and the script itself exited with code `0` and wrote `out/repro_summary.json` with **`clean_run_all_passed: true`** in **`374.778` seconds** total wall time.
5. After `reproduce_all.py` completed, two standalone audits were run inside that same clean directory from bundle root:
   - `python audit_branch_thresholds.py audit_branch_thresholds_result.json` → PASS (results in Section 5.4).
   - `python root_status_crosscheck.py root_status_crosscheck_result.json` → PASS (results in Section 5.2).
   And separately, in a fresh directory containing only `certificates/` copied from the bundle, the two stdlib verifiers were run under isolated `python3 -I` with SymPy absent → both PASS with exit code 0 (Section 5.2).

All clean-run `out/` and `logs/` files produced by `reproduce_all.py` are archived **unedited** in the zip under `reproduced_clean_run/out/` and `reproduced_clean_run/logs/` (all SHA-256 hashes listed in Section 7.4).

### 7.2 Dependency and Runtime Versions (Exact Environment Used)

`DEPENDENCIES.json` (in the bundle root; complete verbatim content below) declares:
- Python: **CPython 3.11.2** (`3.11.2 (main, Oct 7 2026, 12:35:07) [GCC 12.2.0]`), Linux x86_64.
- Packages: `sympy==1.14.0`, `mpmath==1.3.0`, `numpy==2.4.6`, `scipy==1.17.1`.
- Pure-stdlib modules (no third-party imports): `certificates/verify_geometry_certificate.py`, `certificates/verify_visibility_certificate.py`, `scripts/poly_exact.py`, `scripts/cells.py`, `scripts/verify_cells.py`, `scripts/certify_decomposition.py`, `scripts/geom_check.py`.
- Format validator provenance: `scripts/format_grade.py` extracted from `mathbench/grade.py` short-answer section at commit `77ba8f01d4e7dd85ed3700da89920ed064bf0723` (package Lean imports removed).

Verbatim `DEPENDENCIES.json` (917 bytes, SHA-256 `210aa517b8a93128233d75e9c0b2925825d4e0709934919e7f542a075b076ca1`):

```json
{
  "python_version": "3.11.2",
  "python_version_full": "3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]",
  "implementation": "CPython",
  "platform": "Linux-6.12.120-x86_64-with-glibc2.36",
  "machine": "x86_64",
  "packages": {
    "sympy": "1.14.0",
    "mpmath": "1.3.0",
    "numpy": "2.4.6",
    "scipy": "1.17.1"
  },
  "stdlib_only_for_primary_certificates": [
    "certificates/verify_geometry_certificate.py",
    "certificates/verify_visibility_certificate.py",
    "scripts/poly_exact.py",
    "scripts/cells.py",
    "scripts/verify_cells.py",
    "scripts/certify_decomposition.py",
    "scripts/geom_check.py"
  ],
  "mathbench_source_commit_for_format_validator": "77ba8f01d4e7dd85ed3700da89920ed064bf0723",
  "format_validator_provenance": "scripts/format_grade.py is extracted verbatim from mathbench/grade.py (short-answer section, package-relative Lean imports removed) at the commit above."
}
```

If packages are not already installed, install the exact pinned versions with:
`python -m pip install sympy==1.14.0 mpmath==1.3.0 numpy==2.4.6 scipy==1.17.1`

Clean-run `repro_summary.json` `runtime_versions` recorded at start of clean run:
```json
{
  "python_version": "3.11.2",
  "python_full": "3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]",
  "platform": "Linux-6.12.120-x86_64-with-glibc2.36",
  "sympy": "1.14.0",
  "mpmath": "1.3.0",
  "numpy": "2.4.6",
  "scipy": "1.17.1"
}
```

Version-sensitivity note: exact string hashes of symbolic expressions (`sI0`, `sI1`) and of `D_compact`/`N_compact` depend on SymPy's deterministic polynomial printing and factor ordering; they are guaranteed byte-identical with **SymPy 1.14.0**. The pure-stdlib geometry and visibility certificate verifiers, exact ring identities, and mathematical proofs do not depend on SymPy string formatting.

### 7.3 Commands and Expected Outputs on Extracted Bundle

Run all commands from inside extracted bundle root `MB14-OWN-P050-bundle/` (or any directory name — scripts resolve relative to themselves):

**(A) Integrity check of bundle (before running anything):**
`sha256sum -c SHA256SUMS.txt`
Expected: every listed file prints `OK` and exit code `0`. Pure-Python cross-platform alternative:
`python -c "import hashlib,pathlib; ok=all(hashlib.sha256(pathlib.Path(l.split('  ',1)[1]).read_bytes()).hexdigest()==l.split('  ',1)[0] for l in pathlib.Path('SHA256SUMS.txt').read_text().splitlines() if l); print('SHA256SUMS all match:', ok); assert ok"`
Expected output: `SHA256SUMS all match: True`.

**(B) Pure-stdlib primary certificate verifiers (no SymPy needed, ~2 seconds):**
- `python certificates/verify_geometry_certificate.py`
  Expected: prints JSON ending with `"nonadjacent_edge_pairs_proven_disjoint": 27` and `"status": "PASS"`, `signed_double_area: 84`, `area: 42`, `reflex_vertices: [[4, 7], [5, 4], [7, 2]]`; exit code `0`.
- `python certificates/verify_visibility_certificate.py`
  Expected: prints JSON with `"status": "PASS"`, `"pairs_checked": 81`, `"offdiagonal_u_slabs": 377`, `"labeled_regions_total": 803`, `"visible_cells_chi1": 389`, `"invisible_regions_chi0": 414`, exit code `0` with no traceback (every mathematical check uses Python `assert` on exact arithmetic, so `status: PASS` and exit code 0 certify 0 failed assertions); exact numeric counters listed in Section 5.2 except `elapsed_seconds` (~1.8–2.5 s).

**(C) Full canonical pipeline from clean state (~6–10 minutes):**
`PYTHONDONTWRITEBYTECODE=1 python -u scripts/reproduce_all.py`
Expected behavior:
- Regenerates `certificates/visibility_certificate.json` into `out/visibility_certificate_regenerated.json` and checks byte-identity: log line `Certificate regeneration byte-identical: True (7beee4514f75e708910ca410e873c7802a41f0daaa418a189a52dab3442abd9b)`.
- Writes all per-step logs to `logs/<step>.log` and orchestrator progress to `logs/reproduce_all.log` (stdout also).
- Finishes with `out/repro_summary.json` having `"clean_run_all_passed": true` and **all 14 boolean entries in `"checks"` equal to `1/96` (≈ 0.0104166667)true`**:
```json
{
  "geometry_certificate_PASS": true,
  "visibility_certificate_PASS_389_visible_803_total": true,
  "certificate_regenerated_byte_identical": true,
  "all_timing_free_reference_files_byte_identical": true,
  "exact_cells_symbolic_strings_identical_ignoring_timing": true,
  "exact_totals_json_identical_to_reference": true,
  "grid_1166400_checks_zero_mismatches": true,
  "antiderivatives_all_1900_points_pass": true,
  "hp_quadrature_matches_exact_to_45_digits": true,
  "qmc_reproduced": true,
  "submission_format_and_roundtrip_ALL_VERIFIED": true,
  "expression_real_domain_certificate_PASS": true,
  "expression_exact_leaves_certificate_PASS": true,
  "assembly_exact_ring_identity_certificate_PASS": true
}
```

Per-step commands, exit codes, and actual clean-run timings (from `out/repro_summary.json` `"steps"`; every command displayed relative to bundle root):
| Step name | Command (run with `cwd` = bundle root) | Exit code | Elapsed (s) | Log file |
|---|---|---|---|---|
| `verify_geometry_certificate` | `python certificates/verify_geometry_certificate.py out/geometry_certificate_verification.json` | 0 | 0.069 | `logs/verify_geometry_certificate.log` |
| `geom_check` | `python scripts/geom_check.py` | 0 | 0.076 | `logs/geom_check.log` |
| `certify_decomposition_regen` | `python scripts/certify_decomposition.py out/visibility_certificate_regenerated.json` | 0 | 0.339 | `logs/certify_decomposition_regen.log` |
| `verify_visibility_certificate` | `python certificates/verify_visibility_certificate.py certificates/visibility_certificate.json out/visibility_certificate_verification.json` | 0 | 1.975 | `logs/verify_visibility_certificate.log` |
| `cells` | `python scripts/cells.py` | 0 | 0.645 | `logs/cells.log` |
| `certificate_matches_cells` | `python scripts/check_certificate_matches_cells.py` | 0 | 0.096 | `logs/certificate_matches_cells.log` |
| `verify_cells_1_166M` | `python scripts/verify_cells.py` | 0 | 371.275 | `logs/verify_cells_1_166M.log` |
| `run_all_exact_v2` | `python scripts/run_all_exact_v2.py` | 0 | 30.871 | `logs/run_all_exact_v2.log` |
| `combine_compact` | `python scripts/combine_compact.py` | 0 | 26.036 | `logs/combine_compact.log` |
| `build_submission_verify` | `python scripts/build_submission.py` | 0 | 17.011 | `logs/build_submission_verify.log` |
| `verify_antiderivatives` | `python scripts/verify_antiderivatives.py` | 0 | 52.019 | `logs/verify_antiderivatives.log` |
| `verify_expression_real_domains` | `python scripts/verify_expression_real_domains.py` | 0 | 5.465 | `logs/verify_expression_real_domains.log` |
| `verify_expression_exact_leaves` | `python scripts/verify_expression_exact_leaves.py` | 0 | 5.557 | `logs/verify_expression_exact_leaves.log` |
| `verify_assembly_exact` | `python scripts/verify_assembly_exact.py` | 0 | 33.925 | `logs/verify_assembly_exact.log` |
| `hp_quad` | `python scripts/hp_quad.py` | 0 | 268.621 | `logs/hp_quad.log` |
| `qmc_direct` | `python scripts/qmc_direct.py` | 0 | 19.927 | `logs/qmc_direct.log` |
| `verify_against_hp` | `python scripts/verify_against_hp.py` | 0 | 0.119 | `logs/verify_against_hp.log` |

Clean-run `logs/reproduce_all.log` verbatim (`2,724` bytes — shows all relative `python scripts/...` commands and overall `clean_run_all_passed = True`):
```text
[10:47:51] Reproduction started (bundle-relative paths only)
[10:47:51] START verify_geometry_certificate: python certificates/verify_geometry_certificate.py out/geometry_certificate_verification.json
[10:47:51] END verify_geometry_certificate: exit=0 elapsed=0.069s
[10:47:51] START geom_check: python scripts/geom_check.py
[10:47:51] END geom_check: exit=0 elapsed=0.076s
[10:47:51] START certify_decomposition_regen: python scripts/certify_decomposition.py out/visibility_certificate_regenerated.json
[10:47:52] END certify_decomposition_regen: exit=0 elapsed=0.339s
[10:47:52] Certificate regeneration byte-identical: True (7beee4514f75e708910ca410e873c7802a41f0daaa418a189a52dab3442abd9b)
[10:47:52] START verify_visibility_certificate: python certificates/verify_visibility_certificate.py certificates/visibility_certificate.json out/visibility_certificate_verification.json
[10:47:54] END verify_visibility_certificate: exit=0 elapsed=1.975s
[10:47:54] START cells: python scripts/cells.py
[10:47:54] END cells: exit=0 elapsed=0.645s
[10:47:54] START certificate_matches_cells: python scripts/check_certificate_matches_cells.py
[10:47:54] END certificate_matches_cells: exit=0 elapsed=0.096s
[10:47:54] START verify_cells_1_166M: python scripts/verify_cells.py
[10:47:54] START run_all_exact_v2: python scripts/run_all_exact_v2.py
[10:47:54] START hp_quad: python scripts/hp_quad.py
[10:48:25] END run_all_exact_v2: exit=0 elapsed=30.871s
[10:48:25] START combine_compact: python scripts/combine_compact.py
[10:48:51] END combine_compact: exit=0 elapsed=26.036s
[10:48:51] START build_submission_verify: python scripts/build_submission.py
[10:49:08] END build_submission_verify: exit=0 elapsed=17.011s
[10:49:08] START verify_antiderivatives: python scripts/verify_antiderivatives.py
[10:50:00] END verify_antiderivatives: exit=0 elapsed=52.019s
[10:50:00] START verify_expression_real_domains: python scripts/verify_expression_real_domains.py
[10:50:06] END verify_expression_real_domains: exit=0 elapsed=5.465s
[10:50:06] START verify_expression_exact_leaves: python scripts/verify_expression_exact_leaves.py
[10:50:11] END verify_expression_exact_leaves: exit=0 elapsed=5.557s
[10:50:11] START verify_assembly_exact: python scripts/verify_assembly_exact.py
[10:50:45] END verify_assembly_exact: exit=0 elapsed=33.925s
[10:52:23] END hp_quad: exit=0 elapsed=268.621s
[10:52:23] START qmc_direct: python scripts/qmc_direct.py
[10:52:43] END qmc_direct: exit=0 elapsed=19.927s
[10:52:43] START verify_against_hp: python scripts/verify_against_hp.py
[10:52:43] END verify_against_hp: exit=0 elapsed=0.119s
[10:54:06] END verify_cells_1_166M: exit=0 elapsed=371.275s
[10:54:06] clean_run_all_passed = True in 374.778 s
```

**(D) Quick format-only check of `submission.txt` without full integration:**
`python -c "import json,sys; sys.path.insert(0,'scripts'); from format_grade import grade_short; it=json.load(open('inputs/problem_statement.json')); r=open('submission.txt').read(); g=grade_short(it,r); print(g['format_valid'], g['checks'], g['notes'])"`
Expected output (single line): `True {'final_answer_line': True, 'single_expression': True, 'vocabulary_ok': True, 'no_decimal': True, 'no_unevaluated': True, 'no_free_symbols': True, 'parses': True} []`.

**(E) Standalone extra audits (after `reproduce_all.py` has created `out/cells.json`):**
- `python audit_branch_thresholds.py audit_branch_thresholds_result.json` (passing an explicit fresh output path in the bundle root leaves the archived copy under `reproduced_clean_run/` untouched). Expected: exit code `0`, JSON with `"status": "PASS"` and exact values listed in Section 5.4 (deterministic except no timing fields — output JSON content is byte-identical to `reproduced_clean_run/audit_branch_thresholds_result.json`).
- `python root_status_crosscheck.py root_status_crosscheck_result.json` (explicit fresh output path in bundle root). Expected: exit code `0`, deterministic JSON byte-identical to `reproduced_clean_run/root_status_crosscheck_result.json` and to the JSON quoted in Section 5.2 (seeded `random.Random(20261222)`; no timing fields in this JSON).

**Determinism / byte-identity summary (`repro_summary.json` comparisons):**
The following 7 reference-compared files were **byte-identical** between clean run and reference (`expected/reference_hashes.json`):
| Relative path | Bytes | SHA-256 (reproduced == reference) | `byte_identical_match` |
|---|---|---|---|
| `out/cells.json` | 61417 | `bf1c4f32e86db803339cd23d02ad69be95ecc1ab1de5cc5d0370bb9beaa9868e` | `True` |
| `out/exact_totals_numeric.json` | 295 | `412a75164d7fba40c525f61261ffbd9846a65f30f63b30d91eb38c5f600fd8ae` | `True` |
| `out/D_compact.txt` | 2500 | `01df79eae86453f4c45f0aa3d31665c5b821eb9e8257548c3c5cce75fc6ebe5c` | `True` |
| `out/N_compact.txt` | 40524 | `b0ba610769423e38619b8e6e4b73ab3df43ec6bd53fa4d0406e10a1efb2c834d` | `True` |
| `out/answer_compact_v1.txt` | 43029 | `6fc25cb704792f9fb6ca90cbf0281bf087e0dc31bb03cf7e53d31591adee528a` | `True` |
| `submission.txt` | 75943 | `f6a723e8bb95b8eb49e2c4e012ffadb1452595e9f78603072ea91c75a137cd61` | `True` |
| `out/hp_quad_cells.json` | 47582 | `d442f3d93d8d7104b829860ce00d0309256ffc10d54e7d0296fc05766c5f4ae2` | `True` |

Additionally:
- `out/exact_cells_v2.json` contains per-cell runtime field `"sec"` (wall seconds taken per cell), which naturally varies between runs. After removing only `"sec"`, canonical JSON (`sort_keys=True, separators=(',', ':')) SHA-256:
  - reproduced: `621940385485936368fe7b0908606b3de41985a126eb239bb5ebbd110bcacd81`
  - reference: `621940385485936368fe7b0908606b3de41985a126eb239bb5ebbd110bcacd81`
  - match: **`True`** (every cell's symbolic strings `sI0` and `sI1` are byte-identical, and 55-digit `nI0, nI1` strings are also identical!).
- `out/certificate_matches_cells.json`, `out/assembly_exact_certificate.json`, `out/expression_exact_leaves_certificate.json`, `out/expression_domain_certificate.json`, `out/final_verify.json` do not contain timing fields (verified: none of these files contains a timing key) and are deterministic.
- JSONs containing `elapsed_seconds` or `elapsed_sec` (`verify_cells_result.json`, `visibility_certificate_verification.json`, `verify_antiderivatives.json`) naturally differ only in those timing fields; all mathematical fields are identical (comparisons in `repro_summary.json` use `mismatches == 0`, `num_failures == 0`, `max_residual < 1e-50`, and exact region counts, not timing fields).

### 7.4 Complete File Manifest and Non-Circular Hashes

Inside the zip, every file lives under top-level folder `MB14-OWN-P050-bundle/`.
- `SHA256SUMS.txt` (inside bundle root) lists `<sha256>  <relative_path>` for all **98** bundle files other than `SHA256SUMS.txt` itself and `MB14-OWN-P050-self-contained-report.md`. Its own SHA-256 is **`b348ce6985663683891530ccd482a37c74ae261d5e7952a262119b71d0d0c906`** (`10467` bytes), and its full verbatim text is reproduced below.
- The SHA-256 and byte count of `MB14-OWN-P050-self-contained-report.md` itself (which is inside the zip) are given in external `DELIVERY_SHA256.txt` and the delivery message (and `SHA256SUMS.txt`'s hash above lets you verify `SHA256SUMS.txt` before using it).
- The outer zip's SHA-256 is in external `MB14-OWN-P050-self-contained-bundle.zip.sha256` and `DELIVERY_SHA256.txt` and the delivery message.

Below is `SHA256SUMS.txt` content verbatim (all 98 lines, every hash computed from the canonical bundle files; we verified `sha256sum -c SHA256SUMS.txt` exits `0` with 98 `OK` lines on the byte-exact extracted tree, both before and after pipeline runs because the manifest lists `reproduced_clean_run/out/...` rather than freshly generated root `out/...`):

```text
658a4394586109f1aa2f698a891e98e30a5296f4b8fb4e58da365a3ee960e55c  BUNDLE_CONTENTS_AND_PROVENANCE.md
210aa517b8a93128233d75e9c0b2925825d4e0709934919e7f542a075b076ca1  DEPENDENCIES.json
26dee8c5aa4dc09e9811c6bd49492aeada90968927a77199a7d2874e0a85338b  README.md
c08327b4f6dfd343176d4d3525403de5aafdaf8577764af6c6fda332ff300e96  audit_branch_thresholds.py
0579afda9df52f8f0a7e88aa1a8273cb00978ad711f23d42fafb0f552546a74f  certificates/geometry_certificate.json
546118b2655323afcadcf7caa9cc4d35f25c19cf7e2143620b07f38a842dd235  certificates/verify_geometry_certificate.py
5df7fcf24dec9ee6749165911dd55479a031a43f2afa46ccd9dfbfc118d6ce51  certificates/verify_visibility_certificate.py
7beee4514f75e708910ca410e873c7802a41f0daaa418a189a52dab3442abd9b  certificates/visibility_certificate.json
58b7763618a45fe0847ed58e6ddbc8d4d86f4a2058be72753b0f53d3ec8dd59a  certificates/visibility_certificate_verification.json
ce3d4f36efb2ab0f73f506d5a72a50e85a394cdd662818db04c70653a88c3fe4  expected/reference_exact_cells_stripped.sha256
412a75164d7fba40c525f61261ffbd9846a65f30f63b30d91eb38c5f600fd8ae  expected/reference_exact_totals.json
cb8e3b98a649284bbaa8ca8a0a5649d4c956fa5108429198ed62d4c044baca9b  expected/reference_hashes.json
d1d0ecdb1d6c330cb439c273bec0c87673d8ca58fdf3edd289e47c72bdaee5b2  expected/reference_qmc.json
cdde619a8f793a42ffba01bccdd5dce3ca94a49c937c56f914b19d53c01a98fc  inputs/answer_format_rules.json
2835b1783e5eaf412ed05626231fe5a57917dd7fd5a28d5e4eafbf5776700e9f  inputs/problem_statement.json
ce1a96bcef6d098327895473507756a5287df90baef433dd895bd9ab190d3bbf  proof_body.txt
db34a937d7f163217d063baf0360ac54d2902e4f7ace32b723fc1659bc946aad  reference_logs/cell_exact_fast_test.log
c6e7a639b43416e451eed49be63a63ff7c28ac2b74a78979a126b0503c736fd2  reference_logs/cells.log
0a433d80fd02ff542ca084ca2cc4470fd0bc3cba6e074670f5df952b4b102d39  reference_logs/combine_compact.log
020e59c97a27eedee61b72dca56161d90e0bf3ef9c1589918d4ba780fc4e7ea5  reference_logs/final_verify.log
11d09fcc8a6b3c13228feed7092f696f8081e384cf92fe7d8d77beca315e8f66  reference_logs/geom_check.log
9973bc825490232d97711292ec0a944bb3bb3f46b846e741a1a91eee112179b5  reference_logs/hp_quad.log
961d2b71e4b8da2cc0c93ec432c866ad2c9d0f916a9265d203ff88a0f2d11752  reference_logs/qmc_direct.log
e4d1e2523c7a67f5c2df14b317e5591c71fbffda02124073d528f815828f8460  reference_logs/qmc_direct_summary.log
5b2b0efcf2fe126e62aac370f99da6c7f4a29fbef9061baacadba39fad618030  reference_logs/run_all_exact_v2.log
ea9e91cbb3560040b244abe60968da307b4f71747aa7144b8bcdc5b16d224ba5  reference_logs/run_meta.json
86c821e21870a687939532d492f7f30ff85937e571c3837b3d5894dd09ea250c  reference_logs/verify_against_hp.log
6ab499edd69357f160fc3cbd78229336443188e73fd6d58b1db8eb8b001b63a2  reference_logs/verify_antiderivatives.log
ae45649a4dbf097071f02bf0ab4d167c1e247720d8137f4e3bedbe03d7113cd8  reference_logs/verify_cells.log
f60761400aea63fe805595e7d815084b1520df1bbe76066c787fe14944105230  reproduced_clean_run/audit_branch_thresholds_result.json
cc8127921da7bd7e4537625c9967f4165c70fbb2954dc113fee60684dfded46e  reproduced_clean_run/clean_source_manifest.json
3e7517f12df1eb5d962ea77c03b8650bd4d83f72c9d3569a267e5c80b51dea1f  reproduced_clean_run/logs/build_submission_verify.log
46a3cd7a7b940416101d63e66f9194e95574bc67fed5d053c2e7a7c2f0a2aa03  reproduced_clean_run/logs/cells.log
93564c5f5baaaa6e1d42feccc9290d809c4e6263c083642ac0475a706932d4cc  reproduced_clean_run/logs/certificate_matches_cells.log
c393372c0873b69d1c108abf95bee3b131d8fed755b71b68894b456826c2b7c3  reproduced_clean_run/logs/certify_decomposition_regen.log
74a1f5998a1796fb73855cb1f67a45c8d2a988c12d8523c418ce45c477765c39  reproduced_clean_run/logs/combine_compact.log
4acf8a10e23d85d431a56b1906e18e20e051812ae6ef3f9dd9f2a9cc57e0c9c3  reproduced_clean_run/logs/geom_check.log
28496e8bd0c77ff2820a596d2deb30774f445e10fffa15a3fb275018229f08f4  reproduced_clean_run/logs/hp_quad.log
f635a0651cb167e17ee605b8888f9f3b69f2b493ffe342714e373ca26627b94a  reproduced_clean_run/logs/qmc_direct.log
ead6023e9851201255ebfe44c8e6604aa880d5be2451c18e8f447e3790ea1198  reproduced_clean_run/logs/reproduce_all.log
f8678dff7bceb57af8e6b666ed50cf0fd9aa6a0c30d145e99b0a68feaa6c3f23  reproduced_clean_run/logs/run_all_exact_v2.log
86c821e21870a687939532d492f7f30ff85937e571c3837b3d5894dd09ea250c  reproduced_clean_run/logs/verify_against_hp.log
06cd3000a9862ea7077ca14ef5e4cf6d907b575b157302154fe846d19774b969  reproduced_clean_run/logs/verify_antiderivatives.log
f21743dca7c49e55735ea54c6cae50688007b928d86a74b0724c293abff6016a  reproduced_clean_run/logs/verify_assembly_exact.log
374dc313c4bc266c5c1e6e2fe573d290bbcf16be281c72065e2e0ab9825f5b92  reproduced_clean_run/logs/verify_cells_1_166M.log
dfb0bb2ed3d061625d7ac2f86087507e4285a33d13fd2782e8ac0e29a6bd74d4  reproduced_clean_run/logs/verify_expression_exact_leaves.log
37963fa88d66e58a1d9bf67d086061f6e69dfe94510ca902ea5e3872e341353c  reproduced_clean_run/logs/verify_expression_real_domains.log
a87767eb9d59eca92d44e8e02334ff04ca1ac37a049a522ac0a6ccbdd50e8f6e  reproduced_clean_run/logs/verify_geometry_certificate.log
4754da4e1463bf568f2673098b1e3882c938d81c3dc17d957ec4072db2a49ad7  reproduced_clean_run/logs/verify_visibility_certificate.log
01df79eae86453f4c45f0aa3d31665c5b821eb9e8257548c3c5cce75fc6ebe5c  reproduced_clean_run/out/D_compact.txt
b0ba610769423e38619b8e6e4b73ab3df43ec6bd53fa4d0406e10a1efb2c834d  reproduced_clean_run/out/N_compact.txt
6fc25cb704792f9fb6ca90cbf0281bf087e0dc31bb03cf7e53d31591adee528a  reproduced_clean_run/out/answer_compact_v1.txt
7ab82f28c3a45645e2ad29e1f06ea03bd204cf4f3bd5485a586dc9e2dc568626  reproduced_clean_run/out/assembly_exact_certificate.json
93d067a6565a656372bd75e4193a881ea1a5427e51b79a27b8fc03d23dc28159  reproduced_clean_run/out/cell_build_summary.json
bf1c4f32e86db803339cd23d02ad69be95ecc1ab1de5cc5d0370bb9beaa9868e  reproduced_clean_run/out/cells.json
455fee1185cbb556010817f3e7c98a247a9b7dc24e752be895626e77aa00b2ef  reproduced_clean_run/out/certificate_matches_cells.json
3397684c87535021982d6aec50d9d3e8112204ee7051f3f3a24290d83a7ff8dd  reproduced_clean_run/out/exact_cells_v2.json
412a75164d7fba40c525f61261ffbd9846a65f30f63b30d91eb38c5f600fd8ae  reproduced_clean_run/out/exact_totals_numeric.json
a562664777123cceef397228375e06a7d6898900315069ed8edbbae5e36df1f6  reproduced_clean_run/out/expression_domain_certificate.json
603ed26f017e07935347a83279f85d357097d128ac5a41901058915625204ff0  reproduced_clean_run/out/expression_exact_leaves_certificate.json
859f3f293d92aa7e0426815a1fda10819209844dfcaf2bd90a39bfdead820c2d  reproduced_clean_run/out/final_verify.json
f1d411e58c15492249e5d95fd96313ac44605c8aeb9c551ac16a95bdf1d92e51  reproduced_clean_run/out/geom_check.json
19b2014f333e2c52467bf4d168f10ea40d851891f686a19dfb0f160344919ffb  reproduced_clean_run/out/geometry_certificate_verification.json
d442f3d93d8d7104b829860ce00d0309256ffc10d54e7d0296fc05766c5f4ae2  reproduced_clean_run/out/hp_quad_cells.json
e9620313ddd079c2f076bbe08efa652329382fd8a043f096ae1cf72befe2a21e  reproduced_clean_run/out/hp_quad_summary.json
06a60c22978aa763dbc63a0c66c3ebc07209da4338a0af4df74a795606d3e2ea  reproduced_clean_run/out/qmc_direct.json
d2269390c189e39314abdfc4faa9c8e9e2717dda4cd4ad5de829c1025e9c3085  reproduced_clean_run/out/repro_summary.json
706455eb838b0cf66c21a2f6de88fff33a61bf5ea8eada742d02a65c3f87abf3  reproduced_clean_run/out/verify_against_hp.json
437c44d72c5dc8cbbfce421e4033306e92535d87a46270a8dc2201cf04fced50  reproduced_clean_run/out/verify_antiderivatives.json
4f40b51f2244a287b1b228ce4af69cc9da9992e49a766cde264266cf103de2cc  reproduced_clean_run/out/verify_cells_result.json
7beee4514f75e708910ca410e873c7802a41f0daaa418a189a52dab3442abd9b  reproduced_clean_run/out/visibility_certificate_regenerated.json
ea257cbf821931baa398abdef8d02c0ba34bab86f3a8c5a9d8befb921d24669d  reproduced_clean_run/out/visibility_certificate_verification.json
883dd81f1b0b8ebd0e71981a350820c25995c493cfeed78776fb428713f2781c  reproduced_clean_run/root_status_crosscheck_result.json
0a05956973ef9e08c082ced90618a33b2e9a90fb4492e6081303db391415193f  reproduced_clean_run/stdlib_only_check/environment_check.json
19b2014f333e2c52467bf4d168f10ea40d851891f686a19dfb0f160344919ffb  reproduced_clean_run/stdlib_only_check/geometry_verification.json
469f6d3705b82867e1c450d53d0321cc89b0a45ffdbd64530152c664f331754a  reproduced_clean_run/stdlib_only_check/run.log
1d7287d4a12454af68552249909fc298c5d894a713a1549b95d41a22e64382f5  reproduced_clean_run/stdlib_only_check/visibility_verification.json
563288ea299834dfd40826784e98949bcaf68abb3c7936f92266f9778ae951ae  root_status_crosscheck.py
a8bb39d371ff8024190ef6d134eeae293bbd782071af2870993780d1f7dfe2d8  scripts/build_submission.py
cc986f2246e5f0f7302922b3ebf442fe3b5b4e6a6f770c3be8973c7f67ba231a  scripts/cells.py
f0a1de715dd60a147c13d146a8db01ceb339ddb535fc4bdb7cede5bee4a073b1  scripts/certify_decomposition.py
4c8511303645c7b527bccde88d87dbe03929fc78d8272f1c38547b0ea7e99370  scripts/check_certificate_matches_cells.py
99f8fb1d663ce579142e7234de227e49146d96fae511c4a1d360d2d77ed2230d  scripts/combine_compact.py
f6106b0151b42a34068599d7c72881dc09b36f8b41af359537790383812d3f42  scripts/exactlib.py
78024e90300072e9c473c59386dbd35eb3ef550629e84691ead9ebd80c82d073  scripts/format_grade.py
ee89670f30244f8b351d3bc0572612185d40cf5e5d6e03d2d6de3f7d7d696036  scripts/geom_check.py
acefb45ccb5f0586309a79e27ba8c7a06b14576bf9e307afc1c358c96278220b  scripts/hp_quad.py
d24beabb33d288390ea84fa580f0198b16de0db4489b3a9cc88d34bfc0cd0a6b  scripts/poly_exact.py
f04a134d8397f248e646f391449fb3fc6e17f7e8bb598a652c02d01b931c9682  scripts/qmc_direct.py
0d769cbf4b2fa30df9e8ebfc0f0d3f86ddfea8a09bbb0d9772af5bd9870e5f5f  scripts/reproduce_all.py
4cdb818b27c194ea5354038f86585bc62c6233ed1be070f1539aef92b4bd5966  scripts/run_all_exact_v2.py
7af391fb05908732ad0e9e1cf4cbfe205f89e3b1de41a33d4abd462723a65a3a  scripts/verify_against_hp.py
edea8efd9363c5e53b6d92b908ee87774e78bdb0eaa132913216fec357fda4a1  scripts/verify_antiderivatives.py
d8eb3a8c4e4b8288981d304b0267bfe6fb76076b3abdee7693636fc486c2962c  scripts/verify_assembly_exact.py
999d702dbd6ab13b88e97923977689fdb0132348e5d8904fa0eea01d7a05760b  scripts/verify_cells.py
8f830d3d57f9dac32a3e41ee420f2fbed01f769932fdd2f948c90b4c2a314876  scripts/verify_expression_exact_leaves.py
d52fa78e73edb475a429dfac5755dbc9c794a0e83e7a91f26e4095f2c3a18f2c  scripts/verify_expression_real_domains.py
f6a723e8bb95b8eb49e2c4e012ffadb1452595e9f78603072ea91c75a137cd61  submission.txt
```

---

---

### 7.5 Packaging Self-Test and Supplementary Preliminary Validation Evidence (Completed Canonical Evidence)

This subsection records completed validation evidence from the canonical sibling files `selftest_and_packaging_verification.json` and `coordinator-preliminary/`. It is reported for reproduction/chain-of-custody completeness and is **not** an official benchmark grade, and this report does **not** use it to re-review or alter any mathematical proof step. All substantive contents are summarized here so reading them does not require accessing another directory.

#### 7.5.1 Byte-exact packaging self-test (`selftest_and_packaging_verification.json`)

Verbatim file (461 bytes, SHA-256 `dddee3ae1a4d0bd250c5e1dd49699616a58d631a17b7152741b7da2ac1ae8f0e`):

```json
{
  "status": "PASS",
  "extractor_ran_with": "python3 -I (isolated stdlib-only system Python, SymPy absent)",
  "report_bytes": 1750543,
  "files_expected_and_extracted": 99,
  "all_extracted_files_byte_identical_to_bundle_zip_entries": true,
  "set_of_extracted_files_equals_all_bundle_files_except_report": true,
  "sha256sum_c_exit_code": 0,
  "sha256sum_ok_file_count": 98,
  "zip_testzip_passed_and_all_entries_verified": true,
  "zip_entry_count": 100
}
```

Meaning of each recorded field:
- The Section 1.2 extractor of `MB14-OWN-P050-self-contained-report.md` was executed with `python3 -I` (isolated system Python without SymPy on its import path), and restored **99** non-report files totaling the exact bundle payload, all **byte-identical** to the corresponding entries of `MB14-OWN-P050-self-contained-bundle.zip`.
- The set of extracted files equals the set of all bundle files except `MB14-OWN-P050-self-contained-report.md`.
- Inside the extracted tree, `sha256sum -c SHA256SUMS.txt` exited with code `0` and verified all **98** listed files `OK`.
- On `MB14-OWN-P050-self-contained-bundle.zip`, Python `zipfile.testzip()` returned `None` (no bad entries) and all **100** zip entries were verified byte-identical to the report's embedded copies.

#### 7.5.2 Supplementary clean-extraction reproduction and independent checks (`coordinator-preliminary/`)

The directory `coordinator-preliminary/` contains supplementary verification evidence run against the 20:05 final canonical package (SHA-256 values identical to `DELIVERY_SHA256.txt`). Summary of what is recorded there:

1. **Chain of custody and packaging:** external `DELIVERY_SHA256.txt` check PASS; zip integrity PASS (100 regular files, no unsafe paths); internal 98-file `SHA256SUMS.txt` PASS; report self-extractor under isolated `python3 -I` restored 99/99 non-report files byte-identically and the extracted tree equals the zip's non-report tree; original problem statement matches the benchmark item exactly; leak scan found 0 hits for internal paths, URLs, chat/session IDs, private IPs, or key-like strings.
2. **Pure-standard-library certificates under `python3 -I`:** both `verify_geometry_certificate.py` and `verify_visibility_certificate.py` PASS (`389` visible regions, `803` labeled regions total, `0` failed assertions).
3. **Independent SymPy `evalf(80)` evaluation of the full 43,029-character expression:** parsed the complete final expression with SymPy (`free_symbols` set empty) and evaluated with SymPy `evalf` at 80 digits (`coordinator-preliminary/independent-sympy-eval.log`, 150 bytes, SHA-256 `15edb79a1ff607fb166b51545bbe04fc7ab395af38f54df78368bcbc5ec278b3`), reproducing **all 80 reported significant digits** (approximate numerical evaluation):
   `1.1727200059728422297096947353038953435583782719644231190224522885129911119852097`
   (The log's parse and evaluation wall-time numbers are machine-dependent timings only.) This is an independent numerical evaluator check (SymPy `evalf`, distinct from `exactlib.mp_eval` used in `build_submission.py`), not part of the exact proof.
4. **Root-classifier software cross-check and branch-threshold audit:**
   - `coordinator-preliminary/root-status-independent.json` (SHA-256 `883dd81f1b0b8ebd0e71981a350820c25995c493cfeed78776fb428713f2781c`) is identical to the clean-run cross-check: 20,000 seeded cases vs SymPy `real_roots`, `0` mismatches, 3,610 endpoint-aligned cases, `status: PASS`.
   - `coordinator-preliminary/audit-branch-thresholds-independent.json` (SHA-256 `f60761400aea63fe805595e7d815084b1520df1bbe76066c787fe14944105230`) is byte-identical to `reproduced_clean_run/audit_branch_thresholds_result.json` (note its SHA-256 `f6076140...` matches the bundle manifest entry), `status: PASS`.
5. **Full clean-extraction `scripts/reproduce_all.py` run on a second machine environment:**
   `coordinator-preliminary/repro_summary.json` (22,672 bytes, SHA-256 `328ee096ba22d5aa454386d1f724f2db50b0109afc90cd0f51ef87f8ecd09cf5`) records:
   - `"clean_run_all_passed": true`, `"total_wall_seconds": 591.356`, all **17 steps exit code 0**, all **14 boolean checks `true`** (the 14 checks are identical to the packaged clean-run `checks` dictionary in Section 7.3(C)).
   - Runtime versions identical to Section 7.2: Python `3.11.2`, SymPy `1.14.0`, mpmath `1.3.0`, NumPy `2.4.6`, SciPy `1.17.1` on Linux x86_64.

   Per-step results from `coordinator-preliminary/repro_summary.json`:

| Step (`step` key) | Log file (`log_file`) | Exit code | Elapsed (s) |
|---|---|---|---|
| `verify_geometry_certificate` | `logs/verify_geometry_certificate.log` | 0 | 0.069 |
| `geom_check` | `logs/geom_check.log` | 0 | 0.076 |
| `certify_decomposition_regen` | `logs/certify_decomposition_regen.log` | 0 | 0.367 |
| `verify_visibility_certificate` | `logs/verify_visibility_certificate.log` | 0 | 2.093 |
| `cells` | `logs/cells.log` | 0 | 0.625 |
| `certificate_matches_cells` | `logs/certificate_matches_cells.log` | 0 | 0.102 |
| `verify_cells_1_166M` | `logs/verify_cells_1_166M.log` | 0 | 587.708 |
| `run_all_exact_v2` | `logs/run_all_exact_v2.log` | 0 | 65.355 |
| `combine_compact` | `logs/combine_compact.log` | 0 | 53.978 |
| `build_submission_verify` | `logs/build_submission_verify.log` | 0 | 36.941 |
| `verify_antiderivatives` | `logs/verify_antiderivatives.log` | 0 | 90.6 |
| `verify_expression_real_domains` | `logs/verify_expression_real_domains.log` | 0 | 11.627 |
| `verify_expression_exact_leaves` | `logs/verify_expression_exact_leaves.log` | 0 | 12.025 |
| `verify_assembly_exact` | `logs/verify_assembly_exact.log` | 0 | 63.42 |
| `hp_quad` | `logs/hp_quad.log` | 0 | 484.148 |
| `qmc_direct` | `logs/qmc_direct.log` | 0 | 22.066 |
| `verify_against_hp` | `logs/verify_against_hp.log` | 0 | 0.132 |

   Timing-free reference file comparisons in that run (all byte-identical to `expected/reference_hashes.json`):

| Relative path (under bundle root, freshly generated by clean run) | Bytes | Reproduced SHA-256 (= reference SHA-256) | Byte-identical match |
|---|---|---|---|
| `out/cells.json` | 61417 | `bf1c4f32e86db803339cd23d02ad69be95ecc1ab1de5cc5d0370bb9beaa9868e` | `True` |
| `out/exact_totals_numeric.json` | 295 | `412a75164d7fba40c525f61261ffbd9846a65f30f63b30d91eb38c5f600fd8ae` | `True` |
| `out/D_compact.txt` | 2500 | `01df79eae86453f4c45f0aa3d31665c5b821eb9e8257548c3c5cce75fc6ebe5c` | `True` |
| `out/N_compact.txt` | 40524 | `b0ba610769423e38619b8e6e4b73ab3df43ec6bd53fa4d0406e10a1efb2c834d` | `True` |
| `out/answer_compact_v1.txt` | 43029 | `6fc25cb704792f9fb6ca90cbf0281bf087e0dc31bb03cf7e53d31591adee528a` | `True` |
| `submission.txt` | 75943 | `f6a723e8bb95b8eb49e2c4e012ffadb1452595e9f78603072ea91c75a137cd61` | `True` |
| `out/hp_quad_cells.json` | 47582 | `d442f3d93d8d7104b829860ce00d0309256ffc10d54e7d0296fc05766c5f4ae2` | `True` |

   - `out/exact_cells_v2.json` after removing only per-cell timing key `"sec"` has canonical JSON SHA-256 `621940385485936368fe7b0908606b3de41985a126eb239bb5ebbd110bcacd81` for both reproduced and reference (`match: true`).
   - Grid check: `exact_point_checks: 1166400`, `mismatches: 0`. Antiderivative checks: `cells_checked: 380`, `total_test_points: 1900`, `inner_primitive_symbolic_derivative_residual: "0"`, `max_residual: "4.0026102e-69"`, `num_failures: 0`. Quadrature comparison (`verify_against_hp`): max `|I0|` diff `5.7143e-51`, max `|I1|` diff `4.6163e-50`, `|E - E_hp|` `1.0302624e-51`. QMC means and SEs match reference to `< 1e-12`.
   - `coordinator-preliminary/final_verify.json` (1,592 bytes, SHA-256 `859f3f293d92aa7e0426815a1fda10819209844dfcaf2bd90a39bfdead820c2d`) is **byte-identical** to clean-run `reproduced_clean_run/out/final_verify.json` quoted in Section 6.1 (`ALL_VERIFIED: true`).

**Scope reminder (explicitly recorded in `coordinator-preliminary/README.md`):** the antiderivative differentiation check is numerical sampling at 1,900 points; exactness rests on the analytic antiderivative lemmas (L11–L15) plus exact finite algebra/certificates (Category 2), and numerical sampling was not upgraded into a proof. Likewise, `coordinator-preliminary/` is supplementary verification evidence, not the official secret-key grader verdict.

### 7.6 Complete Artifact Index (Relative Names, Byte Sizes, SHA-256 Hashes)

All paths below are **relative** names. Hashes were computed directly from the files in `MB14-OWN-P050/` and from the canonical bundle's `SHA256SUMS.txt`.

#### 7.6.1 Item-level deliverables and canonical support files (directory `MB14-OWN-P050/`)

| Relative file name | Bytes | SHA-256 | Role |
|---|---|---|---|
| `MB14-OWN-P050-final-report.md` | *(see delivery note)* | *(computed after writing and posted in task thread — non-circular self-hash)* | **This report** — polished, self-contained final report with complete proof process and full verbatim exact answer. |
| `MB14-OWN-P050-self-contained-report.md` | 1,750,543 | `e013270359d38abc056d2315dc74d2a386c8a04360aa2206c99be4550c2ba37c` | Canonical self-contained review report embedding all 99 non-report bundle files (`file=` fences). |
| `MB14-OWN-P050-self-contained-bundle.zip` | 702,048 | `247635c4dd0daf8ab44a044329260c582aacdb77905a10b33adf4a6df07ebb58` | Canonical 100-entry bundle zip (`MB14-OWN-P050-bundle/...`). |
| `MB14-OWN-P050-self-contained-bundle.zip.sha256` | 106 | `65170fb90e770d7f923cce68b0de7d15f18cccab977d787a2a458ba5d45f14a2` | External SHA-256 line for the zip. |
| `submission.txt` | 75,943 | `f6a723e8bb95b8eb49e2c4e012ffadb1452595e9f78603072ea91c75a137cd61` | Canonical benchmark submission (`PROOF:` + 43,029-char `FINAL ANSWER:` line). |
| `DELIVERY_SHA256.txt` | 1,338 | `9c36d1f2678674375933f9ddbff46c4db3454cb5e13074b5eda345a530bb662c` | External non-circular SHA-256 manifest for report/zip/submission + notes. |
| `README.md` | 6,588 | `f9cf2d2815d72ea859ff69c3aa8584a2b84b201ae012809b03f71a8f7c703d0b` | Item-level direct-worker run README (pipeline overview; distinct from bundle-internal `README.md` below). |
| `selftest_and_packaging_verification.json` | 461 | `dddee3ae1a4d0bd250c5e1dd49699616a58d631a17b7152741b7da2ac1ae8f0e` | Recorded byte-exact extractor and zip self-test results (`PASS`). |
| `coordinator-preliminary/README.md` | 2,292 | `a4163960631ff3f27aa9f33ca419100b46cb463aeb1d0dcad0522f9075952c4a` | Summary of supplementary preliminary validation (quoted in Section 7.5.2). |
| `coordinator-preliminary/repro_summary.json` | 22,672 | `328ee096ba22d5aa454386d1f724f2db50b0109afc90cd0f51ef87f8ecd09cf5` | Full `repro_summary.json` of supplementary clean run (`clean_run_all_passed: true`, 591.356 s). |
| `coordinator-preliminary/final_verify.json` | 1,592 | `859f3f293d92aa7e0426815a1fda10819209844dfcaf2bd90a39bfdead820c2d` | Format & 130-dps round-trip verification JSON (byte-identical to clean-run copy). |
| `coordinator-preliminary/audit-branch-thresholds-independent.json` | 603 | `f60761400aea63fe805595e7d815084b1520df1bbe76066c787fe14944105230` | Independent branch-threshold audit JSON (`PASS`, byte-identical to clean-run copy). |
| `coordinator-preliminary/root-status-independent.json` | 275 | `883dd81f1b0b8ebd0e71981a350820c25995c493cfeed78776fb428713f2781c` | Independent 20,000-case `root_status` cross-check JSON (`PASS`, byte-identical to clean-run copy). |
| `coordinator-preliminary/independent-sympy-eval.log` | 150 | `15edb79a1ff607fb166b51545bbe04fc7ab395af38f54df78368bcbc5ec278b3` | Independent SymPy `parse_expr` + `evalf(80)` log reproducing all 80 digits. |
| `coordinator-preliminary/bundle-audit.json` | 506 | `0b37e89a78fd408ae17fbeaa6b7290e40edf81a77cb9c099bbb23270e984c7cb` | Zip audit record (`zip_sha256: 247635c4...`, `zip_bytes: 702048`, `issues: []`, 100 extracted files, `submission_bytes: 75943`, `final_answer_chars: 43029`). Its contents are summarized here; we do not reprint its local machine path string. |

*Earlier direct-worker run summaries also present in `MB14-OWN-P050/` (non-canonical for this report; superseded by the canonical self-contained report/bundle above):* `report.md` (5,184 bytes, SHA-256 `cde09fcc5fcbf40b1f3a9b68c6f9da7c2c161d97fa336de4f9625753ae624acd` — early run summary written before final packaging; its prose byte count `75,864` for `submission.txt` is an early draft figure superseded by the verified canonical `75,943` bytes), `detailed-report-20261222.md` (5,905 bytes, SHA-256 `dccdf8ecdf16457b3b289e7fbce6e6b4e61b870cf93558b6358460babbca4b6b`), and `direct-MB14-OWN-P050-artifacts.zip` (668,643 bytes, SHA-256 `bf6d044991ccd853563e22c12da9e18e90c546b98ff6695b9f55288b49663066` — earlier raw direct-worker archive). None of these three earlier records is needed for this report or for canonical reproduction; `MB14-OWN-P050-self-contained-bundle.zip` is the canonical complete bundle.

#### 7.6.2 Bundle-internal layout index (paths relative to `MB14-OWN-P050-bundle/` inside `MB14-OWN-P050-self-contained-bundle.zip`)

The zip contains **100 files** in total (all under top-level folder `MB14-OWN-P050-bundle/`): the **98** files listed in `SHA256SUMS.txt` plus `SHA256SUMS.txt` itself (hash `b348ce6985663683891530ccd482a37c74ae261d5e7952a262119b71d0d0c906`) and `MB14-OWN-P050-self-contained-report.md` (hash `e013270359d38abc056d2315dc74d2a386c8a04360aa2206c99be4550c2ba37c`). Every one of the 98 manifest-tracked files has its exact SHA-256 in **Section 7.4 (`SHA256SUMS.txt`)**. Below is the complete structural index by group, with exact counts summing to `98 + 2 = 100`:

| Bundle-relative path or group | Exact file count | Role and contents |
|---|---|---|
| Root documentation and manifest files (`README.md`, `BUNDLE_CONTENTS_AND_PROVENANCE.md`, `DEPENDENCIES.json`) | 3 | Bundle reproduction README, provenance and non-circular hash rules, pinned dependency versions (hashed in `SHA256SUMS.txt`). |
| `SHA256SUMS.txt` (bundle root) | 1 | 98-entry SHA-256 manifest; not self-listed (hash in Section 7.4). |
| `MB14-OWN-P050-self-contained-report.md` (at bundle root) | 1 | 100th zip entry — byte-identical copy of canonical self-contained report (hash in Section 7.6.1). |
| `submission.txt`, `proof_body.txt` | 2 | Exact canonical submission and exact proof body — byte-reconstructible from this report alone (Appendix B). |
| `inputs/` | 2 | `problem_statement.json`, `answer_format_rules.json` — verbatim public problem statement and format rule parameters. |
| `certificates/` | 5 | `geometry_certificate.json`, `visibility_certificate.json`, `visibility_certificate_verification.json`, and pure-stdlib verifiers `verify_geometry_certificate.py`, `verify_visibility_certificate.py`. |
| `expected/` | 4 | Reference comparison targets: `reference_exact_cells_stripped.sha256`, `reference_exact_totals.json`, `reference_hashes.json`, `reference_qmc.json`. |
| `scripts/` | 19 | All 19 Python pipeline/verification scripts: (a) format validator `format_grade.py` (SymPy); (b) pure-stdlib geometry/cell scripts `poly_exact.py`, `cells.py`, `verify_cells.py`, `certify_decomposition.py`, `geom_check.py`, `check_certificate_matches_cells.py` (6 files); (c) exact integration/assembly/submission `exactlib.py`, `run_all_exact_v2.py`, `combine_compact.py`, `build_submission.py` (4 files); (d) antiderivative and exact ring/domain verifiers `verify_antiderivatives.py`, `verify_expression_real_domains.py`, `verify_expression_exact_leaves.py`, `verify_assembly_exact.py` (4 files); (e) numerical evidence `hp_quad.py`, `verify_against_hp.py`, `qmc_direct.py` (3 files); (f) orchestrator `reproduce_all.py` (1 file). Count: `1 + 6 + 4 + 4 + 3 + 1 = 19`. |
| `reference_logs/` | 13 | Original derivation run logs/metadata: `cells.log`, `combine_compact.log`, `final_verify.log`, `geom_check.log`, `hp_quad.log`, `qmc_direct.log`, `qmc_direct_summary.log`, `run_all_exact_v2.log`, `run_meta.json`, `verify_against_hp.log`, `verify_antiderivatives.log`, `verify_cells.log` (12 canonical pipeline logs/meta), plus `cell_exact_fast_test.log` (1 exploratory prototype log retained as provenance only). |
| `reproduced_clean_run/` (total) | 48 | Unedited clean-extraction run archive: `out/` (23 files), `logs/` (18 files), `stdlib_only_check/` (4 files), plus 3 root files (`audit_branch_thresholds_result.json`, `root_status_crosscheck_result.json`, `clean_source_manifest.json`). `23 + 18 + 4 + 3 = 48`. |
| `audit_branch_thresholds.py`, `root_status_crosscheck.py` (bundle root) | 2 | Standalone branch-margin audit and seeded root-classifier cross-check scripts. |
| **Total** | **100** | `3 + 1 + 1 + 2 + 2 + 5 + 4 + 19 + 13 + 48 + 2 = 100` files (of which 98 are in `SHA256SUMS.txt`). |

In `reproduced_clean_run/out/` the 23 files are: `D_compact.txt`, `N_compact.txt`, `answer_compact_v1.txt`, `assembly_exact_certificate.json`, `cell_build_summary.json`, `cells.json`, `certificate_matches_cells.json`, `exact_cells_v2.json`, `exact_totals_numeric.json`, `expression_domain_certificate.json`, `expression_exact_leaves_certificate.json`, `final_verify.json`, `geom_check.json`, `geometry_certificate_verification.json`, `hp_quad_cells.json`, `hp_quad_summary.json`, `qmc_direct.json`, `repro_summary.json`, `verify_against_hp.json`, `verify_antiderivatives.json`, `verify_cells_result.json`, `visibility_certificate_regenerated.json`, `visibility_certificate_verification.json` — all hashed in Section 7.4. The clean 47-source-file archive manifest is `reproduced_clean_run/clean_source_manifest.json` (clean source archive SHA-256 `60fdef83b88a93e6d5d8c6072f718c456db451a8000a1790865c06cad55cdcf7`).

---

## 8. Caveats, Limitations, and Scope Notes

1. **Official secret answer key was not accessed; `grade_short` checks format only.**
   Official MathBench short-answer scoring compares a submitted expression against a secret official answer key that is not published in the offline materials. Per task rules, no reference solution, answer-key file, or commitment content was accessed or looked up (no network lookups for the problem or answer were performed). The recorded `mathbench` / `format_grade.py` function `grade_short` enforces **submission format rules only** — it returns `verdict="format-ok"` (`format_valid=True`, all 7 checks `True`, `notes=[]`) without comparing against the secret key. Hence equivalence of `N/D` to the official key is supported by the exact mathematical derivation (L1–L16, D4) and the exact certificates plus multi-layer independent cross-checks, **not** by an official answer-key comparison or official leaderboard score.

2. **Unresolved mathematical gaps: none known in the exact proof; proof vs evidence boundary is strict.**
   Within the exact mathematical argument, there is **no unresolved gap**: Lemmas L1–L16, Corollary L10.1, and Theorem D4 prove `E_expr = N/D = E[ln|PQ| | A]` for a single well-defined finite real number, with every computational hypothesis discharged by exact rational/integer certificates (zero floats in PASS/FAIL) or exact symbolic polynomial/ring identities over `Q`. The items that are *not* proofs — the 1,900-point antiderivative derivative residual check, 50-digit tanh-sinh quadrature, 130-dps round-trip numerical evaluation, 20,000-case `root_status` comparison against SymPy `real_roots`, 1,166,400-point finite grid comparison, and 8×`2^20` Sobol QMC — are explicitly segregated in Sections 3.3, 4.6, and 6 and are never used to establish exact equality. Boundary-curve labels and shared-vertex labels on measure-zero sets do not affect `I0` or `I1` (L4, L10); touching-boundary convention in the problem statement (`[P,Q] subseteq mathcal P` for closed segment and closed polygon) is respected everywhere.

3. **Expression size and earlier rejected normalization variant.**
   The exact answer is intentionally submitted as the verified 43,029-character string `(<N_compact>)/(<D_compact>)` (`N_compact` 40,524 chars, `D_compact` 2,500 chars) rather than a shorter heuristic rewrite. `grade_short` imposes no character-length or byte-size limit — only single-expression structure on one `FINAL ANSWER:` line with nothing trailing. During original exploration, an aggressive log/polylog canonicalization (`answer_canon.txt` produced by `normalize_compact.py`) passed format checks but evaluated to the wrong number `1.430675...`; it **failed** numerical round-trip verification and was **rejected and discarded** (kept only in the solver's superseded exploration notes, not in `submission.txt` or `D_compact`/`N_compact`). Our exact answer is exclusively `N_compact/D_compact` as given in Section 2.2, which passes both exact ring assembly (`Integer(0)` differences) and high-precision round-trip checks.

4. **Provenance, channel, and run metrics.**
   The canonical exact solve was produced in a direct Worker session (`channel=direct model-capability test` / recorded at run time as `channel=agent-direct fallback`; **not** the proof harness). The model was recorded as `Kimi 3.2 high (Worker session; exact API ID unavailable)` — the exact API model identifier is unavailable and was not fabricated. Start time `2026-12-22T09:26:57.410914+00:00`; exact closed form first obtained `2026-12-22T09:53:30.132282+00:00`; submission verified `2026-12-22T10:03:02.051178+00:00`; end/packaging time `2026-12-22T10:03:45.090428+00:00` (all UTC); wall time `2207.68 s` = 36 min 47.68 s against a 10,800 s budget. `turns` and `tokens` metrics are not applicable / unavailable in this direct session (no harness turn counter or token meter existed) and are not fabricated. The proof and certificates themselves stand independently of which model or session produced them.

5. **Reproducibility sensitivity to SymPy version and runtime timings.**
   Byte-identical regeneration of symbolic expression strings (`sI0`, `sI1` in `exact_cells_v2.json`) and `D_compact`/`N_compact`/`answer_compact_v1` is guaranteed under **SymPy 1.14.0** (the pinned clean-run version), because SymPy's deterministic factor ordering and pretty-printing are version-dependent. Under other SymPy versions, mathematically equal expressions may print or factor in a different order, producing different string hashes while still representing the same real number (and exact ring/domain checks remain mathematical tests of the parsed expressions). Runtime timing fields (`sec` per cell in `exact_cells_v2.json`, `elapsed_seconds` or `elapsed_sec` in several summary JSONs and logs) naturally differ from run to run and from machine to machine (packaged clean run 374.778 s total vs supplementary clean run 591.356 s total on a slower machine; both 17/17 exit 0 and 14/14 checks `true`). `reproduce_all.py` explicitly strips only `sec` when comparing `exact_cells_v2.json` and uses mathematical fields (`mismatches == 0`, `num_failures == 0`, counts, `ALL_VERIFIED`) rather than timings elsewhere.

6. **Numerical and statistical approximations in tables and logs.**
   All decimal numbers with ellipses (`...`) or finite digit counts — including `E ≈ 1.172720005972842229709694735303895343558378271964423119...`, the 80-digit `E` string, 60-digit `D`, `N`, `P(A)`, the `D_ij`/`N_ij` matrices, quadrature totals `D_hp_full`/`N_hp_full`/`E_hp_full`, and QMC means — are **approximate numerical values**, never exact closed forms. `exact_totals_numeric.json` stores 55-digit decimal strings of `I0`/`I1` cell evaluations (`nI0`, `nI1`) summed at 55 digits; the exact mathematical values of cell integrals are the symbolic strings `sI0`/`sI1` and the closed forms in Section 2. The 55-digit approximate scalar value stored in `exact_totals_numeric.json` and the 80-digit approximate string both agree with 50-digit per-cell quadrature and with independent SymPy `evalf(80)` evaluation. QMC uses float64 edge mapping and heuristic visibility tolerances (`1e-18`, `1e-8`, `1e-12`) appropriate only for statistical cross-checks.

7. **Self-hash and hash non-circularity conventions.**
   No file can contain its own SHA-256 without changing it. Accordingly: `SHA256SUMS.txt` hashes the 98 bundle files other than itself and `MB14-OWN-P050-self-contained-report.md`; external `DELIVERY_SHA256.txt` and `.zip.sha256` hash the report, zip, and submission; and **this final report's own SHA-256 is not written inside itself** — it is computed from the final written bytes of `MB14-OWN-P050-final-report.md` and posted in the task delivery message (along with the report path and scalar result). Byte sizes of `MB14-OWN-P050-final-report.md` likewise belong to that external delivery note (Section 7.6.1 marks them accordingly).

9. **Editorial consistency notes relative to canonical `MB14-OWN-P050-self-contained-report.md` (writing-only normalizations, no change to results).**
   This report presents the exact mathematics of the canonical artifacts with four small presentational clarifications for internal consistency and precision; none changes any exact formula, exact expression, certificate, verifier check, or `submission.txt`:
   - **(a) Explicit Lemma L15 label:** canonical cross-references mention "Lemma L15" (branch-cut safety and endpoint continuity of `polylog` terms) while placing the proof in Section 4.4.4 without a numbered lemma header. Here Section 4.4.4 states that content explicitly as **Lemma L15** so `L1`–`L16` form a complete, gap-free numbered sequence.
   - **(b) Exact interval endpoints in Theorem D4:** item 3 of Theorem D4 quotes `lo` and `hi` directly as the exact fractions recorded in `expression_exact_leaves_certificate.json` (equivalently their exact 60-decimal-place expansions ending in `...715044751569042` for `lo` and `...723939715890481` for `hi`, width `8.894964321439e-48`). This matches the machine certificate JSON verbatim in Section 5.4 (and contains `D`, consistent with the quadrature value `854.032953102220647707924698501386610720977410755721339`, whereas the canonical report's prose bracket had printed the rounded decimal prefix `...755721` in place of the exact fraction `lo`).
   - **(c) Minor inequality and endpoint-limit wording:** in L4 the integral bound is written `2∫₀^M |ln t| dt ≤ 2(M|ln M| + M)` for `M ≥ 1` (equality at `M = 1`, valid for all `M ≥ 1` here since `M = 1 + M_m ≥ 1`); in L14's `S(u*) = 0` endpoint-limit case the vanishing order is written as a general integer `k ≥ 1` on the one-sided interval (using `k/2 ≥ 1/2`); and the verifier counter names `H1`/`H3a` are explicitly mapped to L8's hypotheses (H0, H2, H3) (with H1 implied by H3 at `m = j`). All proofs and conclusions are unchanged.
   - **(d) Formatting and cross-reference hygiene:** all internal cross-references point to sections of this report or to relative bundle paths listed with SHA-256 hashes; stray text in canonical Section 7.3(C) prose is corrected so all 14 boolean entries in `repro_summary.json` `"checks"` are stated to be `true` (matching the JSON and both clean runs); and per-pair `D_ij`/`N_ij` tables are labeled as 15-significant-digit approximate displays of exact sums.

8. **Self-containment boundary of this report.**
   Reading and checking the mathematics of this report — the problem statement, conventions, complete lemma-by-lemma proof, exact finite-certificate logic, principal certificate tables and counters, approximate values, reproduction commands and expected outputs, and full exact answer — requires **no other file, link, or directory**. In addition, Appendices A and B embed `D_compact.txt`, `N_compact.txt`, and `proof_body.txt` byte-exactly, so `submission.txt` can be rebuilt from this single Markdown file and verified by SHA-256 without extracting anything. Only *running* the software verifiers and regenerating large intermediate JSON files (`cells.json`, `exact_cells_v2.json`, `visibility_certificate.json`, etc.) requires the companion bundle (or equivalently the canonical self-contained report), referenced here strictly by relative filename, relative bundle paths, and SHA-256 hashes.

---


## Appendix A. Complete Standalone `D_compact` and `N_compact` Strings (Verbatim)

For convenience and complete self-containment, this appendix reproduces the two exact standalone components whose quotient appears in Section 2.2. Both are byte-exact single-line ASCII strings with **no trailing newline** in the original files (`D_compact.txt` 2,500 bytes, `N_compact.txt` 40,524 bytes). In each block below, the payload is exactly the `bytes=` count immediately after the newline ending the opening `file=` fence; one separator newline follows the payload before the closing fence.

### A.1 Complete Denominator String `D_compact` (2,500 Bytes)

Exact SHA-256: `01df79eae86453f4c45f0aa3d31665c5b821eb9e8257548c3c5cce75fc6ebe5c`. Mathematically `D` equals the value of this expression (proved in Lemma L16, and `D` is the sum of the 389 weighted exact `I0` cell integrals). Its first additive term is the exact diagonal integer `202`; the remaining 83 nonzero basis monomials are exact rational multiples of positive-real square roots and natural logarithms of positive rationals (`84` nonzero monomials total).

````file=D_compact.txt sha256=01df79eae86453f4c45f0aa3d31665c5b821eb9e8257548c3c5cce75fc6ebe5c bytes=2500
(202+(8)*((sqrt(5)))+(26/7)*((sqrt(58)))+(-114/49)*((log(7))*(sqrt(58)))+(285/49)*((log(2))*(sqrt(58)))+(-114/49)*((log(57))*(sqrt(58)))+(57/49)*((log(112))*(sqrt(58)))+(12/5)*((sqrt(26)))+(-27/25)*((log(80))*(sqrt(26)))+(27/25)*((log(130))*(sqrt(26)))+(10/3)*((sqrt(82)))+(-2/27)*((log(39))*(sqrt(82)))+(2/27)*((log(12))*(sqrt(82)))+(6/5)*((sqrt(34)))+(-18/25)*((log(20))*(sqrt(34)))+(18/25)*((log(5))*(sqrt(34)))+(72/25)*((log(3))*(sqrt(34)))+(9)*((sqrt(13)))+(-99/8)*((log(15))*(sqrt(13)))+(99/8)*((log(11))*(sqrt(13)))+(4)*((sqrt(10)))+(2)*((sqrt(290)))+(6/7)*((sqrt(130)))+(6/7)*((sqrt(410)))+(-26/7)*((log(13))*(sqrt(410)))+(26/7)*((log(17))*(sqrt(410)))+(6/11)*((sqrt(170)))+(5)*((sqrt(65)))+(-2)*((log(770301940419))*(sqrt(65)))+(-855/8)*((log(2))*(sqrt(65)))+(1/32)*((log(8496675908534638874036794517357174492352922843598079779607508638111389714087524275517125836975112192))*(sqrt(65)))+(297/32)*((log(15))*(sqrt(65)))+(2)*((log(2292457472))*(sqrt(65)))+(-273/16)*((log(273))*(sqrt(65)))+(273/32)*((log(88))*(sqrt(65)))+(273/32)*((log(19))*(sqrt(65)))+(34/23)*((sqrt(530)))+(10)*((sqrt(2)))+(57/49)*((log(56))*(sqrt(58)))+(26/17)*((sqrt(1189)))+(22/27)*((sqrt(754)))+(-91/243)*((log(19))*(sqrt(754)))+(455/243)*((log(3))*(sqrt(754)))+(-91/243)*((log(270))*(sqrt(754)))+(182/243)*((log(91))*(sqrt(754)))+(5/12)*((sqrt(1537)))+(-13/16)*((log(2))*(sqrt(1537)))+(-13/32)*((log(13))*(sqrt(1537)))+(13/32)*((log(5))*(sqrt(1537)))+(13/32)*((log(40))*(sqrt(1537)))+(-13/32)*((log(24))*(sqrt(1537)))+(13/32)*((log(23))*(sqrt(1537)))+(7/4)*((sqrt(145)))+(-81/25)*((log(2))*(sqrt(26)))+(27/25)*((log(13))*(sqrt(26)))+(2)*((sqrt(533)))+(-1/5)*((sqrt(689)))+(-63/200)*((log(23))*(sqrt(689)))+(63/200)*((log(43))*(sqrt(689)))+(-2/27)*((log(13))*(sqrt(82)))+(4/27)*((log(2))*(sqrt(82)))+(4/43)*((sqrt(2173)))+(-36/25)*((log(2))*(sqrt(34)))+(2)*((sqrt(442)))+(2)*((sqrt(901)))+(-99/4)*((log(3))*(sqrt(13)))+(24)*((log(2))*(sqrt(13)))+(-12)*((log(20))*(sqrt(13)))+(-3/8)*((log(5))*(sqrt(13)))+(99/8)*((log(33))*(sqrt(13)))+(37/4)*((log(11))*(sqrt(65)))+(273/32)*((log(152))*(sqrt(65)))+(-10)*((log(99))*(sqrt(65)))+(1/32)*((log(26214400000000000000000000000000000000000000000))*(sqrt(65)))+(23/16)*((log(3))*(sqrt(65)))+(297/32)*((log(23))*(sqrt(65)))+(2)*((log(5120000))*(sqrt(65)))+(-91/243)*((log(171))*(sqrt(754)))+(-91/243)*((log(10))*(sqrt(754)))+(2)*((sqrt(1378)))+(-13/32)*((log(39))*(sqrt(1537)))+(13/32)*((log(92))*(sqrt(1537)))+(-63/200)*((log(230))*(sqrt(689)))+(63/200)*((log(430))*(sqrt(689))))
````

### A.2 Complete Numerator String `N_compact` (40,524 Bytes)

Exact SHA-256: `b0ba610769423e38619b8e6e4b73ab3df43ec6bd53fa4d0406e10a1efb2c834d`. Mathematically `N` equals the value of this expression (Lemma L16). Its first additive term is `-303` (the rational part of `N_diag`), and it has `1,028` nonzero basis monomials in total, built from exact rational coefficients and non-rational factors among `sqrt(...)`, `log(...)`, `atan(...)`, `(pi)`, and `re(polylog(2, ...))` / `polylog(2, ...)` terms.

````file=N_compact.txt sha256=b0ba610769423e38619b8e6e4b73ab3df43ec6bd53fa4d0406e10a1efb2c834d bytes=40524
(-303+(4)*((log(8)))+(-12)*((sqrt(5)))+(2/5)*((log(2))*(sqrt(5)))+(-28/5)*((atan(1/2))*(sqrt(5)))+(-3)*((log(5))*(sqrt(5)))+(12/5)*((atan(3/2))*(sqrt(5)))+(2)*((log(10))*(sqrt(5)))+(29/5)*((log(13))*(sqrt(5)))+(4/5)*((pi)*(sqrt(5)))+(-39/7)*((sqrt(58)))+(-282955/14848)*((log(2))*(sqrt(58)))+(-2511/2842)*((log(14))*(sqrt(58)))+(-475/812)*((atan(1/3))*(sqrt(58)))+(-69/116)*((log(13))*(sqrt(58)))+(-57/49)*((polylog(2, -8/19))*(sqrt(58)))+(-57/49)*((re(polylog(2, 8/29 + 56*I/87)))*(sqrt(58)))+(-57/98)*((log(232)**2)*(sqrt(58)))+(55865/103936)*((log(29))*(sqrt(58)))+(117/51968)*((log(45472))*(sqrt(58)))+(71/58)*((atan(3/2))*(sqrt(58)))+(1433/1624)*((log(5))*(sqrt(58)))+(839/2842)*((log(7))*(sqrt(58)))+(-88047/12992)*((log(3))*(sqrt(58)))+(-114/49)*((log(14))*(log(2))*(sqrt(58)))+(-57/49)*((log(2))*(log(392))*(sqrt(58)))+(-57/49)*((log(19))*(log(7))*(sqrt(58)))+(-57/98)*((log(29))*(log(7))*(sqrt(58)))+(-57/98)*((log(261))*(log(7))*(sqrt(58)))+(-57/98)*((log(45472))*(log(7))*(sqrt(58)))+(114/49)*((log(19))*(log(2))*(sqrt(58)))+(57/49)*((log(2))*(log(29))*(sqrt(58)))+(57/49)*((log(2))*(log(261))*(sqrt(58)))+(57/49)*((log(2))*(log(45472))*(sqrt(58)))+(57/49)*((log(14))*(log(7))*(sqrt(58)))+(57/98)*((log(392))*(log(7))*(sqrt(58)))+(-159885/181888)*((log(209))*(sqrt(58)))+(-70131/181888)*((log(112))*(sqrt(58)))+(-29163/51968)*((log(153))*(sqrt(58)))+(-117/25984)*((log(1653))*(sqrt(58)))+(57/49)*((polylog(2, -3/8))*(sqrt(58)))+(57/49)*((re(polylog(2, 57/232 + 133*I/232)))*(sqrt(58)))+(57/98)*((log(1653)**2)*(sqrt(58)))+(519/812)*((atan(25/19))*(sqrt(58)))+(5571/812)*((atan(1/4))*(sqrt(58)))+(-171/49)*((log(2)**2)*(sqrt(58)))+(1367529/363776)*((log(57))*(sqrt(58)))+(-171/49)*((log(1653))*(log(2))*(sqrt(58)))+(-57/49)*((log(112))*(log(14))*(sqrt(58)))+(-57/49)*((log(19))*(log(57))*(sqrt(58)))+(-57/98)*((log(29))*(log(57))*(sqrt(58)))+(-57/98)*((log(261))*(log(57))*(sqrt(58)))+(-57/98)*((log(45472))*(log(57))*(sqrt(58)))+(-57/98)*((log(112))*(log(392))*(sqrt(58)))+(57/49)*((log(14))*(log(57))*(sqrt(58)))+(57/49)*((log(112))*(log(19))*(sqrt(58)))+(57/98)*((log(112))*(log(29))*(sqrt(58)))+(57/98)*((log(392))*(log(57))*(sqrt(58)))+(57/98)*((log(112))*(log(261))*(sqrt(58)))+(57/98)*((log(112))*(log(45472))*(sqrt(58)))+(12221/7424)*((log(2057))*(sqrt(58)))+(182/29)*((atan(1/11))*(sqrt(58)))+(-103/116)*((log(61))*(sqrt(58)))+(-71/58)*((atan(1/2))*(sqrt(58)))+(-89/58)*((atan(11/13))*(sqrt(58)))+(89/58)*((atan(40/13))*(sqrt(58)))+(-18/5)*((sqrt(26)))+(-6655/3328)*((log(2057))*(sqrt(26)))+(-647/130)*((atan(1/4))*(sqrt(26)))+(-2103/4394)*((log(3))*(sqrt(26)))+(17/52)*((log(10))*(sqrt(26)))+(189/50)*((log(2)**2)*(sqrt(26)))+(-27/25)*((polylog(2, -3/8))*(sqrt(26)))+(-27/25)*((re(polylog(2, 9/104 + 45*I/104)))*(sqrt(26)))+(-27/50)*((log(351)**2)*(sqrt(26)))+(243/50)*((log(3)**2)*(sqrt(26)))+(-98764097/14060800)*((log(13))*(sqrt(26)))+(153171/2812160)*((log(10400))*(sqrt(26)))+(-9/20)*((log(5))*(sqrt(26)))+(421/8320)*((log(351))*(sqrt(26)))+(2079/1664)*((log(99))*(sqrt(26)))+(7289/41600)*((log(80))*(sqrt(26)))+(10683/16640)*((log(153))*(sqrt(26)))+(471645021/14060800)*((log(2))*(sqrt(26)))+(-54/25)*((log(3))*(log(80))*(sqrt(26)))+(-27/50)*((log(13))*(log(80))*(sqrt(26)))+(-27/50)*((log(117))*(log(80))*(sqrt(26)))+(-27/50)*((log(10400))*(log(80))*(sqrt(26)))+(27/25)*((log(13))*(log(3))*(sqrt(26)))+(27/25)*((log(10))*(log(80))*(sqrt(26)))+(27/50)*((log(200))*(log(80))*(sqrt(26)))+(81/25)*((log(2))*(log(351))*(sqrt(26)))+(-51633/87880)*((log(765))*(sqrt(26)))+(-12528/10985)*((log(72))*(sqrt(26)))+(-463/325)*((log(130))*(sqrt(26)))+(51633/87880)*((log(1352))*(sqrt(26)))+(27/25)*((polylog(2, -3/13))*(sqrt(26)))+(27/25)*((re(polylog(2, 9/169 + 45*I/169)))*(sqrt(26)))+(1201/65)*((atan(1/13))*(sqrt(26)))+(-647/130)*((atan(32/9))*(sqrt(26)))+(64477/43940)*((log(65))*(sqrt(26)))+(-27/25)*((log(10))*(log(130))*(sqrt(26)))+(-27/50)*((log(130))*(log(200))*(sqrt(26)))+(54/25)*((log(130))*(log(3))*(sqrt(26)))+(27/50)*((log(13))*(log(130))*(sqrt(26)))+(27/50)*((log(117))*(log(130))*(sqrt(26)))+(27/50)*((log(10400))*(log(130))*(sqrt(26)))+(4768/2197)*((log(2720))*(sqrt(26)))+(-19/4)*((atan(1/11))*(sqrt(26)))+(5/52)*((log(61))*(sqrt(26)))+(-375/52)*((atan(28/3))*(sqrt(26)))+(375/52)*((atan(41/3))*(sqrt(26)))+(73/4)*((atan(1/8))*(sqrt(26)))+(-5)*((sqrt(82)))+(-50656/561249)*((log(117))*(sqrt(82)))+(-1222729/2244996)*((log(13))*(sqrt(82)))+(-15895/124722)*((log(246))*(sqrt(82)))+(-25177/110864)*((log(41))*(sqrt(82)))+(-6241/332592)*((log(106272))*(sqrt(82)))+(-5245/166296)*((log(1352))*(sqrt(82)))+(7/162)*((log(7))*(sqrt(82)))+(-919/984)*((log(3))*(sqrt(82)))+(-3373/492)*((atan(9))*(sqrt(82)))+(-3/82)*((log(39))*(sqrt(82)))+(-2/27)*((polylog(2, -3/13))*(sqrt(82)))+(-2/27)*((re(polylog(2, 2/533 - 18*I/533)))*(sqrt(82)))+(-1/27)*((log(13)**2)*(sqrt(82)))+(-1/27)*((log(246)**2)*(sqrt(82)))+(2/27)*((polylog(2, -3/4))*(sqrt(82)))+(2/27)*((re(polylog(2, 1/82 - 9*I/82)))*(sqrt(82)))+(-1/9)*((log(2)**2)*(sqrt(82)))+(1/27)*((log(123)**2)*(sqrt(82)))+(3/82)*((log(12))*(sqrt(82)))+(487/2952)*((log(123))*(sqrt(82)))+(1056/6929)*((log(2720))*(sqrt(82)))+(3373/492)*((atan(1/13))*(sqrt(82)))+(3395/13284)*((log(6))*(sqrt(82)))+(5245/166296)*((log(765))*(sqrt(82)))+(30426859/8979984)*((log(2))*(sqrt(82)))+(-4/27)*((log(12))*(log(3))*(sqrt(82)))+(-2/27)*((log(123))*(log(2))*(sqrt(82)))+(-2/27)*((log(39))*(log(41))*(sqrt(82)))+(-1/27)*((log(12))*(log(72))*(sqrt(82)))+(-1/27)*((log(106272))*(log(39))*(sqrt(82)))+(2/27)*((log(12))*(log(41))*(sqrt(82)))+(2/27)*((log(13))*(log(246))*(sqrt(82)))+(1/27)*((log(106272))*(log(12))*(sqrt(82)))+(1/27)*((log(39))*(log(72))*(sqrt(82)))+(4/27)*((log(3))*(log(39))*(sqrt(82)))+(180/41)*((atan(3/7))*(sqrt(82)))+(-209/164)*((log(29))*(sqrt(82)))+(519/82)*((atan(30/17))*(sqrt(82)))+(-519/82)*((atan(71/17))*(sqrt(82)))+(207/164)*((log(65))*(sqrt(82)))+(583/82)*((atan(1/8))*(sqrt(82)))+(-9/5)*((sqrt(34)))+(-22011/6800)*((log(2))*(sqrt(34)))+(-1641/680)*((log(3))*(sqrt(34)))+(3393/3400)*((log(5))*(sqrt(34)))+(-4389/3400)*((log(7))*(sqrt(34)))+(-1919/170)*((atan(1/3))*(sqrt(34)))+(-39/170)*((log(34))*(sqrt(34)))+(-18/25)*((log(5)**2)*(sqrt(34)))+(-18/25)*((polylog(2, -3/4))*(sqrt(34)))+(-18/25)*((re(polylog(2, 9/34 + 15*I/34)))*(sqrt(34)))+(81/25)*((log(2)**2)*(sqrt(34)))+(-9/25)*((log(153)**2)*(sqrt(34)))+(18/25)*((polylog(2, -1/3))*(sqrt(34)))+(18/25)*((re(polylog(2, 2/17 + 10*I/51)))*(sqrt(34)))+(9/25)*((log(34)**2)*(sqrt(34)))+(72/25)*((log(3)**2)*(sqrt(34)))+(-152/85)*((atan(9/2))*(sqrt(34)))+(63/680)*((log(153))*(sqrt(34)))+(243/272)*((log(17))*(sqrt(34)))+(93/1360)*((log(13600))*(sqrt(34)))+(747/3400)*((log(20))*(sqrt(34)))+(2961/3400)*((log(21))*(sqrt(34)))+(-54/25)*((log(3))*(log(5))*(sqrt(34)))+(-18/25)*((log(20))*(log(3))*(sqrt(34)))+(-18/25)*((log(200))*(log(3))*(sqrt(34)))+(-9/25)*((log(200))*(log(5))*(sqrt(34)))+(-9/25)*((log(17))*(log(20))*(sqrt(34)))+(-9/25)*((log(153))*(log(20))*(sqrt(34)))+(-9/25)*((log(13600))*(log(20))*(sqrt(34)))+(18/25)*((log(153))*(log(2))*(sqrt(34)))+(18/25)*((log(17))*(log(3))*(sqrt(34)))+(18/25)*((log(153))*(log(3))*(sqrt(34)))+(18/25)*((log(13600))*(log(3))*(sqrt(34)))+(18/25)*((log(20))*(log(5))*(sqrt(34)))+(9/25)*((log(17))*(log(5))*(sqrt(34)))+(9/25)*((log(153))*(log(5))*(sqrt(34)))+(9/25)*((log(13600))*(log(5))*(sqrt(34)))+(9/25)*((log(20))*(log(200))*(sqrt(34)))+(-6/17)*((log(10))*(sqrt(34)))+(-99/68)*((atan(3/7))*(sqrt(34)))+(-45/68)*((log(29))*(sqrt(34)))+(-227/68)*((atan(22/3))*(sqrt(34)))+(227/68)*((atan(13))*(sqrt(34)))+(549/680)*((log(45))*(sqrt(34)))+(745/68)*((atan(1/2))*(sqrt(34)))+(-27/2)*((sqrt(13)))+(-3963/208)*((log(11))*(sqrt(13)))+(-333/52)*((atan(1/3))*(sqrt(13)))+(-134343/2600)*((log(2))*(sqrt(13)))+(-99/8)*((polylog(2, -1/3))*(sqrt(13)))+(-99/8)*((re(polylog(2, 11/13 - 22*I/39)))*(sqrt(13)))+(-99/16)*((log(143)**2)*(sqrt(13)))+(-93/13)*((log(195))*(sqrt(13)))+(-72/13)*((log(10))*(sqrt(13)))+(-2529/650)*((log(13))*(sqrt(13)))+(675/104)*((log(26))*(sqrt(13)))+(34/13)*((atan(1/2))*(sqrt(13)))+(901/52)*((atan(1/5))*(sqrt(13)))+(142/13)*((atan(1/8))*(sqrt(13)))+(2817/104)*((log(3))*(sqrt(13)))+(87/26)*((log(143))*(sqrt(13)))+(198/13)*((log(6))*(sqrt(13)))+(99/8)*((polylog(2, -5/11))*(sqrt(13)))+(99/8)*((re(polylog(2, 15/13 - 10*I/13)))*(sqrt(13)))+(99/16)*((log(195)**2)*(sqrt(13)))+(99/52)*((log(3328))*(sqrt(13)))+(-2205/104)*((log(5))*(sqrt(13)))+(783/104)*((log(45))*(sqrt(13)))+(197/208)*((pi)*(sqrt(13)))+(1587/208)*((log(15))*(sqrt(13)))+(-297/4)*((log(11))*(log(2))*(sqrt(13)))+(-99/8)*((log(15))*(log(33))*(sqrt(13)))+(-99/16)*((log(15))*(log(26))*(sqrt(13)))+(-99/16)*((log(117))*(log(15))*(sqrt(13)))+(-99/16)*((log(15))*(log(3328))*(sqrt(13)))+(99/8)*((log(11))*(log(33))*(sqrt(13)))+(99/16)*((log(11))*(log(26))*(sqrt(13)))+(99/16)*((log(11))*(log(117))*(sqrt(13)))+(99/16)*((log(11))*(log(3328))*(sqrt(13)))+(297/4)*((log(15))*(log(2))*(sqrt(13)))+(-6)*((sqrt(10)))+(27/10)*((log(3))*(sqrt(10)))+(1/20)*((log(5))*(sqrt(10)))+(63/20)*((atan(1/3))*(sqrt(10)))+(3/5)*((log(2))*(sqrt(10)))+(9/16)*((pi)*(sqrt(10)))+(1/5)*((log(40))*(sqrt(10)))+(33/20)*((atan(1/2))*(sqrt(10)))+(8/5)*((atan(7/4))*(sqrt(5)))+(5)*((log(10)))+(-3)*((sqrt(290)))+(99/1160)*((log(10))*(sqrt(290)))+(-221/145)*((atan(11/13))*(sqrt(290)))+(156/145)*((atan(21/13))*(sqrt(290)))+(1009/580)*((log(61))*(sqrt(290)))+(13/116)*((pi)*(sqrt(290)))+(-11/40)*((log(29))*(sqrt(290)))+(-9/7)*((sqrt(130)))+(-627/260)*((log(61))*(sqrt(130)))+(-301/260)*((atan(21/13))*(sqrt(130)))+(1159/260)*((atan(3/2))*(sqrt(130)))+(99129/12740)*((log(13))*(sqrt(130)))+(14199/3640)*((log(10))*(sqrt(130)))+(-1521/1960)*((log(490))*(sqrt(130)))+(-90/49)*((log(520))*(sqrt(130)))+(-33/10)*((atan(9/7))*(sqrt(130)))+(5679/980)*((log(7))*(sqrt(130)))+(-9/7)*((sqrt(410)))+(129/820)*((atan(11/13))*(sqrt(410)))+(273/1640)*((log(29))*(sqrt(410)))+(13702/10045)*((log(13))*(sqrt(410)))+(193/82)*((atan(3/2))*(sqrt(410)))+(-2063689/4644808)*((log(10))*(sqrt(410)))+(4220207/4644808)*((log(41))*(sqrt(410)))+(-1103798/2903005)*((log(20090))*(sqrt(410)))+(-16700/2009)*((log(20))*(sqrt(410)))+(-1490/2009)*((log(520))*(sqrt(410)))+(-1283/820)*((atan(9/7))*(sqrt(410)))+(-1283/820)*((atan(22/7))*(sqrt(410)))+(12360/2009)*((log(7))*(sqrt(410)))+(14859/80360)*((log(490))*(sqrt(410)))+(-1757/820)*((atan(30/17))*(sqrt(410)))+(-9029441/2903005)*((log(17))*(sqrt(410)))+(7320/2009)*((log(24))*(sqrt(410)))+(-13/7)*((polylog(2, -17/7))*(sqrt(410)))+(-13/7)*((re(polylog(2, 323/533 - 119*I/533)))*(sqrt(410)))+(-13/14)*((log(697)**2)*(sqrt(410)))+(-1/2)*((log(697))*(sqrt(410)))+(13/7)*((polylog(2, -13/7))*(sqrt(410)))+(13/7)*((re(polylog(2, 19/41 - 7*I/41)))*(sqrt(410)))+(13/14)*((log(533)**2)*(sqrt(410)))+(1089/4018)*((log(533))*(sqrt(410)))+(-13/14)*((log(13))*(log(6929))*(sqrt(410)))+(-13/7)*((log(13))*(log(20090))*(sqrt(410)))+(-13/14)*((log(17))*(log(490))*(sqrt(410)))+(13/14)*((log(13))*(log(490))*(sqrt(410)))+(13/14)*((log(17))*(log(6929))*(sqrt(410)))+(13/7)*((log(17))*(log(20090))*(sqrt(410)))+(111/82)*((atan(11/24))*(sqrt(410)))+(-194/205)*((atan(1/13))*(sqrt(410)))+(-9/11)*((sqrt(170)))+(-281/340)*((log(29))*(sqrt(170)))+(-253/340)*((atan(11/13))*(sqrt(170)))+(387/170)*((log(3))*(sqrt(170)))+(1511/340)*((atan(3/4))*(sqrt(170)))+(4111/7480)*((log(10))*(sqrt(170)))+(-1183/4840)*((log(1210))*(sqrt(170)))+(-504/605)*((log(4896))*(sqrt(170)))+(-37/10)*((atan(7/11))*(sqrt(170)))+(504/605)*((log(605))*(sqrt(170)))+(1183/4840)*((log(2873))*(sqrt(170)))+(-15/2)*((sqrt(65)))+(-706347/550160)*((log(4293))*(sqrt(65)))+(-99328/34385)*((log(2645))*(sqrt(65)))+(52334329841/75098559250)*((log(4160))*(sqrt(65)))+(-2727/832)*((log(15))*(sqrt(65)))+(-2727/832)*((log(184))*(sqrt(65)))+(-2511/520)*((atan(1/3))*(sqrt(65)))+(-47/52)*((log(10))*(sqrt(65)))+(-297/32)*((polylog(2, -5/11))*(sqrt(65)))+(-297/32)*((re(polylog(2, 35/39 + 20*I/39)))*(sqrt(65)))+(-297/64)*((log(195)**2)*(sqrt(65)))+(333/520)*((log(3))*(sqrt(65)))+(-153/26)*((log(6))*(sqrt(65)))+(-16479/832)*((log(23))*(sqrt(65)))+(156027888017/37549279625)*((log(13))*(sqrt(65)))+(-25/13)*((log(26))*(sqrt(65)))+(252/65)*((atan(3/4))*(sqrt(65)))+(2453519834993/150197118500)*((log(5))*(sqrt(65)))+(297/32)*((polylog(2, -9/23))*(sqrt(65)))+(297/32)*((re(polylog(2, 231/299 + 132*I/299)))*(sqrt(65)))+(297/64)*((log(23)**2)*(sqrt(65)))+(297/64)*((log(3861)**2)*(sqrt(65)))+(6319/520)*((atan(1/23))*(sqrt(65)))+(2565/8)*((log(2)**2)*(sqrt(65)))+(2727/832)*((log(297))*(sqrt(65)))+(-99/104)*((atan(17/33))*(sqrt(65)))+(109009/1040)*((log(2))*(sqrt(65)))+(14607/13754)*((log(3861))*(sqrt(65)))+(33165/6877)*((log(132))*(sqrt(65)))+(706347/550160)*((log(5290))*(sqrt(65)))+(-891/32)*((log(15))*(log(2))*(sqrt(65)))+(-891/32)*((log(2))*(log(33))*(sqrt(65)))+(-891/32)*((log(184))*(log(2))*(sqrt(65)))+(-855/32)*((log(2))*(log(26))*(sqrt(65)))+(-891/64)*((log(1053))*(log(2))*(sqrt(65)))+(-855/16)*((log(2))*(log(4160))*(sqrt(65)))+(-297/32)*((log(23))*(log(3861))*(sqrt(65)))+(-297/32)*((log(297))*(log(33))*(sqrt(65)))+(-297/64)*((log(15))*(log(320))*(sqrt(65)))+(-297/64)*((log(26))*(log(297))*(sqrt(65)))+(-297/64)*((log(184))*(log(320))*(sqrt(65)))+(-297/64)*((log(1053))*(log(297))*(sqrt(65)))+(-297/64)*((log(297))*(log(4160))*(sqrt(65)))+(297/32)*((log(15))*(log(33))*(sqrt(65)))+(297/32)*((log(184))*(log(33))*(sqrt(65)))+(297/64)*((log(15))*(log(26))*(sqrt(65)))+(297/64)*((log(1053))*(log(15))*(sqrt(65)))+(297/64)*((log(15))*(log(4160))*(sqrt(65)))+(297/64)*((log(184))*(log(26))*(sqrt(65)))+(297/64)*((log(1053))*(log(184))*(sqrt(65)))+(297/64)*((log(184))*(log(4160))*(sqrt(65)))+(297/64)*((log(297))*(log(320))*(sqrt(65)))+(891/32)*((log(2))*(log(297))*(sqrt(65)))+(855/32)*((log(2))*(log(320))*(sqrt(65)))+(-16128/7865)*((log(605))*(sqrt(65)))+(1543/520)*((atan(7/11))*(sqrt(65)))+(1543/520)*((atan(1/21))*(sqrt(65)))+(16128/7865)*((log(4896))*(sqrt(65)))+(-28003/4160)*((log(11))*(sqrt(65)))+(99328/34385)*((log(27136))*(sqrt(65)))+(-5985/6292)*((log(63))*(sqrt(65)))+(-4669/9680)*((log(2873))*(sqrt(65)))+(-3183/832)*((log(88))*(sqrt(65)))+(273/32)*((polylog(2, -13/11))*(sqrt(65)))+(273/32)*((re(polylog(2, 147/143 + 84*I/143)))*(sqrt(65)))+(273/64)*((log(11)**2)*(sqrt(65)))+(273/64)*((log(3549)**2)*(sqrt(65)))+(22199/2080)*((log(273))*(sqrt(65)))+(4669/9680)*((log(1210))*(sqrt(65)))+(5259/6292)*((log(3549))*(sqrt(65)))+(-819/32)*((log(2))*(log(88))*(sqrt(65)))+(-1365/64)*((log(13))*(log(273))*(sqrt(65)))+(-273/32)*((log(11))*(log(3549))*(sqrt(65)))+(-273/32)*((log(21))*(log(273))*(sqrt(65)))+(-273/64)*((log(26))*(log(273))*(sqrt(65)))+(-273/64)*((log(320))*(log(88))*(sqrt(65)))+(-273/32)*((log(273))*(log(4160))*(sqrt(65)))+(273/32)*((log(21))*(log(88))*(sqrt(65)))+(273/64)*((log(26))*(log(88))*(sqrt(65)))+(273/64)*((log(4160))*(log(88))*(sqrt(65)))+(273/64)*((log(273))*(log(320))*(sqrt(65)))+(819/16)*((log(2))*(log(273))*(sqrt(65)))+(819/64)*((log(13))*(log(88))*(sqrt(65)))+(-3559/520)*((atan(1/13))*(sqrt(65)))+(-2811/4160)*((log(19))*(sqrt(65)))+(-273/32)*((polylog(2, -19/21))*(sqrt(65)))+(-273/32)*((re(polylog(2, 133/169 + 76*I/169)))*(sqrt(65)))+(-273/64)*((log(247)**2)*(sqrt(65)))+(-527/208)*((log(53))*(sqrt(65)))+(-139/52)*((log(247))*(sqrt(65)))+(3/40)*((atan(9/19))*(sqrt(65)))+(188/65)*((atan(17/20))*(sqrt(65)))+(476/65)*((atan(3/16))*(sqrt(65)))+(193/65)*((log(17))*(sqrt(65)))+(-4095/64)*((log(13))*(log(2))*(sqrt(65)))+(-819/32)*((log(19))*(log(2))*(sqrt(65)))+(-819/32)*((log(2))*(log(21))*(sqrt(65)))+(-273/64)*((log(19))*(log(320))*(sqrt(65)))+(273/32)*((log(19))*(log(21))*(sqrt(65)))+(273/64)*((log(19))*(log(26))*(sqrt(65)))+(273/64)*((log(19))*(log(4160))*(sqrt(65)))+(819/64)*((log(13))*(log(19))*(sqrt(65)))+(-51/23)*((sqrt(530)))+(-128/2645)*((log(2645))*(sqrt(530)))+(-81/21160)*((log(4293))*(sqrt(530)))+(24759/48760)*((log(10))*(sqrt(530)))+(41/10)*((atan(1/23))*(sqrt(530)))+(81/21160)*((log(5290))*(sqrt(530)))+(128/2645)*((log(27136))*(sqrt(530)))+(-81/5290)*((log(3))*(sqrt(530)))+(-491/1060)*((log(5))*(sqrt(530)))+(-293/1060)*((log(13))*(sqrt(530)))+(1001/530)*((atan(7/9))*(sqrt(530)))+(531/265)*((atan(20/17))*(sqrt(530)))+(-531/265)*((atan(73/17))*(sqrt(530)))+(9469/9752)*((log(53))*(sqrt(530)))+(586/265)*((atan(3/16))*(sqrt(530)))+(-15)*((sqrt(2)))+(-9/2)*((log(3))*(sqrt(2)))+(9/2)*((atan(1/3))*(sqrt(2)))+(11/4)*((log(10))*(sqrt(2)))+(-11/4)*((log(5))*(sqrt(2)))+(5)*((log(2))*(sqrt(2)))+(-4)*((atan(1/2))*(sqrt(2)))+(9/4)*((atan(7/9))*(sqrt(2)))+(-43/4)*((atan(4/7))*(sqrt(2)))+(25/4)*((atan(7/4))*(sqrt(2)))+(43/4)*((atan(9/7))*(sqrt(2)))+(7/2)*((log(13))*(sqrt(2)))+(-71/58)*((atan(5/27))*(sqrt(58)))+(-69/116)*((log(26))*(sqrt(58)))+(37/116)*((log(10))*(sqrt(58)))+(-915/1624)*((log(1856))*(sqrt(58)))+(475/812)*((atan(9/8))*(sqrt(58)))+(24057/14848)*((log(3645))*(sqrt(58)))+(-109839/103936)*((log(1805))*(sqrt(58)))+(-57/49)*((polylog(2, -8/3))*(sqrt(58)))+(-57/49)*((re(polylog(2, 12/19 - 28*I/19)))*(sqrt(58)))+(57/49)*((log(7)**2)*(sqrt(58)))+(57/49)*((polylog(2, -19/8))*(sqrt(58)))+(57/49)*((re(polylog(2, 9/16 - 21*I/16)))*(sqrt(58)))+(57/98)*((log(57)**2)*(sqrt(58)))+(101/3584)*((log(2842))*(sqrt(58)))+(473/196)*((log(11))*(sqrt(58)))+(881/812)*((log(34))*(sqrt(58)))+(11453/12544)*((log(56))*(sqrt(58)))+(-513/98)*((log(2))*(log(7))*(sqrt(58)))+(-285/98)*((log(2))*(log(57))*(sqrt(58)))+(-171/98)*((log(1421))*(log(2))*(sqrt(58)))+(-57/49)*((log(3))*(log(7))*(sqrt(58)))+(-57/49)*((log(3))*(log(57))*(sqrt(58)))+(-57/49)*((log(56))*(log(7))*(sqrt(58)))+(-57/98)*((log(7))*(log(722))*(sqrt(58)))+(-57/98)*((log(2842))*(log(7))*(sqrt(58)))+(-57/98)*((log(1421))*(log(56))*(sqrt(58)))+(-57/98)*((log(57))*(log(722))*(sqrt(58)))+(-57/98)*((log(2842))*(log(57))*(sqrt(58)))+(57/49)*((log(3))*(log(56))*(sqrt(58)))+(57/49)*((log(57))*(log(7))*(sqrt(58)))+(57/98)*((log(1421))*(log(7))*(sqrt(58)))+(57/98)*((log(56))*(log(722))*(sqrt(58)))+(57/98)*((log(2842))*(log(56))*(sqrt(58)))+(57/98)*((log(1421))*(log(57))*(sqrt(58)))+(171/49)*((log(2))*(log(3))*(sqrt(58)))+(171/98)*((log(2))*(log(56))*(sqrt(58)))+(171/98)*((log(2))*(log(722))*(sqrt(58)))+(171/98)*((log(2))*(log(2842))*(sqrt(58)))+(-11/40)*((log(290))*(sqrt(290)))+(13/58)*((atan(40/13))*(sqrt(290)))+(29/2)*((log(29)))+(-39/17)*((sqrt(1189)))+(465/1394)*((log(29))*(sqrt(1189)))+(-12516/20213)*((log(17))*(sqrt(1189)))+(8640/11849)*((log(24))*(sqrt(1189)))+(465/1394)*((log(41))*(sqrt(1189)))+(31/41)*((atan(30/17))*(sqrt(1189)))+(-103/1189)*((atan(18/13))*(sqrt(1189)))+(-735/11849)*((log(7))*(sqrt(1189)))+(-103/1189)*((atan(11/13))*(sqrt(1189)))+(427/1189)*((atan(19/7))*(sqrt(1189)))+(59/1189)*((log(10))*(sqrt(1189)))+(-11/9)*((sqrt(754)))+(-357778477/587939040)*((log(29))*(sqrt(754)))+(-4760/9477)*((log(40))*(sqrt(754)))+(159181279/195979680)*((log(26))*(sqrt(754)))+(-119123543/587939040)*((log(549666))*(sqrt(754)))+(-815/3016)*((log(17))*(sqrt(754)))+(-364/81)*((log(3)**2)*(sqrt(754)))+(399/377)*((atan(35/43))*(sqrt(754)))+(91/243)*((polylog(2, -19/21))*(sqrt(754)))+(91/243)*((re(polylog(2, 95/338 + 513*I/338)))*(sqrt(754)))+(91/486)*((log(494)**2)*(sqrt(754)))+(1455/1508)*((log(106))*(sqrt(754)))+(727157/366444)*((log(3))*(sqrt(754)))+(9739/13572)*((atan(18/13))*(sqrt(754)))+(329241457/396858852)*((log(19))*(sqrt(754)))+(-91/243)*((log(19))*(log(7))*(sqrt(754)))+(-91/162)*((log(21141))*(log(3))*(sqrt(754)))+(-91/486)*((log(19))*(log(26))*(sqrt(754)))+(-91/486)*((log(19))*(log(4394))*(sqrt(754)))+(-91/486)*((log(19))*(log(549666))*(sqrt(754)))+(91/81)*((log(3))*(log(7))*(sqrt(754)))+(91/162)*((log(26))*(log(3))*(sqrt(754)))+(91/162)*((log(3))*(log(4394))*(sqrt(754)))+(455/486)*((log(3))*(log(549666))*(sqrt(754)))+(91/486)*((log(19))*(log(21141))*(sqrt(754)))+(182/243)*((log(19))*(log(3))*(sqrt(754)))+(-390139/542880)*((log(75809))*(sqrt(754)))+(-38327/37908)*((log(91))*(sqrt(754)))+(-24103/13572)*((atan(17/30))*(sqrt(754)))+(-2387/28080)*((log(5))*(sqrt(754)))+(-91/243)*((polylog(2, -13/30))*(sqrt(754)))+(-91/243)*((re(polylog(2, 7/52 + 189*I/260)))*(sqrt(754)))+(-91/486)*((log(5)**2)*(sqrt(754)))+(-91/486)*((log(1183)**2)*(sqrt(754)))+(2387/28080)*((log(1183))*(sqrt(754)))+(12061/84240)*((log(270))*(sqrt(754)))+(28529/125280)*((log(6929))*(sqrt(754)))+(39977/81432)*((log(26100))*(sqrt(754)))+(316351/758160)*((log(301))*(sqrt(754)))+(-455/243)*((log(3))*(log(91))*(sqrt(754)))+(-91/243)*((log(270))*(log(7))*(sqrt(754)))+(-91/486)*((log(26))*(log(270))*(sqrt(754)))+(-91/486)*((log(21141))*(log(91))*(sqrt(754)))+(-91/486)*((log(270))*(log(4394))*(sqrt(754)))+(-91/486)*((log(270))*(log(549666))*(sqrt(754)))+(91/243)*((log(1183))*(log(5))*(sqrt(754)))+(91/243)*((log(7))*(log(91))*(sqrt(754)))+(91/486)*((log(26))*(log(91))*(sqrt(754)))+(91/486)*((log(4394))*(log(91))*(sqrt(754)))+(91/243)*((log(549666))*(log(91))*(sqrt(754)))+(91/486)*((log(21141))*(log(270))*(sqrt(754)))+(182/243)*((log(270))*(log(3))*(sqrt(754)))+(-5/8)*((sqrt(1537)))+(-589092343/1463531400)*((log(29))*(sqrt(1537)))+(1419/1537)*((atan(4/19))*(sqrt(1537)))+(850787/1770624)*((log(13))*(sqrt(1537)))+(456/1537)*((log(106))*(sqrt(1537)))+(1867/1537)*((atan(35/43))*(sqrt(1537)))+(-353159/5533200)*((log(75809))*(sqrt(1537)))+(-6637/6148)*((atan(17/30))*(sqrt(1537)))+(14005/73776)*((log(26100))*(sqrt(1537)))+(-6637/6148)*((atan(43/18))*(sqrt(1537)))+(2299361/11066400)*((log(5))*(sqrt(1537)))+(-13640503/22132800)*((log(43))*(sqrt(1537)))+(-59959/381600)*((log(40))*(sqrt(1537)))+(-43576/345825)*((log(6929))*(sqrt(1537)))+(-1127377939/2927062800)*((log(885312))*(sqrt(1537)))+(13/32)*((polylog(2, -13/30))*(sqrt(1537)))+(13/32)*((re(polylog(2, 93/265 - 72*I/265)))*(sqrt(1537)))+(13/64)*((log(5)**2)*(sqrt(1537)))+(13/64)*((log(2067)**2)*(sqrt(1537)))+(88/11925)*((log(2067))*(sqrt(1537)))+(-9859/73776)*((log(2))*(sqrt(1537)))+(1607349161/2927062800)*((log(53))*(sqrt(1537)))+(-13/32)*((log(2))*(log(885312))*(sqrt(1537)))+(-13/16)*((log(2))*(log(40))*(sqrt(1537)))+(-13/32)*((log(13))*(log(3))*(sqrt(1537)))+(-13/32)*((log(2067))*(log(5))*(sqrt(1537)))+(-13/64)*((log(13))*(log(53))*(sqrt(1537)))+(-13/64)*((log(13))*(log(8957))*(sqrt(1537)))+(-13/64)*((log(13))*(log(885312))*(sqrt(1537)))+(-13/64)*((log(16704))*(log(40))*(sqrt(1537)))+(13/32)*((log(3))*(log(40))*(sqrt(1537)))+(13/64)*((log(5))*(log(885312))*(sqrt(1537)))+(13/64)*((log(13))*(log(16704))*(sqrt(1537)))+(13/64)*((log(40))*(log(53))*(sqrt(1537)))+(13/64)*((log(40))*(log(8957))*(sqrt(1537)))+(13/64)*((log(40))*(log(885312))*(sqrt(1537)))+(-935995811/936660096)*((log(23))*(sqrt(1537)))+(-208897/1770624)*((log(41))*(sqrt(1537)))+(-5897/6148)*((atan(1/23))*(sqrt(1537)))+(-13/32)*((polylog(2, -23/18))*(sqrt(1537)))+(-13/32)*((re(polylog(2, 713/689 - 552*I/689)))*(sqrt(1537)))+(-13/64)*((log(1219)**2)*(sqrt(1537)))+(35/212)*((log(1219))*(sqrt(1537)))+(489/12296)*((log(10))*(sqrt(1537)))+(831/6148)*((atan(11/13))*(sqrt(1537)))+(1242227/1770624)*((log(24))*(sqrt(1537)))+(-13/16)*((log(2))*(log(23))*(sqrt(1537)))+(-13/32)*((log(24))*(log(3))*(sqrt(1537)))+(-13/64)*((log(16704))*(log(23))*(sqrt(1537)))+(-13/64)*((log(24))*(log(53))*(sqrt(1537)))+(-13/64)*((log(24))*(log(8957))*(sqrt(1537)))+(-13/64)*((log(24))*(log(885312))*(sqrt(1537)))+(13/8)*((log(2))*(log(24))*(sqrt(1537)))+(13/32)*((log(23))*(log(3))*(sqrt(1537)))+(13/64)*((log(23))*(log(53))*(sqrt(1537)))+(13/64)*((log(23))*(log(8957))*(sqrt(1537)))+(13/64)*((log(23))*(log(885312))*(sqrt(1537)))+(13/64)*((log(16704))*(log(24))*(sqrt(1537)))+(1419/1537)*((atan(25/19))*(sqrt(1537)))+(-252/1537)*((log(34))*(sqrt(1537)))+(-185/1537)*((atan(11/41))*(sqrt(1537)))+(-21/8)*((sqrt(145)))+(-149/290)*((log(13))*(sqrt(145)))+(-254/145)*((atan(5/27))*(sqrt(145)))+(-207/464)*((log(1856))*(sqrt(145)))+(-24/145)*((atan(4/19))*(sqrt(145)))+(207/464)*((log(29))*(sqrt(145)))+(72/145)*((log(26))*(sqrt(145)))+(-3249/7424)*((log(1805))*(sqrt(145)))+(46/29)*((atan(9/8))*(sqrt(145)))+(6561/7424)*((log(3645))*(sqrt(145)))+(-353/260)*((log(34))*(sqrt(26)))+(-11/4)*((log(11))*(sqrt(26)))+(9/40)*((log(650))*(sqrt(26)))+(27/25)*((polylog(2, -8/3))*(sqrt(26)))+(27/25)*((re(polylog(2, 4/9 - 20*I/9)))*(sqrt(26)))+(647/130)*((atan(19/9))*(sqrt(26)))+(-81/50)*((log(162))*(log(2))*(sqrt(26)))+(-81/50)*((log(2))*(log(650))*(sqrt(26)))+(81/25)*((log(2))*(log(5))*(sqrt(26)))+(81/50)*((log(2))*(log(325))*(sqrt(26)))+(823/520)*((log(85))*(sqrt(26)))+(-81/25)*((log(2))*(log(3))*(sqrt(26)))+(-27/25)*((polylog(2, -13/3))*(sqrt(26)))+(-27/25)*((re(polylog(2, 13/18 - 65*I/18)))*(sqrt(26)))+(-27/50)*((log(52)**2)*(sqrt(26)))+(-9/20)*((log(52))*(sqrt(26)))+(-27/25)*((log(13))*(log(5))*(sqrt(26)))+(-27/50)*((log(13))*(log(325))*(sqrt(26)))+(27/50)*((log(13))*(log(162))*(sqrt(26)))+(27/50)*((log(13))*(log(650))*(sqrt(26)))+(81/50)*((log(13))*(log(2))*(sqrt(26)))+(301/260)*((atan(28/3))*(sqrt(130)))+(-301/260)*((atan(41/3))*(sqrt(130)))+(-180/49)*((log(20))*(sqrt(130)))+(13/2)*((log(13)))+(-3)*((sqrt(533)))+(-165/1066)*((log(13))*(sqrt(533)))+(11/26)*((log(41))*(sqrt(533)))+(665/1066)*((atan(22/7))*(sqrt(533)))+(-483/1066)*((atan(9/7))*(sqrt(533)))+(-61/533)*((log(10))*(sqrt(533)))+(7/164)*((pi)*(sqrt(533)))+(11/26)*((log(533))*(sqrt(533)))+(3/10)*((sqrt(689)))+(-643/13780)*((log(10))*(sqrt(689)))+(124/265)*((log(20))*(sqrt(689)))+(-6450664819/13478507380)*((log(53))*(sqrt(689)))+(-3009721493/13478507380)*((log(275600))*(sqrt(689)))+(63/200)*((polylog(2, -23/18))*(sqrt(689)))+(63/200)*((re(polylog(2, 391/371 - 460*I/371)))*(sqrt(689)))+(63/400)*((log(1219)**2)*(sqrt(689)))+(-5089/22048)*((log(41))*(sqrt(689)))+(659440543/2695701476)*((log(13))*(sqrt(689)))+(3761/6890)*((atan(9/7))*(sqrt(689)))+(160410141/291584800)*((log(23))*(sqrt(689)))+(-63/100)*((log(23))*(log(3))*(sqrt(689)))+(-63/400)*((log(23))*(log(53))*(sqrt(689)))+(-63/400)*((log(23))*(log(2597))*(sqrt(689)))+(-63/400)*((log(23))*(log(275600))*(sqrt(689)))+(63/200)*((log(10))*(log(23))*(sqrt(689)))+(63/400)*((log(23))*(log(5200))*(sqrt(689)))+(-1446/689)*((atan(19/9))*(sqrt(689)))+(80/689)*((log(34))*(sqrt(689)))+(-538939701/1019168800)*((log(43))*(sqrt(689)))+(-3761/6890)*((atan(22/7))*(sqrt(689)))+(-3599/8480)*((log(61))*(sqrt(689)))+(-63/200)*((polylog(2, -43/18))*(sqrt(689)))+(-63/200)*((re(polylog(2, 731/371 - 860*I/371)))*(sqrt(689)))+(-63/400)*((log(2279)**2)*(sqrt(689)))+(-17021/6890)*((atan(18/43))*(sqrt(689)))+(758/689)*((atan(28/61))*(sqrt(689)))+(124/265)*((log(2279))*(sqrt(689)))+(347/1378)*((log(85))*(sqrt(689)))+(1446/689)*((atan(32/9))*(sqrt(689)))+(-63/200)*((log(10))*(log(43))*(sqrt(689)))+(-63/400)*((log(43))*(log(5200))*(sqrt(689)))+(63/100)*((log(3))*(log(43))*(sqrt(689)))+(63/400)*((log(43))*(log(53))*(sqrt(689)))+(63/400)*((log(2597))*(log(43))*(sqrt(689)))+(63/400)*((log(275600))*(log(43))*(sqrt(689)))+(2/27)*((polylog(2, -13/3))*(sqrt(82)))+(2/27)*((re(polylog(2, 13/4 + 117*I/4)))*(sqrt(82)))+(1/27)*((log(52)**2)*(sqrt(82)))+(5/24)*((log(6642))*(sqrt(82)))+(181/984)*((log(85))*(sqrt(82)))+(207/164)*((log(130))*(sqrt(82)))+(3373/492)*((atan(59/2))*(sqrt(82)))+(-2/9)*((log(13))*(log(2))*(sqrt(82)))+(-1/27)*((log(13))*(log(6642))*(sqrt(82)))+(2/27)*((log(13))*(log(3))*(sqrt(82)))+(1/27)*((log(13))*(log(3321))*(sqrt(82)))+(-4/27)*((log(2))*(log(3))*(sqrt(82)))+(-2/27)*((log(2))*(log(3321))*(sqrt(82)))+(2/27)*((log(2))*(log(6642))*(sqrt(82)))+(-2/27)*((polylog(2, -4/3))*(sqrt(82)))+(-2/27)*((re(polylog(2, 1 + 9*I)))*(sqrt(82)))+(-13/7)*((polylog(2, -7/13))*(sqrt(410)))+(-13/7)*((re(polylog(2, 19/10 + 7*I/10)))*(sqrt(410)))+(-13/14)*((log(70)**2)*(sqrt(410)))+(179/164)*((log(130))*(sqrt(410)))+(193/82)*((atan(71/17))*(sqrt(410)))+(-276744/70805)*((log(119))*(sqrt(410)))+(-13/7)*((log(13)**2)*(sqrt(410)))+(13/7)*((polylog(2, -7/17))*(sqrt(410)))+(13/7)*((re(polylog(2, 247/170 + 91*I/170)))*(sqrt(410)))+(13/14)*((log(17)**2)*(sqrt(410)))+(13/14)*((log(910)**2)*(sqrt(410)))+(-491/1640)*((log(11849))*(sqrt(410)))+(10008/10115)*((log(910))*(sqrt(410)))+(204683/473960)*((log(1421))*(sqrt(410)))+(276744/70805)*((log(312))*(sqrt(410)))+(-13/7)*((log(17))*(log(7))*(sqrt(410)))+(-13/7)*((log(10))*(log(13))*(sqrt(410)))+(-13/7)*((log(17))*(log(910))*(sqrt(410)))+(13/7)*((log(13))*(log(7))*(sqrt(410)))+(13/7)*((log(10))*(log(17))*(sqrt(410)))+(13/7)*((log(13))*(log(17))*(sqrt(410)))+(-7848/59245)*((log(16704))*(sqrt(410)))+(-735/23698)*((log(1421))*(sqrt(1189)))+(-465/1394)*((log(11849))*(sqrt(1189)))+(4320/11849)*((log(16704))*(sqrt(1189)))+(-472/1189)*((atan(11/24))*(sqrt(1189)))+(7/82)*((atan(19/7))*(sqrt(533)))+(41/2)*((log(41)))+(-6/43)*((sqrt(2173)))+(-1173357/8035754)*((log(41))*(sqrt(2173)))+(-33489/97997)*((log(61))*(sqrt(2173)))+(-79/53)*((atan(18/43))*(sqrt(2173)))+(-2805/2173)*((atan(59/2))*(sqrt(2173)))+(887/2173)*((log(85))*(sqrt(2173)))+(711/2279)*((log(43))*(sqrt(2173)))+(-324/2173)*((log(2))*(sqrt(2173)))+(61/53)*((atan(5/9))*(sqrt(2173)))+(2916/97997)*((log(18))*(sqrt(2173)))+(2805/2173)*((atan(9))*(sqrt(2173)))+(-33/40)*((log(850))*(sqrt(34)))+(18/25)*((polylog(2, -4/3))*(sqrt(34)))+(18/25)*((re(polylog(2, 1 - 5*I/3)))*(sqrt(34)))+(152/85)*((atan(5/3))*(sqrt(34)))+(18/25)*((log(2))*(log(3))*(sqrt(34)))+(-18/25)*((log(2))*(log(72))*(sqrt(34)))+(-18/25)*((log(2))*(log(850))*(sqrt(34)))+(18/25)*((log(2))*(log(425))*(sqrt(34)))+(36/25)*((log(2))*(log(5))*(sqrt(34)))+(-36/25)*((log(6)**2)*(sqrt(34)))+(-36/25)*((log(12))*(sqrt(34)))+(-18/25)*((polylog(2, -3))*(sqrt(34)))+(-18/25)*((re(polylog(2, 9/4 - 15*I/4)))*(sqrt(34)))+(33/10)*((log(6))*(sqrt(34)))+(99/68)*((log(90))*(sqrt(34)))+(-18/25)*((log(3))*(log(425))*(sqrt(34)))+(18/25)*((log(3))*(log(72))*(sqrt(34)))+(18/25)*((log(3))*(log(850))*(sqrt(34)))+(259/220)*((log(11))*(sqrt(170)))+(253/340)*((atan(22/3))*(sqrt(170)))+(1183/2420)*((log(13))*(sqrt(170)))+(-259/440)*((log(17))*(sqrt(170)))+(-1008/605)*((log(24))*(sqrt(170)))+(-253/340)*((atan(13))*(sqrt(170)))+(387/340)*((log(90))*(sqrt(170)))+(17/2)*((log(17)))+(-3)*((sqrt(442)))+(1/68)*((log(26))*(sqrt(442)))+(1/221)*((log(17))*(sqrt(442)))+(1449/884)*((atan(1/21))*(sqrt(442)))+(735/884)*((atan(16/21))*(sqrt(442)))+(841/884)*((log(41))*(sqrt(442)))+(21/104)*((pi)*(sqrt(442)))+(-3)*((sqrt(901)))+(155/901)*((log(41))*(sqrt(901)))+(1191/1802)*((atan(16/21))*(sqrt(901)))+(-1671/1802)*((atan(5/3))*(sqrt(901)))+(12/901)*((log(2))*(sqrt(901)))+(543/1802)*((atan(17/33))*(sqrt(901)))+(355/901)*((log(26))*(sqrt(901)))+(1191/1802)*((atan(1/21))*(sqrt(901)))+(543/1802)*((atan(12/11))*(sqrt(901)))+(1671/1802)*((atan(9/2))*(sqrt(901)))+(387/901)*((log(45))*(sqrt(901)))+(-99/8)*((log(2)**2)*(sqrt(13)))+(-9/100)*((log(52))*(sqrt(13)))+(99/8)*((polylog(2, -3))*(sqrt(13)))+(99/8)*((re(polylog(2, 9/11 + 6*I/11)))*(sqrt(13)))+(333/52)*((atan(3/11))*(sqrt(13)))+(-99/8)*((log(2))*(log(208))*(sqrt(13)))+(-99/8)*((log(3))*(log(33))*(sqrt(13)))+(-99/8)*((log(3))*(log(52))*(sqrt(13)))+(297/8)*((log(2))*(log(3))*(sqrt(13)))+(99/8)*((log(208))*(log(3))*(sqrt(13)))+(297/16)*((log(2))*(log(33))*(sqrt(13)))+(99/8)*((log(2))*(log(52))*(sqrt(13)))+(-10791/2600)*((log(650))*(sqrt(13)))+(-3267/208)*((log(33))*(sqrt(13)))+(-1152/325)*((log(1152))*(sqrt(13)))+(-99/8)*((polylog(2, -11/5))*(sqrt(13)))+(-99/8)*((re(polylog(2, 3/5 + 2*I/5)))*(sqrt(13)))+(-99/16)*((log(5)**2)*(sqrt(13)))+(99/16)*((log(33)**2)*(sqrt(13)))+(558/25)*((log(12))*(sqrt(13)))+(1152/325)*((log(325))*(sqrt(13)))+(387/16)*((log(20))*(sqrt(13)))+(-99/8)*((log(20))*(log(3))*(sqrt(13)))+(-99/8)*((log(20))*(log(33))*(sqrt(13)))+(-99/16)*((log(20))*(log(52))*(sqrt(13)))+(-99/16)*((log(208))*(log(33))*(sqrt(13)))+(99/8)*((log(33))*(log(5))*(sqrt(13)))+(99/16)*((log(2))*(log(20))*(sqrt(13)))+(99/16)*((log(20))*(log(208))*(sqrt(13)))+(99/16)*((log(33))*(log(52))*(sqrt(13)))+(-293223/375440)*((log(7497))*(sqrt(65)))+(-10240/4693)*((log(4693))*(sqrt(65)))+(-2275/1444)*((log(65))*(sqrt(65)))+(-2191/320)*((log(152))*(sqrt(65)))+(-2842/1805)*((log(1365))*(sqrt(65)))+(-273/32)*((polylog(2, -11/13))*(sqrt(65)))+(-273/32)*((re(polylog(2, 11/15 - 44*I/105)))*(sqrt(65)))+(-273/64)*((log(55)**2)*(sqrt(65)))+(-261/130)*((log(45))*(sqrt(65)))+(252/65)*((atan(1/8))*(sqrt(65)))+(273/32)*((polylog(2, -21/19))*(sqrt(65)))+(273/32)*((re(polylog(2, 91/95 - 52*I/95)))*(sqrt(65)))+(273/64)*((log(19)**2)*(sqrt(65)))+(273/64)*((log(1365)**2)*(sqrt(65)))+(293223/375440)*((log(9386))*(sqrt(65)))+(-819/32)*((log(11))*(log(2))*(sqrt(65)))+(-819/32)*((log(152))*(log(2))*(sqrt(65)))+(-855/32)*((log(10))*(log(2))*(sqrt(65)))+(-819/64)*((log(2))*(log(2205))*(sqrt(65)))+(-273/32)*((log(1365))*(log(19))*(sqrt(65)))+(-273/64)*((log(10))*(log(273))*(sqrt(65)))+(-273/64)*((log(11))*(log(832))*(sqrt(65)))+(-273/64)*((log(152))*(log(832))*(sqrt(65)))+(-273/64)*((log(2205))*(log(273))*(sqrt(65)))+(273/32)*((log(11))*(log(13))*(sqrt(65)))+(273/32)*((log(13))*(log(152))*(sqrt(65)))+(273/64)*((log(10))*(log(11))*(sqrt(65)))+(273/64)*((log(10))*(log(152))*(sqrt(65)))+(273/64)*((log(11))*(log(2205))*(sqrt(65)))+(273/64)*((log(11))*(log(4160))*(sqrt(65)))+(273/64)*((log(152))*(log(2205))*(sqrt(65)))+(273/64)*((log(152))*(log(4160))*(sqrt(65)))+(273/64)*((log(273))*(log(832))*(sqrt(65)))+(855/32)*((log(2))*(log(832))*(sqrt(65)))+(-4608/1625)*((log(325))*(sqrt(65)))+(2511/520)*((atan(1/5))*(sqrt(65)))+(4608/1625)*((log(1152))*(sqrt(65)))+(10240/4693)*((log(13600))*(sqrt(65)))+(-54153/13000)*((log(33))*(sqrt(65)))+(-2889/250)*((log(18))*(sqrt(65)))+(-891/64)*((log(40))*(sqrt(65)))+(-297/32)*((polylog(2, -23/9))*(sqrt(65)))+(-297/32)*((re(polylog(2, 161/165 - 92*I/165)))*(sqrt(65)))+(-297/64)*((log(115)**2)*(sqrt(65)))+(31/20)*((log(115))*(sqrt(65)))+(297/32)*((polylog(2, -11/5))*(sqrt(65)))+(297/32)*((re(polylog(2, 21/25 - 12*I/25)))*(sqrt(65)))+(297/64)*((log(99)**2)*(sqrt(65)))+(54153/26000)*((log(650))*(sqrt(65)))+(106623/8000)*((log(99))*(sqrt(65)))+(-891/16)*((log(2))*(log(3))*(sqrt(65)))+(-891/32)*((log(2))*(log(23))*(sqrt(65)))+(-891/32)*((log(2))*(log(40))*(sqrt(65)))+(-891/64)*((log(2))*(log(5445))*(sqrt(65)))+(-297/16)*((log(3))*(log(99))*(sqrt(65)))+(-297/64)*((log(10))*(log(99))*(sqrt(65)))+(-297/64)*((log(23))*(log(832))*(sqrt(65)))+(-297/64)*((log(40))*(log(832))*(sqrt(65)))+(-297/64)*((log(4160))*(log(99))*(sqrt(65)))+(-297/64)*((log(5445))*(log(99))*(sqrt(65)))+(297/16)*((log(23))*(log(3))*(sqrt(65)))+(297/16)*((log(3))*(log(40))*(sqrt(65)))+(297/64)*((log(10))*(log(23))*(sqrt(65)))+(297/64)*((log(10))*(log(40))*(sqrt(65)))+(297/64)*((log(23))*(log(4160))*(sqrt(65)))+(297/64)*((log(23))*(log(5445))*(sqrt(65)))+(297/64)*((log(40))*(log(4160))*(sqrt(65)))+(297/64)*((log(40))*(log(5445))*(sqrt(65)))+(297/64)*((log(832))*(log(99))*(sqrt(65)))+(891/32)*((log(2))*(log(99))*(sqrt(65)))+(-5340920/7631901)*((log(513))*(sqrt(754)))+(-360185/1088776)*((log(9386))*(sqrt(754)))+(-81800/136097)*((log(13600))*(sqrt(754)))+(-76088/282663)*((log(7917))*(sqrt(754)))+(-9739/13572)*((atan(9/19))*(sqrt(754)))+(-91/243)*((polylog(2, -21/19))*(sqrt(754)))+(-91/243)*((re(polylog(2, 65/551 - 351*I/551)))*(sqrt(754)))+(-91/486)*((log(19)**2)*(sqrt(754)))+(-91/486)*((log(7917)**2)*(sqrt(754)))+(73/162)*((log(171))*(sqrt(754)))+(81800/136097)*((log(4693))*(sqrt(754)))+(360185/1088776)*((log(7497))*(sqrt(754)))+(5340920/7631901)*((log(520))*(sqrt(754)))+(-91/243)*((log(13))*(log(171))*(sqrt(754)))+(-91/486)*((log(171))*(log(29))*(sqrt(754)))+(-91/486)*((log(2106))*(log(91))*(sqrt(754)))+(-91/486)*((log(1421))*(log(171))*(sqrt(754)))+(-91/486)*((log(171))*(log(549666))*(sqrt(754)))+(91/81)*((log(171))*(log(3))*(sqrt(754)))+(91/243)*((log(13))*(log(91))*(sqrt(754)))+(91/243)*((log(19))*(log(7917))*(sqrt(754)))+(91/486)*((log(29))*(log(91))*(sqrt(754)))+(91/486)*((log(1421))*(log(91))*(sqrt(754)))+(91/486)*((log(171))*(log(2106))*(sqrt(754)))+(-43129/42282)*((log(43))*(sqrt(754)))+(-39977/81432)*((log(41))*(sqrt(754)))+(-1455/1508)*((log(13))*(sqrt(754)))+(-121/468)*((atan(25/21))*(sqrt(754)))+(73/162)*((log(10))*(sqrt(754)))+(91/243)*((polylog(2, -30/13))*(sqrt(754)))+(91/243)*((re(polylog(2, 50/203 - 270*I/203)))*(sqrt(754)))+(91/486)*((log(870)**2)*(sqrt(754)))+(368/377)*((atan(17/20))*(sqrt(754)))+(923/1566)*((log(870))*(sqrt(754)))+(1455/1508)*((log(53))*(sqrt(754)))+(-91/243)*((log(2106))*(log(3))*(sqrt(754)))+(-91/243)*((log(10))*(log(13))*(sqrt(754)))+(-91/486)*((log(10))*(log(29))*(sqrt(754)))+(-91/486)*((log(10))*(log(1421))*(sqrt(754)))+(-91/486)*((log(10))*(log(549666))*(sqrt(754)))+(91/81)*((log(10))*(log(3))*(sqrt(754)))+(91/243)*((log(29))*(log(3))*(sqrt(754)))+(91/243)*((log(1421))*(log(3))*(sqrt(754)))+(91/486)*((log(10))*(log(2106))*(sqrt(754)))+(182/243)*((log(13))*(log(3))*(sqrt(754)))+(1/68)*((log(442))*(sqrt(442)))+(21/52)*((atan(25/21))*(sqrt(442)))+(13)*((log(26)))+(-3)*((sqrt(1378)))+(17/104)*((log(53))*(sqrt(1378)))+(-17/5512)*((log(26))*(sqrt(1378)))+(1089/689)*((atan(17/33))*(sqrt(1378)))+(660/689)*((atan(3/11))*(sqrt(1378)))+(1413/2756)*((log(45))*(sqrt(1378)))+(33/212)*((pi)*(sqrt(1378)))+(-41/460)*((log(23))*(sqrt(530)))+(531099/560740)*((log(2))*(sqrt(530)))+(-13/32)*((polylog(2, -30/13))*(sqrt(1537)))+(-13/32)*((re(polylog(2, 155/87 + 40*I/29)))*(sqrt(1537)))+(-13/64)*((log(870)**2)*(sqrt(1537)))+(1867/1537)*((atan(73/17))*(sqrt(1537)))+(-13/32)*((log(2))*(log(29))*(sqrt(1537)))+(-13/32)*((log(2))*(log(261))*(sqrt(1537)))+(-13/32)*((log(24))*(log(5))*(sqrt(1537)))+(-13/64)*((log(5))*(log(848))*(sqrt(1537)))+(13/32)*((log(2))*(log(848))*(sqrt(1537)))+(13/32)*((log(13))*(log(5))*(sqrt(1537)))+(13/64)*((log(29))*(log(5))*(sqrt(1537)))+(13/64)*((log(261))*(log(5))*(sqrt(1537)))+(-3991637/17672832)*((log(533))*(sqrt(1537)))+(-709575/6504584)*((log(3240))*(sqrt(1537)))+(-599/2784)*((log(39))*(sqrt(1537)))+(13/32)*((polylog(2, -18/23))*(sqrt(1537)))+(13/32)*((re(polylog(2, 403/667 + 312*I/667)))*(sqrt(1537)))+(13/64)*((log(23)**2)*(sqrt(1537)))+(13/64)*((log(6786)**2)*(sqrt(1537)))+(599/2784)*((log(92))*(sqrt(1537)))+(-489/12296)*((log(28037))*(sqrt(1537)))+(220115/368184)*((log(6786))*(sqrt(1537)))+(3991637/17672832)*((log(552))*(sqrt(1537)))+(-13/32)*((log(13))*(log(39))*(sqrt(1537)))+(-13/32)*((log(23))*(log(6786))*(sqrt(1537)))+(-13/32)*((log(24))*(log(92))*(sqrt(1537)))+(-13/64)*((log(29))*(log(39))*(sqrt(1537)))+(-13/64)*((log(261))*(log(39))*(sqrt(1537)))+(-13/64)*((log(39))*(log(885312))*(sqrt(1537)))+(-13/64)*((log(848))*(log(92))*(sqrt(1537)))+(13/32)*((log(13))*(log(92))*(sqrt(1537)))+(13/32)*((log(24))*(log(39))*(sqrt(1537)))+(13/64)*((log(29))*(log(92))*(sqrt(1537)))+(13/64)*((log(39))*(log(848))*(sqrt(1537)))+(13/64)*((log(261))*(log(92))*(sqrt(1537)))+(13/64)*((log(885312))*(log(92))*(sqrt(1537)))+(121032/813073)*((log(16810))*(sqrt(1537)))+(-1867/1537)*((atan(20/17))*(sqrt(1537)))+(-337799/1100320)*((log(460))*(sqrt(689)))+(-63878/364481)*((log(16810))*(sqrt(689)))+(-2712087/127155730)*((log(1638))*(sqrt(689)))+(-63/200)*((polylog(2, -18/23))*(sqrt(689)))+(-63/200)*((re(polylog(2, 119/299 + 140*I/299)))*(sqrt(689)))+(-63/400)*((log(23)**2)*(sqrt(689)))+(27/2600)*((log(230))*(sqrt(689)))+(643/13780)*((log(28037))*(sqrt(689)))+(3761/6890)*((atan(1/23))*(sqrt(689)))+(337799/1100320)*((log(287))*(sqrt(689)))+(937413/7289620)*((log(3240))*(sqrt(689)))+(-63/200)*((log(230))*(log(7))*(sqrt(689)))+(-63/400)*((log(13))*(log(230))*(sqrt(689)))+(-63/400)*((log(1053))*(log(230))*(sqrt(689)))+(-63/400)*((log(230))*(log(275600))*(sqrt(689)))+(63/200)*((log(20))*(log(230))*(sqrt(689)))+(63/200)*((log(1638))*(log(23))*(sqrt(689)))+(63/400)*((log(230))*(log(5300))*(sqrt(689)))+(1098671/3845920)*((log(860))*(sqrt(689)))+(2581/13780)*((log(97997))*(sqrt(689)))+(63/400)*((log(43)**2)*(sqrt(689)))+(-1098671/3845920)*((log(427))*(sqrt(689)))+(-115569/979970)*((log(13284))*(sqrt(689)))+(-27/2600)*((log(430))*(sqrt(689)))+(63/200)*((polylog(2, -18/43))*(sqrt(689)))+(63/200)*((re(polylog(2, 119/559 + 140*I/559)))*(sqrt(689)))+(-63/200)*((log(20))*(log(430))*(sqrt(689)))+(-63/200)*((log(1638))*(log(43))*(sqrt(689)))+(-63/400)*((log(430))*(log(5300))*(sqrt(689)))+(63/200)*((log(430))*(log(7))*(sqrt(689)))+(63/400)*((log(13))*(log(430))*(sqrt(689)))+(63/400)*((log(1053))*(log(430))*(sqrt(689)))+(63/400)*((log(275600))*(log(430))*(sqrt(689)))+(-353495/5095844)*((log(152561))*(sqrt(689)))+(568/689)*((atan(11/41))*(sqrt(689)))+(-756/75809)*((log(2173))*(sqrt(2173)))+(-33489/195994)*((log(152561))*(sqrt(2173)))+(711/4558)*((log(97997))*(sqrt(2173)))+(1458/97997)*((log(13284))*(sqrt(2173)))+(-1173357/8035754)*((log(53))*(sqrt(2173)))+(18/53)*((atan(28/61))*(sqrt(2173)))+(1191/1802)*((atan(43/18))*(sqrt(901)))+(1191/1802)*((atan(5/9))*(sqrt(901)))+(17/104)*((log(1378))*(sqrt(1378)))+(33/106)*((atan(12/11))*(sqrt(1378)))+(53/2)*((log(53)))+(7/4)*((log(26))*(sqrt(2)))+(-3249/3712)*((log(19))*(sqrt(145)))+(24/145)*((atan(4/7))*(sqrt(145)))+(207/464)*((log(5))*(sqrt(145)))+(-621/232)*((log(2))*(sqrt(145)))+(19683/3712)*((log(3))*(sqrt(145)))+(-24/145)*((atan(9/7))*(sqrt(145)))+(5/2)*((log(5))))
````

**Exact quotient identity:** the string in Section 2.2 is literally `'(' + N_compact + ')/(' + D_compact + ')'` (verified by byte comparison, length `1 + 40524 + 3 + 2500 + 1 = 43029`).

---

## Appendix B. Verbatim `proof_body.txt` and Byte-Exact Reconstruction of `submission.txt`

### B.1 Complete Verbatim `proof_body.txt` (32,892 Bytes)

`proof_body.txt` is the exact concise proof body embedded in `submission.txt` (Sections 1–6: geometry and arc-length reduction, same-edge pairs, exact visibility decomposition including critical `u` set formulas, exact per-cell integration, exact summation `N/D`, and explicitly separated verification checks). Exact byte count **32,892 bytes** (32,877 Unicode characters because of non-ASCII characters such as `ö` in `Möbius`), SHA-256 **`ce1a96bcef6d098327895473507756a5287df90baef433dd895bd9ab190d3bbf`**. Unlike `answer_compact_v1.txt`, `proof_body.txt` **ends with a newline byte** (`...final answer.\n`). The exact-byte-count block below preserves it byte-for-byte (so two consecutive newlines appear between the last text line and the closing fence: the file's own trailing newline plus the fence separator newline).

````file=proof_body.txt sha256=ce1a96bcef6d098327895473507756a5287df90baef433dd895bd9ab190d3bbf bytes=32892
We compute the exact value of E[ln|PQ| | A] for the given 9-gon. The proof is exact throughout: exact rational/algebraic geometry for the event A, exact integration using rational partial fractions and elementary/dilogarithm primitives, and exact summation. Numerical quadrature and Monte Carlo checks are listed separately in a final verification section and are not used to derive the value.

1. GEOMETRY OF THE POLYGON AND ARC-LENGTH REDUCTION

Let V_0,...,V_8 be the vertices in counterclockwise order:
  V_0=(8,0), V_1=(10,2), V_2=(9,5), V_3=(4,7), V_4=(1,9),
  V_5=(5,4), V_6=(1,5), V_7=(0,0), V_8=(7,2),
and set V_9 = V_0. Edge e_i joins V_i to V_{i+1}; its direction vector W_i = V_{i+1} - V_i and squared length L2_i = |W_i|^2 are:
  i=0: W_0=(2,2),    L2_0=8
  i=1: W_1=(-1,3),   L2_1=10
  i=2: W_2=(-5,2),   L2_2=29
  i=3: W_3=(-3,2),   L2_3=13
  i=4: W_4=(4,-5),   L2_4=41
  i=5: W_5=(-4,1),   L2_5=17
  i=6: W_6=(-1,-5),  L2_6=26
  i=7: W_7=(7,2),    L2_7=53
  i=8: W_8=(1,-2),   L2_8=5.

Exact integer checks confirm:
- Shoelace twice-area = 84, so area(P) = 42 > 0 and the vertex order is counterclockwise.
- The closed polygonal curve is simple: non-adjacent closed edges have no intersection or touching points, so mathcal P is a well-defined closed simply connected polygonal region bounded by these 9 edges.
- Cross products cross(W_{i-1}, W_i) equal 6, 8, 13, -4, 7, -16, 21, 33, -16 for i=0,...,8. Hence no consecutive edges are collinear, and the reflex vertices are (4,7), (5,4), (7,2).
- No two edge lines are parallel-and-coincident (in fact no two distinct edge lines coincide), and no vertex lies on a non-adjacent edge's line.

Each edge length is ell_i = sqrt(L2_i), so the perimeter is
  L = sum_{i=0}^8 ell_i = 2*sqrt(2) + sqrt(5) + sqrt(10) + sqrt(13) + sqrt(17) + sqrt(26) + sqrt(29) + sqrt(41) + sqrt(53).

Parametrize edge e_i by unit parameter u in [0,1] via arc-length scaling:
  P_i(u) = V_i + u W_i,   Q_j(v) = V_j + v W_j,
so ds_P on e_i is ell_i du and ds_Q on e_j is ell_j dv. Since P and Q are independent and uniform with respect to arc length on partial P (of total length L), their joint law is (ds_P ds_Q)/L^2 on partial P x partial P. Pairs (P,Q) lying on two edges simultaneously (i.e. at shared vertices) form a set of measure zero for ds_P ds_Q and for the area measure on [0,1]^2, so they may be ignored.

Define for each ordered pair of edge indices (i,j) in {0,...,8}^2 the visibility indicator
  chi_{ij}(u,v) = 1 if the closed segment [P_i(u), Q_j(v)] is contained in mathcal P, and 0 otherwise,
and the unnormalized integrals
  I0_{ij} = integral_{u=0}^1 integral_{v=0}^1 chi_{ij}(u,v) du dv,
  I1_{ij} = integral_{u=0}^1 integral_{v=0}^1 chi_{ij}(u,v) ln|P_i(u) - Q_j(v)| du dv.
Because P(A) = D/L^2 with D = sum_{i,j} ell_i ell_j I0_{ij}, and E[ln|PQ| * 1_A] = N/L^2 with N = sum_{i,j} ell_i ell_j I1_{ij}, we obtain the exact identity
  E[ln|PQ| | A] = N / D.
All D and N integrals below are exact.

2. SAME-EDGE PAIRS (i = j)

For i = j, both points lie on edge e_i subset partial P subset mathcal P, and since mathcal P is a closed polygonal region containing its boundary, the whole segment [P_i(u), P_i(v)] lies in e_i and hence in A. Thus chi_{ii} = 1 on [0,1]^2 and
  I0_{ii} = 1.
Moreover |P_i(u) - P_i(v)| = ell_i |u - v|. Using
  integral_0^1 integral_0^1 ln|u - v| du dv = 2 * integral_0^1 (1 - t) ln t dt = 2*(-3/4) = -3/2,
we get the exact value
  I1_{ii} = ln(ell_i) - 3/2 = (1/2)*ln(L2_i) - 3/2.
These 9 diagonal contributions are inserted directly into D and N. Each contributes ell_i^2 = L2_i to D and ell_i^2*(ln ell_i - 3/2) to N.

3. EXACT VISIBILITY DECOMPOSITION FOR OFF-DIAGONAL PAIRS (i != j)

Fix i != j. We partition (u,v) in (0,1)^2 into finitely many explicit regions bounded by u = constant and by Möbius (fractional linear) curves on which P_i(u), a polygon vertex V_k, and Q_j(v) are collinear.

3.1 Collinearity curves. For each vertex index k in {0,...,8}, put R_0 = V_i - V_k and S_0 = V_j - V_k. The collinearity determinant det(P_i(u) - V_k, Q_j(v) - V_k) expands as
  det(R_0, S_0) + u det(W_i, S_0) + v det(R_0, W_j) + u*v det(W_i, W_j) = 0,
where det((x1,y1),(x2,y2)) = x1*y2 - x2*y1. Solving for v gives the curve
  phi_k(u) = (alpha_k u + beta_k) / (gamma_k u + delta_k),
with integer coefficients
  alpha_k = -det(W_i, S_0),  beta_k = -det(R_0, S_0),
  gamma_k = det(W_i, W_j),    delta_k = det(R_0, W_j).
Thus phi_k is a rational constant or a Möbius function of u, real-valued except at its pole u = -delta_k/gamma_k (when gamma_k != 0). Note v = phi_k(u) is equivalent to Q_j(v) lying on the line through P_i(u) and V_k, whenever the denominator gamma_k u + delta_k is nonzero.

3.2 Critical u set. Define the finite set U_{ij} of rational numbers in [0,1] consisting of 0, 1 and all rational solutions in (0,1) of the following linear equations in u:
 (a1) For every unordered pair {k,m} of distinct vertex indices with 0 <= k < m <= 8 and det(W_i, V_m - V_k) != 0, the linear equation
       det(P_i(u) - V_k, V_m - V_k) = 0,  i.e.  det(V_i - V_k, V_m - V_k) + u det(W_i, V_m - V_k) = 0,
     which gives u = -det(V_i - V_k, V_m - V_k)/det(W_i, V_m - V_k) in Q. These are the positions where P_i(u) lies on a line through two vertices of mathcal P not parallel to e_i. Taking {V_k, V_m} to be the two endpoints of any edge e_m also covers every position where P_i(u) lies on any edge line line(e_m).
 (a2) For each vertex V_k that lies on line(e_i) (so cross(W_i, V_k - V_i) = 0), the explicit position u = (W_i . (V_k - V_i))/L2_i where P_i(u) = V_k. This covers coincidences of P_i(u) with a vertex lying on a line parallel to e_i (in particular V_k itself when line(e_i) passes through V_k).
 (b) For each k with gamma_k != 0, the pole u = -delta_k/gamma_k of phi_k in (0,1).
 (c) For each k, the solutions in (0,1) of phi_k(u) = 0 (alpha_k u + beta_k = 0 when alpha_k != 0) and phi_k(u) = 1 ((alpha_k - gamma_k) u + (beta_k - delta_k) = 0 when alpha_k - gamma_k != 0).

Sort U_{ij} and write its consecutive points as u_a < u_b. On each open slab (u_a, u_b) we prove two structural properties:

(i) Non-crossing and fixed [0,1] membership of candidate curves {0, 1, phi_0, ..., phi_8}. Suppose two distinct candidate functions f != g in this list satisfy f(u*) = g(u*) for some u* in (u_a, u_b). If f = phi_a and g = phi_b are both Möbius/constant collinearity curves with common value v* = f(u*) = g(u*):
    - If P_i(u*) != Q_j(v*), then P_i(u*), V_a, Q_j(v*) are collinear and P_i(u*), V_b, Q_j(v*) are collinear, so the line through P_i(u*) and Q_j(v*) contains both V_a and V_b. Either V_a != V_b and P_i(u*) lies on the vertex-pair line V_a V_b, which by (a) forces u* in U_{ij}, contradiction; or V_a = V_b (so the two curves have identical collinearity equations), and then f and g are the same function, contradiction.
    - If P_i(u*) = Q_j(v*), then P_i(u*) lies on line(e_j) = line(V_j, V_{j+1}). Since j != i and no two edge lines coincide, line(e_j) is a line through two vertices V_j, V_{j+1}, so by (a) u* in U_{ij}, contradiction.
  If one of f, g is a constant 0 or 1, say g = 0 and f = phi_k, then phi_k(u*) = 0, directly contradicting (c) (and similarly for 1).
  Hence all candidate curves are defined (no poles in [u_a, u_b] interior; poles are endpoints of slabs), pairwise non-crossing on (u_a, u_b), and never cross v=0 or v=1 inside the slab. Evaluating them at the rational midpoint u_m = (u_a+u_b)/2 (and cross-checking curve identities at a second rational point u_{m2} = (2 u_a + u_b)/3) therefore gives a fixed strictly increasing sequence of distinct values on [0,1]:
    0 = c_0 < c_1 < ... < c_s = 1
  (dropping curves whose values lie outside [0,1]), and the sorted order of the c_t values is the same for every u in (u_a, u_b), with each phi_k that enters [0,1] at u_m staying in [0,1] throughout (u_a, u_b) because it cannot cross 0 or 1 inside the slab.

(ii) Constancy of visibility between consecutive curves. On an open rectangle R = (u_a, u_b) x (c_t, c_{t+1}) between two consecutive ordered bounds c_t and c_{t+1} (each either constant 0, constant 1, or equal to some phi_k on the whole slab), consider (u,v) varying in R:
  - Neither P_i(u) nor Q_j(v) is a polygon vertex: Q_j(v) is a vertex only at v in {0,1}, excluded; P_i(u) = V_k would imply P_i(u) lies on line(V_k, V_{k'}) for every k' != k, which is included in (a1) when not parallel to e_i, and when parallel the coincidence P_i(u)=V_k occurs at the single explicit rational u in (a2).
  - No vertex V_k lies on the line through P_i(u) and Q_j(v): since P_i(u) is not a vertex and u is not a pole of phi_k, det(P_i(u)-V_k, Q_j(v)-V_k) = 0 is equivalent to v = phi_k(u), excluded because phi_k(u) is either outside the open interval (c_t, c_{t+1}) or equals one of its boundary curves. In particular line(PQ) contains no edge of the polygon (an edge on line(PQ) would put its two endpoint vertices on line(PQ)).
  - P_i(u) != Q_j(v): otherwise P_i(u) would lie on line(e_j) = line(V_j, V_{j+1}), forcing u in U_{ij}.

  Now track intersections of the closed segment PQ = [P_i(u), Q_j(v)] with the 9 closed edge segments e_m. Since P and Q themselves belong to partial P subset mathcal P, PQ fails to be contained in mathcal P iff PQ contains a point strictly outside mathcal P, which happens iff between consecutive intersection parameters s of PQ with partial P (listed in (0,1) sorted order, plus 0 and 1) an open sub-segment has its midpoint outside mathcal P. Because no vertex lies on segment PQ, every intersection of PQ with partial P occurs at an interior point of some edge e_m (never at a vertex), and intersections with distinct closed edge segments cannot coincide (two adjacent closed edges meet only at their shared vertex, and non-adjacent closed edges are disjoint by simplicity). Therefore all intersection parameters s_e(u,v) in (0,1) vary continuously and locally smoothly in R and never merge with one another. A parameter s_e can enter or leave the interval [0,1] only when it equals 0 or 1 (i.e. P_i(u) lies on line(e_m), giving u in U_{ij}, or Q_j(v) lies on line(e_m)); for non-parallel lines s_e is a smooth rational function of (u,v) and passes to infinity (leaving [0,1] forever) only through s_e = 0 or s_e = 1, never jumping across [0,1]. Parallelism cross(P_i(u)-Q_j(v), W_m) = 0 does not create or destroy intersections inside (0,1) except via the endpoint conditions just described (or collinearity, which would put vertices on line(PQ)). Since visibility is locally constant everywhere in R and R is connected, chi_{ij}(u,v) is constant on R.

  Consequently, testing chi_{ij} at one rational interior point (u_m, (c_t+c_{t+1})/2) by an exact rational segment-in-polygon routine determines chi_{ij} on the entire open rectangle R. If chi_{ij} = 1 there, we record the open visibility cell bounded by 0 <= u_a < u < u_b <= 1 and L(u) <= v <= R(u), where L(u) and R(u) are the explicit constant or Möbius functions equal to c_t and c_{t+1} on the slab (preferring constant 0 for value 0 and constant 1 for value 1).

Exact rational segment-in-polygon test used for certification: given rational P and Q, compute all intersection parameters s in [0,1] of segment P + s(Q-P) with each edge segment (solving the 2x2 linear system in exact Fraction arithmetic when lines are non-parallel and 0 <= s <= 1, 0 <= r <= 1; for parallel collinear edges including endpoint projections in (0,1)), sort the unique values 0 = s_0 < s_1 < ... < s_p = 1, and test each midpoint s = (s_{r-1}+s_r)/2 for membership in the closed polygon using exact rational boundary membership plus ray-crossing parity. This is an exact decision procedure for closed segments whose interior intersections with edges are nondegenerate (and here also valid because for any P, Q the segment fails closed-polygon containment iff some open subinterval between consecutive edge-crossing parameters lies outside the polygon).

3.3 Result of the decomposition. There are exactly 389 open visibility cells in total across all 81 ordered edge pairs (including the 9 full-square diagonal cells; off-diagonal cells total 380). Cells with the same (u_a, u_b) and disjoint (L,R) intervals automatically handle disconnected visibility cross-sections in v. Their open interiors are pairwise disjoint and their union, together with the measure-zero bounding curves, equals {(u,v) in [0,1]^2 : PQ subset mathcal P} for every (i,j).

4. EXACT PER-CELL INTEGRATION

Fix an off-diagonal cell C = (u_a, u_b; L(u), R(u)) of pair (i,j). Its contributions to I0 and I1 are
  J0(C) = integral_{u_a}^{u_b} (R(u) - L(u)) du,
  J1(C) = integral_{u_a}^{u_b} integral_{L(u)}^{R(u)} ln|P_i(u) - Q_j(v)| dv du.

4.1 Exact J0. Each bound B(u) is either a rational constant c or a Möbius function (alpha u + beta)/(gamma u + delta) with integer coefficients and denominator nonvanishing on [u_a, u_b] (poles belong to U_{ij} and are slab endpoints; if a bound curve had a pole at an endpoint, its value at that endpoint is taken by limit, while on the open slab it is finite). Then J0 is a sum/difference of definite integrals of constants or linear fractional functions over Q, evaluated in closed form by
  integral (alpha u + beta)/(gamma u + delta) du = (alpha/gamma) u + ((beta*gamma - alpha*delta)/gamma^2) ln|gamma u + delta| + const (for gamma != 0).
No approximations are used.

4.2 Inner v-integration. Let b = L2_j = |W_j|^2, and define the rational linear functions
  m(u) = (W_j . (P_i(u) - V_j))/b = m_0 + m_1 u,   where m_0 = (W_j.(V_i-V_j))/b, m_1 = (W_j.W_i)/b,
  cr(u) = cross(W_j, P_i(u) - V_j) = cr_0 + cr_1 u, with cr_0 = cross(W_j, V_i - V_j), cr_1 = cross(W_j, W_i).
Decomposing P_i(u) - V_j into components along and perpendicular to W_j gives the exact Pythagorean/Lagrange identity
  |P_i(u) - Q_j(v)|^2 = b (v - m(u))^2 + cr(u)^2 / b =: Delta(u, v).
Indeed Q_j(v) - V_j = v W_j, so P_i(u) - Q_j(v) = (P_i(u) - V_j - m(u) W_j) - (v - m(u)) W_j, the first bracket is orthogonal to W_j, and its squared norm is |d|^2 - (d.W_j)^2/b = cross(W_j, d)^2 / b with d = P_i(u) - V_j.

For cr(u) != 0, the antiderivative with respect to v of (1/2) ln(Delta(u,v)) = ln|P_i(u)-Q_j(v)| is
  Phi(u, v) = (w/2) ln(b w^2 + cr(u)^2/b) - w + (cr(u)/b) atan(b w / cr(u)),   w = v - m(u).
Direct symbolic differentiation gives dPhi/dv = ln|P_i(u) - Q_j(v)| identically (verified in SymPy with residual exactly 0). Hence on any u-interval where cr(u) != 0,
  integral_{L(u)}^{R(u)} ln|P_i(u)-Q_j(v)| dv = Phi(u, R(u)) - Phi(u, L(u)).
We split the outer integration interval [u_a, u_b] at the root u_cr = -cr_0/cr_1 of cr(u) whenever u_cr lies strictly inside (u_a, u_b). This yields finitely many subintervals [a, bb] on whose open interiors cr(u) has constant nonzero sign sigma in {+1, -1}.

4.3 Outer u-integration by exact partial fractions and dilogarithm primitives. Fix a subinterval [a_int, b_int] on whose open interior (a_int, b_int) we have cr(u) != 0, and let B(u) be either the upper bound R(u) or the lower bound L(u). Write
  w(u) = B(u) - m(u) = Nm(u)/d_w(u)
in reduced form with rational-coefficient polynomials Nm and d_w, each of degree at most 1 (d_w(u) != 0 on the open interval (a_int, b_int) since poles of B are poles of phi_k and belong to U_{ij}, hence do not lie in (u_a, u_b); a pole at a slab endpoint a or bb is outside the open interval (a_int, b_int) and is handled by one-sided limits in Section 4.4). Put
  eta(u) = cr(u)^2 / b^2,
  sigma = sign(cr((a_int + b_int)/2)) in {+1, -1},
  H(u) = sigma * cr(u) / b = |cr(u)| / b   for u in (a_int, b_int),
  Dm(u) = d_w(u) * H(u),
  M(u) = Nm(u) / Dm(u) = w(u)/H(u) = b*w(u)/|cr(u)|,
  P4(u) = Nm(u)^2 + eta(u) d_w(u)^2 = Dm(u)^2 + Nm(u)^2.
Since H(u)*atan(M(u)) = (|cr|/b)*atan(b*w/|cr|) = (cr/b)*atan(b*w/cr) (by oddness of atan) and b*w^2 + cr^2/b = b*P4/d_w^2, the inner primitive from Section 4.2 decomposes exactly as
  Phi(u, B(u)) = ((1/2) ln b - 1)*w(u) + (1/2)*w(u)*ln(P4(u)) - w(u)*ln|d_w(u)| + H(u)*atan(M(u)).
(The identity Dm^2 + Nm^2 = P4 is asserted symbolically over Q[u] for every subinterval in the code.) Here P4 is a polynomial of degree at most 4 with rational coefficients and positive leading coefficient lc_P.

On (a_int, b_int), P4(u) never vanishes: a root of P4 would force both Nm(u) = 0 and cr(u) = 0 (as eta = cr^2/b^2 >= 0 and P4 is a sum of two nonnegative terms when Nm and d_w are real), which means w(u) = 0 and cr(u) = 0. Since cr(u) = cross(W_j, P_i(u) - V_j) = 0 says P_i(u) lies on line(e_j), and w(u) = B(u) - m(u) = 0 then says Q_j(B(u)) is the orthogonal projection of P_i(u) onto line(e_j), both conditions together imply P_i(u) = Q_j(B(u)), so P_i(u) lies on line(e_j). But u is inside an open visibility slab avoiding all edge-line intersections, so P_i(u) cannot lie on line(e_j). Hence P4 > 0 on (a_int, b_int).

Factor P4 over QQ[u] uniquely as
  P4(u) = lc_P * prod_m Q_m(u)^{e_m},
where lc_P is its positive rational leading constant and each Q_m is a monic irreducible polynomial over Q. In every cell and subinterval arising in this polygon, every Q_m has degree 1 or 2 (the code asserts deg Q_m in {1,2} and raises an error otherwise; it also verifies symbolically that lc_P * prod Q_m^{e_m} - P4 = 0). Each Q_m has constant sign s_{Q_m} in {+1, -1} on the open interval, and on (a_int, b_int)
  ln(P4(u)) = ln(lc_P) + sum_m e_m * ln(s_{Q_m} Q_m(u))
is an exact identity of real logarithms of strictly positive functions.

Every rational function R_rat(u) occurring below is integrated exactly over QQ[u] by a routine primitive_rat_on_interval that:
- divides numerator by denominator in Q[u];
- factors the denominator over QQ[u] into monic irreducible factors Q of degree 1 or 2 and verifies the factorization identity symbolically;
- computes partial fractions with polynomial numerators Nu of degree < deg Q over multiplicities Q^k and verifies the resulting polynomial identity Nu_sum - remainder = 0 symbolically;
- integrates each linear factor term c/(u-r)^k as logarithms (using ln(s_Q*Q) on the interval) or rational functions, and each quadratic factor term (a u + b)/Q^k by completing the square (substituting s = u + p/2, c0 = q - p^2/4) using standard reduction formulas: for c0 > 0 these give rational terms and atan(s/sqrt(c0)); for c0 < 0 they give rational terms and log of a real linear fractional expression (log(s_Q2 * (s - sqrt(-c0))/(s + sqrt(-c0)))) with fixed constant sign on the subinterval (verified at its midpoint). The polynomial part is integrated directly. All denominators Q are nonzero on the open subinterval because any root of Q is a root of the original denominator (a pole of w, M, or d_w) which is excluded from (a_int, b_int).

We now integrate the four terms of Phi(u, B(u)) separately to obtain an explicit antiderivative (no endpoint substitution yet):

(A) ((1/2) ln b - 1)*w(u): multiply the exact rational primitive of w(u) = Nm(u)/d_w(u) by the constant ((1/2) ln b - 1).

(B1) (1/2) w(u) ln(P4(u)): write w = q(u) + E_rem/d_w(u) by polynomial division, where q is a polynomial of degree <= 1 and E_rem is a rational constant (E_rem term omitted if d_w is constant).
  * For q(u) ln(P4(u)), let Qq_int(u) be a polynomial antiderivative of q(u). Integration by parts gives the antiderivative
      Qq_int(u) ln(P4(u)) - primitive_rat( Qq_int(u) * P4'(u)/P4(u) ),
    where P4'/P4 = sum_m e_m Q_m'/Q_m, so Qq_int * P4'/P4 is a rational function. (Equivalently, in the code this is expanded factor-by-factor as Qq_int * ln(lc_P) + sum_m e_m [ Qq_int ln(s_{Q_m} Q_m) - primitive_rat(Qq_int * Q_m'/Q_m) ], which is identical on (a_int, b_int).)
  * For the remainder term (1/2) E_rem ln(P4(u)) / d_w(u): when d_w is constant polynomial division has remainder E_rem = 0 and this term is absent. Otherwise write d_w(u) = d_1 u + d_0 with d_1 != 0 and put u_p = -d_0/d_1 (a pole of w outside (a_int, b_int)), t = u - u_p, and decompose ln(P4) into ln(lc_P) plus e_m ln(s_{Q_m} Q_m). The constant part contributes E_rem*ln(lc_P)*ln|d_1 u + d_0|/(2 d_1). For each monic factor Q_m:
      - Degree 1: Q_m(u) = u - r, set a_r = r - u_p (u_p is outside the open interval (a_int, b_int), and r is a root of P4 hence also outside (a_int, b_int)). Define L_t(u) = ln(t) if t_mid > 0 and L_t(u) = ln(-t) if t_mid < 0 (where t_mid is the midpoint value of t; since u_p is outside the open interval (a_int, b_int), t never vanishes on (a_int, b_int) and L_t(u) = ln|t| on the whole subinterval). The code's exact primitive of ln(s_{Q_m} Q_m)/(d_1 u + d_0) is:
          if a_r = 0: prim_Q = (1/2) * L_t(u)^2,
          if a_r != 0: prim_Q = ln|a_r| * L_t(u) + F(t/a_r),
        where, with X_mid = t_mid/a_r,
          F(x) = -polylog(2, x)                      if X_mid <= 1,
          F(x) = polylog(2, 1/x) + (1/2)*(ln x)^2    if X_mid > 1.
        For X_mid > 1, since X(u) = t/a_r is real and continuous and X = 1 only at u = r (outside (a_int, b_int)), X(u) > 1 on the entire subinterval; hence x = t/a_r stays > 1, 1/x stays in (0,1), and ln x = ln|x| is the ordinary real log. Both branches satisfy the exact identity dF/dx = ln|1 - x|/x (for branch 1, d/dx[-Li_2(x)] = ln(1-x)/x = ln|1-x|/x on x < 1 since then 1-x > 0; for branch 2, d/dx[Li_2(1/x) + (1/2)ln(x)^2] = (ln x + ln(1 - 1/x))/x = ln(x - 1)/x = ln|1 - x|/x on x > 1). Moreover X(u) = t/a_r is nonzero on (a_int, b_int) because u_p != u there. Therefore on (a_int, b_int),
          d/du [ ln|a_r| * L_t(u) + F(t/a_r) ] = ln|a_r|/t + ln|1 - t/a_r|/t = ln( |a_r| * |1 - t/a_r| ) / t = ln|a_r - t| / t = ln|u - r| / t,
        since a_r - t = (r - u_p) - (u - u_p) = r - u. For a_r = 0, d/du[(1/2)L_t(u)^2] = L_t(u)/t = ln|u - r|/t directly. Multiplying by e_m (and dividing by d_1 from 1/(d_1 u + d_0) = 1/(d_1 t)) and summing over m, together with the ln(lc_P) part, gives the exact antiderivative of (1/2) E_rem ln(P4)/d_w on (a_int, b_int).
      - Degree 2 (monic irreducible over Q, discriminant disc = p^2 - 4q < 0): let rho = (-p + I*sqrt(-disc))/2 and conjugate root conj(rho), set a_r = rho - u_p (note Im(a_r) = sqrt(-disc)/2 != 0) and |a_r|^2 = re(a_r)^2 + im(a_r)^2 (which is a positive rational number because rho = -p/2 + I*sqrt(-disc)/2 has rational real part -p/2 and squared imaginary part -disc/4). A monic irreducible quadratic is positive everywhere, so s_{Q_m} = +1. The code's exact primitive of e_m ln(Q_m)/(d_1 u + d_0) is
          (e_m / d_1) * [ -2 * re(polylog(2, t/a_r)) + ln(|a_r|^2) * L_t(u) ].
        This is single-valued and real on the whole subinterval: for real t, the complex line z = t/a_r meets the real axis only at t = 0, where z = 0, so z = t/a_r never touches the principal Li_2 branch cut [1, oo). Its derivative is exact and elementary: since d/dz Li_2(z) = -ln(1-z)/z and t is real,
          d/dt [ -2 Re Li_2(t/a_r) ] = (2/t) Re[ ln(1 - t/a_r) ] = (2/t) ln|1 - t/a_r|
        (because Re(Log w) = ln|w| for every nonzero complex w, and Re commutes with d/dt for real t). Adding d/dt[ ln(|a_r|^2) L_t(u) ] = ln(|a_r|^2)/t gives, after multiplication by t,
          2 ln|1 - t/a_r| + ln(|a_r|^2) = ln( |a_r|^2 * |1 - t/a_r|^2 ) = ln( |a_r*(1 - t/a_r)|^2 ) = ln( |a_r - t|^2 ).
        Since a_r - t = rho - u, we have |a_r - t|^2 = |u - rho|^2 = (u - rho)(u - conj(rho)) = Q_m(u), so the derivative is exactly ln(Q_m(u))/t. Since 1/(d_1 u + d_0) = 1/(d_1*t), dividing by d_1 gives the required integrand. This paired conjugate formula is the sole source of re(...) and polylog(2, complex argument) terms in the final closed form.

(B2) -w(u) ln|d_w(u)|: if d_w is constant, integrate -w times that constant log by rational primitives. Otherwise write d_w = d_1 u + d_0, let s_d in {+1, -1} be the constant sign of d_w on (a_int, b_int) so ln|d_w| = ln(s_d*d_w), and use polynomial division w = q(u) + E_rem/d_w with Qq_int' = q to form
  -[ Qq_int(u) ln(s_d*d_w(u)) - primitive_rat(Qq_int(u) * d_1 / d_w(u)) ] - E_rem * L_t(u)^2 / (2*d_1),
which by the product rule differentiates to -w ln(s_d*d_w) = -w ln|d_w| on (a_int, b_int) (differentiating the first bracket cancels the rational terms and leaves -q(u)*ln(s_d*d_w); since L_t(u) = ln|t| on (a_int, b_int) and d_w = d_1*t, the last term differentiates to -E_rem*L_t(u)/(d_1*t) = -(E_rem/d_w)*ln|d_w|; their sum is -(q(u) + E_rem/d_w)*ln|d_w| = -w(u)*ln|d_w|).

(C) H(u) atan(M(u)): let QH(u) be an exact rational antiderivative of the linear function H(u) (a quadratic rational polynomial in u with rational coefficients, hence QH is elementary). Since
  M'(u)/(1 + M(u)^2) = [ (Nm'(u) Dm(u) - Nm(u) Dm'(u))/Dm(u)^2 ] / [ P4(u)/Dm(u)^2 ] = dM_num(u)/P4(u),
where dM_num(u) = Nm'(u) Dm(u) - Nm(u) Dm'(u) is a polynomial with rational coefficients, integration by parts gives the exact antiderivative
  QH(u) atan(M(u)) - primitive_rat( QH(u) * dM_num(u) / P4(u) ).
Here QH(u)*dM_num(u) is a polynomial and P4 has only linear and quadratic irreducible factors over Q, so primitive_rat returns a closed form containing only rational functions, ln(s_Q*Q) logarithms, and atan terms (no polylogarithms).

Summing these exact antiderivative formulas produces an explicit closed-form antiderivative G(u) on each subinterval (a, bb) for Phi(u, R(u)) and Phi(u, L(u)). Each G consists only of rational functions, sqrt, log, Abs, atan, re, im, I, and polylog(2, .), with rational coefficients — no integrals, limits, sums, or free symbols. All partial-fraction decompositions used in its construction are checked by exact symbolic polynomial identity assertions in QQ[u].

4.4 Endpoint evaluation and summation. On each subinterval [a, bb] we evaluate G(bb) - G(a):
  - Terms containing polylog(2, .) are evaluated by direct symbolic substitution u = a or u = bb (their arguments remain finite on [a, bb]; the 1/X branch choice avoids divergence and sp.log(1 - x) branch singularities on (a,bb)).
  - Remaining terms (rational, log, Abs, atan, sqrt) are substituted directly when finite; whenever direct substitution yields log(0), a 0/0 form, or an infinite/indeterminate value (which occurs at isolated collinearity/endpoint positions where the integrand has an integrable ln singularity or atan jump), we take the exact one-sided SymPy limit, dir='+' at the left endpoint a and dir='-' at the right endpoint bb. This correctly handles the integrable logarithmic singularities at P(u) = Q(v) (where P and Q coincide on segment lines) and the continuous extension of (cr/b) atan(b w/cr) across cr = 0 (handled by splitting and limits).
Subtracting lower-bound antiderivatives from upper-bound antiderivatives on each subinterval and summing over all subintervals gives the exact symbolic J1(C). Each cell's J0(C) and J1(C) is a SymPy expression free of floats, Integral, Sum, Product, Limit, Derivative, RootOf, AccumulationBounds, and free symbols (checked programmatically for all 389 cells: 389/389 passed).

Finally, multiply J0(C) and J1(C) by the exact arc-length Jacobian ell_i ell_j = sqrt(L2_i * L2_j) and sum over all 389 cells to obtain the exact closed-form numerator N and denominator D. To write the final answer compactly without altering its value, we expand only outer rational-coefficient products over addition (never expanding or rewriting inside log, atan, polylog, re, or sqrt arguments), group identical products of non-rational basis factors together with their algebraic sqrt weights sqrt(L2_i L2_j), sum their exact rational coefficients, and form the single quotient N/D. This grouping is a pure algebraic rearrangement of finite sums and products over a commutative ring; it is independently verified below by round-trip parsing and numerical evaluation.

5. NUMERICAL VALUES OF THE EXACT QUANTITIES (for orientation)

Evaluating the exact cell expressions with 65-digit mpmath arithmetic gives:
  L            = 40.122848110936664788... (exactly 2*sqrt(2)+sqrt(5)+sqrt(10)+sqrt(13)+sqrt(17)+sqrt(26)+sqrt(29)+sqrt(41)+sqrt(53))
  D            = sum ell_i ell_j J0(C) = 854.03295310222064770792469850138661072097741075572...
  N            = sum ell_i ell_j J1(C) = 1001.5415298630402858326601813248553514656592713646...
  P(A) = D/L^2                        = 0.53050700263921678255920279560594372725600735487...
  E[ln|PQ| | A] = N/D                 = 1.1727200059728422297096947353038953435583782719644...
The compact exact N/D expression submitted below has D part of 2500 characters (84 nonzero rational-coefficient basis terms), N part of 40524 characters (1028 nonzero basis terms), and total length 43029 characters. It contains only Rational integers/ratios, sqrt, I, re, polylog(2, .), log, atan, pi, Abs, and arithmetic operations — all within the permitted answer vocabulary.

6. INDEPENDENT VERIFICATION AND NUMERICAL EVIDENCE (separate from proof)

The exact derivation above stands on the geometric decomposition, exact integration rules, and endpoint limits. In addition, we performed five independent checks:

(1) Exact grid certification of visibility cells. For every ordered edge pair (i,j), all cells were compared against the independent exact rational segment-in-polygon predicate on the 120 x 120 midpoint grid u = (2k+1)/240, v = (2l+1)/240. Total exact rational tests: 81 * 120 * 120 = 1,166,400; mismatches: 0. (Log: logs/verify_cells.log.)

(2) Symbolic differentiation of all outer antiderivatives. Besides verifying dPhi/dv = ln|P_i(u)-Q_j(v)| symbolically (residual 0), we recomputed G_R and G_L for every one of the 380 off-diagonal cells and every cr-sign subinterval, differentiated G_R - G_L symbolically with respect to a real variable u, and compared it at 5 rational interior points per subinterval against Phi(u,R(u)) - Phi(u,L(u)) using 70-digit mpmath evaluation with a pure-mpmath complex polylog evaluator (no SymPy evalf). Across all 1,900 test points the maximum absolute residual was 4.0026102e-69 with 0 failures — pure roundoff at 70 digits, confirming every partial-fraction, logarithmic, atan, and dilogarithm primitive used. (Script: scripts/verify_antiderivatives.py; output: out/verify_antiderivatives.json.)

(3) Independent per-cell numerical quadrature. Using mpmath tanh-sinh quadrature at 50 decimal digits (splitting inner v-integrals at the closest-point parameter m(u)), we integrated ln|P_i(u)-Q_j(v)| and 1 numerically over each of the 389 exact cells without using any of our antiderivatives. Every individual cell matched its exact value to within max |I0_exact - I0_quad| = 5.71e-51 and max |I1_exact - I1_quad| = 4.62e-50 (at the 50-digit rounding level). Summing the full-precision quadrature values with arc-length weights gives:
      D_quad = 854.032953102220647707924698501386610720977410755721339
      N_quad = 1001.541529863040285832660181324855351465659271364556248
      E_quad = N_quad/D_quad = 1.172720005972842229709694735303895343558378271964422089
    which agrees with the exact-expression evaluation to
      |D - D_quad| = 1.82e-48,  |N - N_quad| = 1.26e-48,  |E_exact - E_quad| = 1.03e-51.
    (Scripts: scripts/hp_quad.py, scripts/verify_against_hp.py; logs: logs/hp_quad.log, logs/verify_against_hp.log.)

(4) Whole-boundary quasi-Monte Carlo with no cell decomposition. To validate P(A) = D/L^2 and N independently of both cells and quadrature, we sampled pairs of arc-length coordinates directly on partial P using 8 independent scrambled Sobol sequences (2^20 = 1,048,576 points per scramble, 8,388,608 pairs total), mapped them to edges by cumulative perimeter lengths, and tested segment containment directly in float geometry. Results (mean ± standard error across the 8 scrambles):
      P(A)                = 0.53050685 ± 0.00000663   (exact D/L^2 = 0.53050700264; difference -1.53e-7, about 0.02 SE)
      E[ln|PQ| * 1_A]     = 0.62214056 ± 0.00001552   (exact N/L^2 = 0.62213617530; difference +4.38e-6, about 0.28 SE)
      E[ln|PQ| | A]       = 1.17272860 ± 0.00001730   (exact N/D = 1.17272001; difference +8.60e-6, about 0.50 SE).
    Both independent Monte Carlo estimates agree with the exact value well within one standard error. (Script: scripts/qmc_direct.py; log: logs/qmc_direct_summary.log.)

(5) Submission format and round-trip identity checks. The complete submission file (this proof plus the single final-answer line) passes mathbench.grade_short with format_valid=True, all individual checks True (final_answer_line, single_expression, vocabulary_ok, no_decimal, parses, no_unevaluated, no_free_symbols), and notes=[]. Re-parsing the final-answer string from scratch with SymPy parse_expr and evaluating it with our independent mpmath evaluator at 70 digits reproduces 1.17272000597284222970969473530389534355837827196442311902245 with absolute difference 2.25e-56 from the 55-digit exact-cell target (exact measured difference and all checks recorded in logs/final_verify.log and out/final_verify.json). No decimal approximations, free symbols, unevaluated integrals, or Piecewise/RootOf constructs appear in the final answer.

````

### B.2 Turnkey Standard-Library Reconstruction and Verification Script

Save the Python code in the block below as `rebuild_submission_from_final_report.py`, then run (using Python's isolated standard-library mode `python3 -I`, requiring no third-party packages):

```bash
python3 -I rebuild_submission_from_final_report.py MB14-OWN-P050-final-report.md submission_rebuilt.txt
```

This script reads only this report file, slices each of the four `file=` payloads above by exact byte count, verifies all four embedded SHA-256 digests and byte lengths, checks `answer_compact_v1 == b"(" + N_compact + b")/(" + D_compact + b")"`, builds `submission = b"PROOF:\n" + proof_body.strip() + b"\n\nFINAL ANSWER: " + answer_compact_v1.strip()`, checks `len(submission) == 75943` and its canonical SHA-256, and writes `submission_rebuilt.txt`.

Expected stdout (deterministic; `written_to` matches your chosen output filename):

```json
{
  "status": "PASS",
  "answer_chars": 43029,
  "answer_sha256": "6fc25cb704792f9fb6ca90cbf0281bf087e0dc31bb03cf7e53d31591adee528a",
  "D_compact_sha256": "01df79eae86453f4c45f0aa3d31665c5b821eb9e8257548c3c5cce75fc6ebe5c",
  "N_compact_sha256": "b0ba610769423e38619b8e6e4b73ab3df43ec6bd53fa4d0406e10a1efb2c834d",
  "proof_body_sha256": "ce1a96bcef6d098327895473507756a5287df90baef433dd895bd9ab190d3bbf",
  "submission_bytes": 75943,
  "submission_sha256": "f6a723e8bb95b8eb49e2c4e012ffadb1452595e9f78603072ea91c75a137cd61",
  "written_to": "submission_rebuilt.txt"
}
```

To additionally verify `grade_short` format checks on the rebuilt file (requires the bundle for `scripts/format_grade.py` and `inputs/problem_statement.json`, and SymPy installed), run from inside an extracted bundle root after placing or copying `submission_rebuilt.txt` there (or adjusting the filename in `open(...)`):

```bash
python -c "import json,sys; sys.path.insert(0,'scripts'); from format_grade import grade_short; it=json.load(open('inputs/problem_statement.json')); r=open('submission_rebuilt.txt').read(); g=grade_short(it,r); print(g['format_valid'], g['checks'], g['notes'])"
```

Expected output:
`True {'final_answer_line': True, 'single_expression': True, 'vocabulary_ok': True, 'no_decimal': True, 'no_unevaluated': True, 'no_free_symbols': True, 'parses': True} []`

Complete script:

```python
"""Rebuild and verify canonical submission.txt from MB14-OWN-P050-final-report.md alone.

Standard library only. Usage:
    python3 -I rebuild_submission_from_final_report.py MB14-OWN-P050-final-report.md [output_submission_path]
"""
import hashlib
import json
import re
import sys
from pathlib import Path

OPEN_RE = re.compile(rb'(?m)^(`{4,})file=([^\s=]+) sha256=([0-9a-f]{64}) bytes=([0-9]+)$')


def main():
    report_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('MB14-OWN-P050-final-report.md')
    out_path = Path(sys.argv[2]) if len(sys.argv) > 2 else Path('submission_rebuilt.txt')
    data = report_path.read_bytes()
    payloads = {}
    for m in OPEN_RE.finditer(data):
        fence, rel_b, sha_hex, nbytes = m.group(1), m.group(2), m.group(3).decode('ascii'), int(m.group(4))
        assert data[m.end():m.end() + 1] == b'\n', f'missing newline after header for {rel_b!r}'
        start = m.end() + 1
        payload = data[start:start + nbytes]
        assert len(payload) == nbytes, f'truncated payload for {rel_b!r}'
        expected_tail = b'\n' + fence + b'\n'
        assert data[start + nbytes:start + nbytes + len(expected_tail)] == expected_tail, f'closing fence mismatch for {rel_b!r}'
        assert hashlib.sha256(payload).hexdigest() == sha_hex, f'SHA-256 mismatch for {rel_b!r}'
        rel = rel_b.decode('ascii')
        assert rel not in payloads, f'duplicate file block {rel}'
        payloads[rel] = payload

    expected_keys = {'answer_compact_v1.txt', 'D_compact.txt', 'N_compact.txt', 'proof_body.txt'}
    assert set(payloads) == expected_keys, f'unexpected file block set: {sorted(payloads)}'

    answer = payloads['answer_compact_v1.txt']
    n_compact = payloads['N_compact.txt']
    d_compact = payloads['D_compact.txt']
    proof_body = payloads['proof_body.txt']

    assert len(answer) == 43029
    assert len(n_compact) == 40524
    assert len(d_compact) == 2500
    assert len(proof_body) == 32892
    assert answer == b'(' + n_compact + b')/(' + d_compact + b')'

    submission = b'PROOF:\n' + proof_body.strip() + b'\n\nFINAL ANSWER: ' + answer.strip()
    sub_sha = hashlib.sha256(submission).hexdigest()
    assert len(submission) == 75943
    assert sub_sha == 'f6a723e8bb95b8eb49e2c4e012ffadb1452595e9f78603072ea91c75a137cd61'

    out_path.write_bytes(submission)
    print(json.dumps({
        'status': 'PASS',
        'answer_chars': len(answer),
        'answer_sha256': hashlib.sha256(answer).hexdigest(),
        'D_compact_sha256': hashlib.sha256(d_compact).hexdigest(),
        'N_compact_sha256': hashlib.sha256(n_compact).hexdigest(),
        'proof_body_sha256': hashlib.sha256(proof_body).hexdigest(),
        'submission_bytes': len(submission),
        'submission_sha256': sub_sha,
        'written_to': out_path.name,
    }, indent=2))


if __name__ == '__main__':
    main()
```

---

*End of final report for MB14-OWN-P050.*
