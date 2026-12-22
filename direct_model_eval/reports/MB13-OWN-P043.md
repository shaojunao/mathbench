# MB13-OWN-P043 — Final Report

**Status:** Strongest rigorously supported partial result. An exact closed form for `P(K=4)` is not proved. The exact structural reduction and integral representation are proved; the deterministic high-precision value `P(K=4) ≈ 0.07518211537456434249564097198905` is numerical evidence, not an interval bound.

This report consists of the solver's detailed result/verification report followed by the complete proof process.

---

# MB13-OWN-P043 — Detailed Result and Verification Report

**Item:** `MB13-OWN-P043` — unit-edge regular square antiprism; three independent points uniform with respect to surface area on its boundary; plane `H` through them; `K` = number of sides of `H ∩ A` (with the same-face convention: if all three points lie on a common face `F`, `H` is generically the supporting plane of `F`, `H ∩ A = F`, and `K` is the side count of `F`, i.e. `4` for a square, `3` for a triangle).

**Run metadata**
- Channel: `channel=agent-direct fallback` (direct Worker mathematical solving; **not** `scripts/proof/harness.py`).
- Model label: `Kimi 3.2 high (Worker session; exact API ID unavailable)` (no model substitution; no reference solutions; offline local Python only).
- Start: `2026-12-22 18:29:21 JST`. Deadline: `2026-12-22 21:29:21 JST`. Delivery completed at `2026-12-22 21:05–21:11 JST` (wall time ≈ 2 h 36–42 min).

---

## 1. Deliverable status (explicitly labeled)

**Strongest rigorously supported partial result** (permitted fallback when an exact closed form cannot be proved):

- **Exact closed form for `P(K = 4)` itself is NOT proved.** Extensive PSLQ searches over documented bases (18,473 linear-relation tasks plus algebraic power-basis tests) produced **0** candidate relations, and no symbolic candidate is claimed.
- **Proved exactly:**
  1. Full geometry and symmetry (`σ = 2 + 2√3`, all 16 edges length 1, explicit 16-element isometry group `D_{4d}` transitive on vertices).
  2. Exact event reduction with the same-face convention handled exactly:
     `P(K = 4) = 2/σ³ + 8 P(E_0) = (3√3 − 5)/16 + 8 P(E_0)`.
  3. Exact plane-space integral representation of `P(E_0)` via Blaschke–Petkantschin / coarea disintegration with an explicit `3×3` determinant `J`, reduction from 6 chart/sign cells to exactly 2 non-empty strict interior convex domains, exact polygon projections and areas, and exact inner integrations (`s` and `h`) with the precise domain of exactness stated below.
- **Deterministic numerical value** (high-precision quadrature, **not** a rigorous interval-arithmetic bound):
  `P(K = 4) ≈ 0.07518211537456434249564097198905`
  (`ngl = 22` and `ngl = 26` at `mpmath` `dps = 70` agree to 29 decimal places / 28 significant digits; absolute difference `≈ 8.45e-32`).

Full mathematical derivations and claim-by-claim classification are in **`PROOF.md`** inside `MB13-OWN-P043_delivery.zip`; reproduction instructions and clean-extraction results are in **`README.md`** and **`CLEAN_EXTRACTION.md`**; numerical and PSLQ details are in **`NUMERICAL_VALIDATION.md`**.

---

## 2. Exact reduction (proved)

### 2.1 Section side count and vertex cuts
For a plane `H` avoiding all 8 vertices, `H ∩ A` is a convex polygon whose edges are the chords cut on faces whose vertex sets are strictly split by `H`. Hence its side count is exactly `cut(H)` (number of strictly separated faces).

Exhaustive exact enumeration over all `127` unordered non-trivial vertex bipartitions (`cut_histogram.json`, pure-stdlib script) gives:
- `|S| = 1`: `{4: 8}` (every singleton cut has `cut = 4`);
- `|S| = 2`: `{6: 16, 8: 12}`;
- `|S| = 3`: `{6: 8, 8: 24, 10: 24}`;
- `|S| = 4` (up to complement): `{6: 4, 8: 9, 10: 20, 12: 2}`.

Therefore, among strictly separating planes, `K = 4 ⟺ H` strictly isolates exactly one vertex `v_j` from the other seven. The eight events `E_j` (`j = 0..7`) are pairwise disjoint, and by transitivity of the exact 16-element symmetry group `D_{4d}` on the 8 vertices, `P(E_j) = P(E_0)`. Cross-checked with `scipy.spatial.ConvexHull` on 2,000 random planes: 0 mismatches.

### 2.2 Same-face convention (positive probability on surface area)
Triplets lying on a common face have positive probability (surface-area uniform points on `∂A`):
- Three points on a common **square** face (`K = 4` under the convention): 2 squares, each of area 1, so probability `2 · (1/σ)³ = 2/σ³`. With `σ = 2 + 2√3`:
  `2/σ³ = (3√3 − 5)/16 ≈ 0.0122595264191644925363961890324`.
- Three points on a common **triangle** face: `K = 3`, so contribution to `P(K = 4)` is **0**. (Its probability is `6 · (√3/4 / σ)³ = (27 − 15√3)/256 ≈ 0.003981397994011096`, verified symbolically.)

Consequently, combining strictly separating `K = 4` planes with same-face square triples:
`P(K = 4) = (3√3 − 5)/16 + 8 P(E_0)`,
where `E_0` is the event that the plane through the three random points strictly separates `v_0` from `v_1,…,v_7`.

---

## 3. Exact integral formula and exact finite certificates

### 3.1 Chords and disintegration Jacobian
On `E_0`, `H` intersects the relative interiors of **only the four faces incident to `v_0`**:
`FU = (F_0, F_2, F_8, F_9)` (`F_0` square `(0,1,2,3)`, triangles `F_2 = (0,1,4)`, `F_8 = (3,0,7)`, `F_9 = (0,7,4)`).

In plane coordinates `q = (z, φ, h_off)` (`z = cos θ`, unit normal `n`, `H: n·x = h_off`), with kinematic measure `dH = dz dφ dh_off`, each face chord `L_f(H)` is parametrized by exact arc length `s ∈ [s_lo^f, s_hi^f]` (`x(s) = base_f(q) + s e_f(q)`). On `(H ∩ ∂A)³`, summing over ordered face triples `(f_1,f_2,f_3) ∈ FU³`, local orthonormal face coordinates give a block-triangular `6×6` Jacobian `[[D, 0], [A, I_3]]`, proving the fiber density is `|J|` with `J = det D`,
`D[i,k] = w_0^{(f_i)} · (base_{q_k}^{(f_i)} + s_i · e_{q_k}^{(f_i)})`.

Hence, with exact fiber integral
`Φ_exact(H) = Σ_{(f_1,f_2,f_3) ∈ FU³} ∫_{s_lo}^{s_hi}∫∫ |J| ds_1 ds_2 ds_3`
(each inner `s` integral is an elementary closed-form integral of an absolute 3-linear polynomial via 1D antiderivatives on sub-intervals; diagonal slot triples have `J = 0`),
`P(E_0) = σ^{-3} ∫_{E_0 planes} Φ_exact(H) dH`.

### 3.2 Chart reduction from 6 cells to 2 domains
Writing `ν = n/n_k` with dominant index `k` (`ν_k = 1`), `u = n_a/n_k`, `v = n_b/n_k`, `h = h_off/n_k`, `s_len = √(1+u²+v²)`:
- Symbolic `sympy` identity proves `|det ∂(z,φ,h_off)/∂(u,v,h)| = s_len^{-4}`.
- `H_MAX = √3 R_MAX` never binds on strict `E_0` (Cauchy–Schwarz bound using `|h_off| < R_MAX`, `s_len ≤ √3`).
- The six `(k, sign)` cells partition unoriented strict-`E_0` planes a.e. Exactly four are **empty**, proved by hand-checkable exact Farkas/Motzkin inequalities (and verified in exact `sympy` arithmetic):
  - `(0,−1)`: needs `ν·(V_0 − V_2) = 2r < 0`, impossible since `r = √2/2 > 0`.
  - `(1,+1)`: needs `r(u−1) > 0` with `u ≤ 1`, impossible.
  - `(1,−1)`: needs `−r(u+1) > 0` with `u ≥ −1`, impossible.
  - `(2,+1)`: needs `ν·(V_0 − V_4) > 0`, bounded above by `r − 2c = 2^{-1/2} − 2^{-1/4} < 0`.
- The two remaining cells `(0,+1)` and `(2,−1)` are non-empty, with explicit exact rational interior points:
  - `(0,+1)` at `(u,v,h) = (0, −702859/1000000, 136057/200000)`;
  - `(2,−1)` at `(u,v,h) = (−775991/1000000, 0, −347401/500000)`.
- Exact half-plane clipping in `sympy` algebraic numbers (`verify_exact_domains_poly.py`) proves CCW projection polygons:
  - `Proj_0` vertices: `(−1,−1), (1,−1), (1,v_a), (0,v_b), (−1,v_a)` with `v_a = 2^{3/4}/2 − 2^{1/4}`, `v_b = (2^{3/4} − 2^{1/4})/2`;
    `Area(Proj_0) = 2 + 2^{3/4} − (3/2)·2^{1/4}`.
  - `Proj_2` vertices: `(−1,−1), (0,0), (−1,1)`; `Area(Proj_2) = 1`.
- On chart `(0,+1)`: `h_lo = max_{j=1..7} ν·V_j`, `h_hi = ν·V_0`. On chart `(2,−1)`: `h_lo = ν·V_0`, `h_hi = min_{j=1..7} ν·V_j`.

This yields the **exact proved identity**:
`P(K = 4) = (3√3 − 5)/16 + (8/σ³) [ ∫∫_{Proj_0} s_len^{-4} Φ_exact(u,v,h; k=0) dh du dv + ∫∫_{Proj_2} s_len^{-4} Φ_exact(u,v,h; k=2) dh du dv ]`.

### 3.3 Exact inner integrations and explicit 2D quadrature
- **Exact inner `s` multilinearity and 28-node rule (`Φ_28`):** `J` is multilinear in `(s_1,s_2,s_3)` (row `i` affine in `s_i` only). The 60 non-diagonal ordered slot triples decompose into 4 distinct multisets (midpoint weight 6) and 12 pair multisets `(sa,sa,sb)` (2-point Gauss in the Duffy `r` variable + midpoints, node weights `w = 3u_q = 3/2 ± √3/2`). This 28-node formula integrates multilinear `J` **exactly**. Because `Φ_exact` uses `|J|` while the compact signed sum uses `sgn28·J`, equality `Φ_28 = Φ_exact` requires `J` to be single-signed with matching sign on each integration cell:
  - `sgn28·J = |J|` is verified **exactly at every evaluated quadrature node** (`Φ_signed − Φ_abs = 0.0` in float tests and `< 10^{-40}·max(1,Σ|J|)` runtime assertion at `dps = 70` on every point of all high-precision runs).
  - Single-signedness on entire cells is **numerically verified** (grids and 120 random interior planes agreeing with exact multilinear `|J|` integration to `5.17e-16`), **not interval-arithmetic proved**. This distinction is stated explicitly in `PROOF.md` §5.
- **Proved exact inner `h` polynomiality (degree ≤ 6):** on `E_0`, parallel translation of `H` in `h` at fixed `(u,v)` cuts only the two edges of each `F ∈ FU` incident to `v_0` throughout `(h_lo, h_hi)`, so `s_lo, s_hi, ds, s_node` are all **affine in `h`**. At fixed `(u,v)` and node slot, `n, e, w_0` are constant in `h` and `C_l = n·O − h/s_len` is affine in `h`, so by the quotient rule every `D[i,k]` is **affine in `h`** (no binding-edge switches inside the interval). Hence `J(h)` has degree ≤ 3, `vol(h)` has degree ≤ 3, and `Φ_28(h)·s_len^{-4}` is a **polynomial in `h` of degree ≤ 6**. The 7-point Chebyshev–Lobatto rule on `[h_lo,h_hi]` with exact rational weights `1/35, 16/63, 16/35, 164/315, 16/35, 16/63, 1/35` integrates it **exactly** (verified off-node to `3.21e-15` relative).
- **Exact triangulation tiling:** the two projections are partitioned along envelope switch lines into `88 + 14` convex triangles (with special non-smooth points placed at Duffy apices) so `h_lo, h_hi` are affine on each triangle. Tiling and area conservation were verified at 80-digit `mpmath` precision (`area_difference` `4.22e-81` and `0.0`).

**Remaining numerical step:** only the 2D `(u,v)` Gauss–Legendre integration on the `88 + 14` triangles is numerical. Two structurally different triangulations (`provenance_triangles` and `refined_envelope_triangles`) agree to 15 significant digits.

---

## 4. Numerical value and independent cross-checks

High-precision `mpmath` (`dps = 70`) deterministic quadrature on exact provenance triangles (`logs/mp_prov_high_precision.log`):

| `ngl` | `P(K = 4)` |
|---|---|
| 10 | `0.07518211537454651194908917488601516476487483543726243872937` |
| 14 | `0.07518211537456434245802580912151427815024540533590459811097` |
| 18 | `0.07518211537456434249564091098433017831521306106609095381574` |
| 22 | `0.07518211537456434249564097198896541171486672743568132924236` |
| 26 | `0.07518211537456434249564097198904995410073617166686399296087` |

Recommended value:
**`P(K = 4) ≈ 0.07518211537456434249564097198905`**
(with `P(E_0) ≈ 0.007865323619424981244905597869587…`).

Statistical and external cross-checks:
- Own 20M surface-uniform MC: `0.07516865 ± 5.8957e-5` (`0.23` SE from quadrature); exact `P_E0_MC = 0.0078611 ± 1.975e-5`; `0` violations of `cut=4 ⟺ singleton`.
- Own 32-seed scrambled Sobol QMC (`2^20` per seed, 33,554,432 points): `0.07519721984863281 ± 3.5744734e-5` (`0.42` SE from quadrature).
- Independent coordinator checks (from coordinator's review checklist): 20M MC `0.07512995 ± 0.00005894` (`0.88` SE difference) and adaptive quadrature `0.0751821153590…`, extrapolated `≈ 0.075182115375` (agrees with our value to 11 decimal places; difference `4.4e-13`).

PSLQ negative evidence (numerical search only, never used as proof):
- Wave 1 (10,927 basis configs), Wave 2 (4,176 tasks), `Li_2`/log-product + algebraic power bases (2,710 tasks plus degree tests), dihedral/inner-product angle bases (660 tasks): **0 hits** total. Scripts, parameters, tolerances, and logs are included under `scripts/pslq_*.py` and `logs/pslq/`.

---

## 5. Artifact integrity and clean-extraction reproduction

Deliverables:
- `MB13-OWN-P043_delivery.zip` — self-contained package (top-level folder `MB13-OWN-P043/`, 61 files plus `MANIFEST.sha256`, all UTF-8 text, zero internal build paths or chat identifiers).
- `MB13-OWN-P043_delivery.zip.sha256` — external SHA256 sidecar:
  `b3ff97b28dbc5ad939a1a13d8d4b507ecdd6d21dc988b8bc73f9f1e3872ac9ba  MB13-OWN-P043_delivery.zip`
- `MB13-OWN-P043_delivery_verification.txt` — pristine hash-check and post-zip rerun verification record.
- `MB13-OWN-P043-review_run_summary.json` — machine-readable post-zip rerun summary (all commands exit code 0).

Verification performed on the **exact shipped zip**:
1. Extracted into a brand-new empty directory; before running any scripts:
   - `sha256sum -c MANIFEST.sha256` → **61/61 `OK`**, exit code `0`;
   - `python scripts/verify_manifest.py` → `Checked 61 listed files; errors: 0`, exit code `0`.
2. Extracted a second fresh copy of the same zip and ran `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python scripts/run_all_fast.py --with-mc` from scratch:
   - Total wall time **188.05 s**, `EXIT=0`, `all_returncode_zero: true` (8/8 steps):
     `cut_histogram` (0.05 s), `exact_domains_poly` (3.38 s), `domains` (11.20 s), `integration` (6.78 s), `quad_fast` (8.54 s), `reduction_mc` 20M MC (42.46 s), `qmc` 33.55M (10.58 s), `quad_mp` `ngl=12,16` at `dps=70` (104.95 s).
   - `mpmath` `PK4` at `ngl=12` and `ngl=16` reproduced the packaged 58-digit strings **digit-for-digit**.
   - `20M MC` and `33.55M QMC` reproduced the packaged certificates **bit-for-bit on all non-timing fields**.
   - Fast quadrature (`ngl=8,10,12,14,16`) reproduced all values bit-for-bit; all exact finite certificates reproduced identically.

Software environment: Python `3.11.2` (`[GCC 12.2.0]`, Linux x86_64, 8 cores), `numpy 2.4.6`, `scipy 1.17.1`, `sympy 1.14.0`, `mpmath 1.3.0`. No network, external data, or reference solutions were used.


---

# Appendix A — Complete Proof Process

# Proof and Exact Reduction for `P(K = 4)` (`MB13-OWN-P043`)

## 0. Epistemic status (read first)

**Deliverable status: strongest rigorously supported partial result.**
An exact closed-form constant (a finite expression in standard algebraic, exponential, logarithmic, trigonometric, or inverse-trigonometric constants) for `P(K=4)` is **not proved** here, and extensive PSLQ searches found no candidate (Section 8).

What **is proved exactly** below:

1. Exact geometry, surface area `σ = 2 + 2√3`, and same-face probabilities.
2. The exact probability reduction (same-face convention included):
   `P(K = 4) = 2/σ³ + 8 P(E_0) = (3√3 − 5)/16 + 8 P(E_0)`,
   where `E_0` is the event that the plane through the three points strictly separates one fixed vertex `v_0` from the other seven vertices.
3. An exact plane-space integral formula (Blaschke–Petkantschin / coarea disintegration with an explicit `3×3` determinant `J`) reducing `P(E_0)` to two explicit convex `(u,v)` domains with polynomial inner `h`-integrals of degree `≤ 6` integrated **exactly** by a 7-point rational-weight formula.
4. Exact finite certificates for:
   - all 127 unordered vertex bipartition cut sizes;
   - transitivity and isometry properties of an explicit 16-element symmetry group;
   - exclusion of four of the six candidate chart/sign plane domains by exact Farkas/Motzkin multipliers and explicit rational interior points for the two remaining domains;
   - exact polygon vertices and exact areas `Area(Proj_0) = 2 + 2^{3/4} − (3/2)·2^{1/4}` and `Area(Proj_2) = 1` of the two projection domains, and exact (80-digit `mpmath` and symbolic `sympy`) area conservation / containment of the 88 + 14 triangles used for quadrature;
   - the exact Jacobian identity `dH = s^{-4} du dv dh` (symbolic `sympy` check `|det|² · s^8 = 1` simplifies to `0`).

What is **numerical** (clearly separated from proof):

- Evaluation of the remaining 2D `(u,v)` integrals by deterministic Gauss–Legendre quadrature after the exact inner `s` and `h` integrations. Convergence across quadrature orders and triangulations gives the value
  `P(K = 4) ≈ 0.07518211537456434249564097198905`,
  supported by 28 significant digits (29 digits after the decimal point) of agreement between the `ngl = 22` and `ngl = 26` quadrature orders. This is **high-precision deterministic quadrature evidence, not a rigorous interval-arithmetic error bound and not a symbolic closed form**.
- Independent Monte Carlo (20,000,000 points) and scrambled Sobol quasi-Monte Carlo (33,554,432 points) cross-checks that agree within statistical standard errors.

---

## 1. Problem statement and conventions

`A` is the unit-edge regular square antiprism. Three points `X_1, X_2, X_3` are drawn independently and uniformly with respect to surface area on the boundary surface `∂A`. `H` is the plane through `X_1, X_2, X_3` (almost surely non-collinear). `K` is the number of sides of the planar section polygon `H ∩ A` (the intersection of `H` with the solid antiprism `A`).

**Same-face convention:** if all three points lie on a common face `F` of `A` (a degenerate event of positive probability because points are chosen on the surface), then generically `H` is the supporting plane of `F`, so `H ∩ A = F` and `K` is set to the side count of that face (`K = 4` on a square face, `K = 3` on a triangular face).

## 2. Exact coordinates, edge lengths, surface area, symmetry

Let `r = 1/√2 = 2^{-1/2}` and `c = 2^{-5/4}`. Choose vertices `V_0, …, V_7 ∈ ℝ³`:

- Bottom square (`z = −c`):
  `V_0 = (r, 0, −c)`, `V_1 = (0, r, −c)`, `V_2 = (−r, 0, −c)`, `V_3 = (0, −r, −c)`.
- Top square (`z = +c`, rotated by 45°):
  `V_4 = (1/2, 1/2, c)`, `V_5 = (−1/2, 1/2, c)`, `V_6 = (−1/2, −1/2, c)`, `V_7 = (1/2, −1/2, c)`.

Faces (0-based indices, 10 faces):
- `F_0 = (0,1,2,3)` (bottom square), `F_1 = (4,5,6,7)` (top square).
- Eight triangles:
  `F_2 = (0,1,4)`, `F_3 = (1,4,5)`, `F_4 = (1,2,5)`, `F_5 = (2,5,6)`,
  `F_6 = (2,3,6)`, `F_7 = (3,6,7)`, `F_8 = (3,0,7)`, `F_9 = (0,7,4)`.

All 16 edge lengths equal 1 **exactly**:

- Bottom edges: `|V_0 − V_1|² = r² + r² = 2·(1/2) = 1`; similarly all four bottom edges (cyclic `90°` symmetry about the `z`-axis).
- Top edges: `|V_4 − V_5|² = (1/2 − (−1/2))² + 0 = 1`; similarly all four top edges.
- Lateral edges: e.g. `|V_0 − V_4|² = (r − 1/2)² + (1/2)² + (2c)²`. Expand:
  `(r − 1/2)² + 1/4 = r² − r + 1/2 = 1 − r` (using `r² = 1/2`), and `4c² = 4·2^{-5/2} = 2^{-1/2} = r`. Hence
  `|V_0 − V_4|² = (1 − r) + r = 1`.
  Every lateral edge is equivalent to `V_0 V_4` or `V_1 V_4` by rotation/reflection symmetries, so all 16 edges have length 1 (verified symbolically in `sympy` by `scripts/verify_reduction.py`, `all_16_edges_length_1_exact: true`).

Each lateral triangle is equilateral of side 1 (area `√3/4`); each square face has side 1 (area 1). Total surface area:
`σ = 2·1 + 8·(√3/4) = 2 + 2√3`.

All eight vertices have squared norm `r² + c² = 1/2 + 2^{-5/2} = 1/2 + √2/8` (top vertices have `(1/2)² + (1/2)² + c² = 1/2 + c²`, equal since `c² = 2^{-5/2}`). Write `R_MAX² = 1/2 + √2/8` and `H_MAX = √3·R_MAX`.

**Symmetry group `D_{4d}`:** an explicit set of 16 exact `3×3` orthogonal matrices (rotations by `k·π/2` about `z`, the `45°`-rotation composed with `z ↦ −z` reflection `S_8` and its powers, and diagonal reflection `x ↔ y`, with exact algebraic entries in `Q(√2)`) is verified in `scripts/verify_reduction.py` to:

- preserve the vertex set `{V_0,…,V_7}` (permuting vertices);
- permute the 10 faces (`FACES`) and preserve each face's area (hence preserve surface-area-uniform measure on `∂A`);
- act **transitively on the 8 vertices** (orbit of `V_0` is all 8 vertices).

## 3. Exact reduction `P(K = 4) = (3√3 − 5)/16 + 8 P(E_0)`

### 3.1 Decomposition by "all three on a common face"

For a face `F`, the event `all three points ∈ F` has probability `(Area(F)/σ)³` up to boundary-overlap events (which have probability zero because an edge has 2D surface area zero). Let:

- `S_sq` = union over the 2 square faces of `{all three on F}`. On `S_sq` (minus a null set of collinear triples), `H` is the plane of that square face, so `H ∩ A` is that square and `K = 4`. Since the two square faces are disjoint,
  `P(S_sq) = 2·(1/σ)³ = 2/σ³`.
  Simplifying with `σ = 2(1+√3)`, `σ³ = 8(10 + 6√3)`:
  `2/σ³ = (3√3 − 5)/16 = 0.0122595264191644925363961890324…`
  (symbolic simplification checked in `sympy`).
- `S_tr` = union over the 8 triangular faces of `{all three on F}`. On `S_tr` (minus a null set), `H` is the plane of a triangular face, so `H ∩ A` is a triangle and `K = 3` by convention. Thus `S_tr` contributes **0** to `P(K = 4)`, and
  `P(S_tr) = 8·(√3/4)³/σ³ = (27 − 15√3)/256 = 0.00398139799401109608237619092739…`.

Let `¬same` be the complement of `S_sq ∪ S_tr` (so `¬same` = not all three points on one common face; triples on two faces lie on a common edge, a null set). Then `P(K = 4) = P(S_sq) + P(K = 4, ¬same) = 2/σ³ + P(K = 4, ¬same)`.

### 3.2 General-position section lemma and vertex isolation

A plane `H` is in **general position** for `A` if `H` contains no vertex of `A` and `H ≠ plane(F)` for every face `F`.

*Null-set claim:* on `¬same`, the set of triples `(X_1,X_2,X_3)` for which `H` is not in general position has probability 0.

*Proof:* on each of the finitely many 6D open cells `(int F_a × int F_b × int F_c)` with `(a,b,c)` not all equal, `H` (for non-collinear triples) depends smoothly on `(x_1,x_2,x_3)`. The condition `v_j ∈ H` is `det(x_1 − v_j, x_2 − v_j, x_3 − v_j) = 0` (or degenerate collinearity `det(x_2 − x_1, x_3 − x_1)` having rank `< 2`), a polynomial condition on `(ℝ³)³` that is not identically zero on the open cell: one can perturb points within their 2D face interiors to make the three points non-collinear and off any fixed plane through `v_j` (if all face planes involved coincided with one plane through `v_j`, that face would be the common face `F` or adjacent faces through `v_j` whose planes differ, so perturbing `x_1` along a line in its face not lying in `plane(v_j, x_2, x_3)` avoids `det = 0`). A nonzero polynomial on a connected open subset of `ℝ^6` cannot vanish on a set of positive Lebesgue measure (zero sets of nonzero analytic functions are null sets). On `¬same`, `H ≠ plane(F)` holds directly unless `H = plane(F)` contains 3 non-collinear points all lying on `F`, which puts all three points on `F` (excluded from `¬same`). ∎

*Section side count equals strictly crossed edges:* for `H` in general position, let `cut(H)` be the number of edges of `A` with endpoints strictly on opposite sides of `H`. Every polytope edge `e` lies in exactly two facets `F_1, F_2`, which are non-coplanar (`plane(F_1) ≠ plane(F_2)`). If `e` is strictly crossed by `H` at an interior point `p`, then both endpoints of `e` lie in `F_1` (and in `F_2`) on opposite strict sides of `H`, so `H` cuts non-degenerate chords `H ∩ F_1` and `H ∩ F_2` through `p` inside convex `H ∩ A`. The two chord lines `H ∩ plane(F_1)` and `H ∩ plane(F_2)` inside plane `H` are **distinct**: if they coincided, they would contain `plane(F_1) ∩ plane(F_2) = aff(e)` (since `aff(e)` lies in both planes and both chord lines pass through `p ∈ e` — two distinct lines in `H` intersect in at most one point, so equality of the chord lines puts the line `plane(F_1) ∩ plane(F_2) = aff(e)` inside `H`), contradicting `e ⊄ H` (as `H` contains no vertex of `A`). Hence through `p` two distinct segments of `H ∩ A` in different directions meet, so `p` is an **extreme point (vertex)** of `H ∩ A`, and every crossed edge gives a distinct vertex. Conversely, every extreme point of `H ∩ A` lies on an edge of `A` (it lies on `∂(H ∩ A) = H ∩ ∂A` and is an extreme point of a 2D convex polygon, so it cannot lie in the relative interior of a face chord; it must lie on `H ∩ edge`), and that edge is strictly crossed (endpoints not on `H`, and on opposite sides else `H` would touch an endpoint or contain an edge point locally without crossing). Therefore the vertices of `H ∩ A` are in bijection with strictly crossed edges of `A`, and `K = #sides(H ∩ A) = cut(H)` for every `H` in general position. (Cross-checked numerically against `scipy.spatial.ConvexHull` side counts on 2,000 random planes: `0` mismatches.)

*Exact cut enumeration over all vertex bipartitions:* a plane with no vertex on it corresponds to a vertex bipartition `(S, S^c)` (vertices with positive sign vs negative sign), and `cut(H)` for general-position `H` depends only on the bipartition. Enumerating `cut(S)` over all subsets with canonical representative `|S| ≤ 4` (each `|S| = 4` pair counted once via `min(S, S^c)` lexicographically) covers all `2^8 − 2 = 254` directed nonempty proper bipartitions exactly once up to complementation (`2^7 − 1 = 127` unordered bipartitions). Exact enumeration of the 16 edges gives (`certificates/cut_histogram.json`, `certificates/verification_reduction.json`, script `scripts/verify_cut_histogram.py`):

| `min(|S|, |S^c|)` | number of unordered bipartitions | cut sizes present (histogram `cut: count`) |
|---|---|---|
| 1 | 8 | `{4: 8}` |
| 2 | 28 | `{6: 16, 8: 12}` |
| 3 | 56 | `{6: 8, 8: 24, 10: 24}` |
| 4 | 35 | `{6: 4, 8: 9, 10: 20, 12: 2}` |

Sum of subset counts `8 + 28 + 56 + 35 = 127`. All cut values over all 254 directed bipartitions are in `{4, 6, 8, 10, 12}`, and **`cut = 4` occurs if and only if `|S| = 1` or `|S^c| = 1` (singleton isolation)**.

*Consequence on `¬same` in general position:*
`K = 4` ⟺ `cut(H) = 4` ⟺ `H` strictly isolates a single vertex `v_j` (all other 7 vertices strictly on the opposite side). Define `E_j = {H strictly separates v_j from the other 7 vertices}`.

- The events `E_0, …, E_7` are pairwise disjoint: one plane cannot strictly isolate two distinct vertices simultaneously.
- Each `E_j` has empty intersection with `S_sq ∪ S_tr` up to null sets: on `E_j` no vertex of `A` lies on `H`, so `H` is not the supporting plane of any face.
- By the 16-element symmetry group acting transitively on vertices and preserving the sampling measure and `K`, `P(E_j) = P(E_0)` for all `j = 0,…,7`.

Therefore, exactly:
`P(K = 4) = 2/σ³ + Σ_{j=0}^7 P(E_j) = 2/σ³ + 8 P(E_0) = (3√3 − 5)/16 + 8 P(E_0)`.

### 3.3 Surface Monte Carlo and QMC cross-check of the reduction and formula

- Own 20,000,000-point surface-area-weighted Monte Carlo (`seed = 20261222`, `scripts/verify_reduction.py`):
  - `P(K=4)` under convention = `0.07516865 ± 0.00005896` (SE) — agrees with quadrature `0.075182115` within `0.23` SE;
  - `P(E_0)` (fixed `v_0`) = `0.0078611 ± 0.00001975` (SE) — agrees with quadrature `0.00786532362` within `0.22` SE;
  - `count_cut4_not_singleton_notsame = 0` on all sampled `¬same` triples;
  - observed `K` values on `¬same` are only `{4, 6, 8}` (with relative frequencies `0.06292, 0.68327, 0.23759`). The proof of `K = 4` uses only the exact equivalence `cut = 4 ⟺ singleton` (plus general position and `K = cut`), and does not require classifying which larger cut sizes are realizable as sections.
- Own scrambled Sobol QMC, 32 seeds × `2^20` points = 33,554,432 triples (`scripts/qmc_surface.py`):
  `P(K=4) = 0.07519722 ± 0.00003574` (seed-to-seed SE), `P(E_0) = 0.00786737 ± 0.00001087` — both consistent with `0.0751821154` and `0.00786532362` within ~0.42 and ~0.19 SE respectively.

## 4. Exact plane-space formula for `P(E_0)`

### 4.1 Which faces meet `H` on `E_0`

On `E_0`, `v_0` lies strictly on one side of `H` and `v_1, …, v_7` strictly on the other. A face `F` of `A` has interior points on `H` iff `H` separates the vertices of `F` strictly (a plane intersecting the relative interior of a convex polygon splits its vertex set). Hence `H` meets the interior of a face iff the face contains `v_0` and at least one other vertex. Those faces are exactly the **four faces incident to `v_0`**:

`FU = (F_0, F_2, F_8, F_9)` with slot indices `0, 1, 2, 3` mapping to face indices `(0, 2, 8, 9)`.

Specifically:
- `F_0 = (0,1,2,3)` (square; vertices `v_0` vs `v_1,v_2,v_3`);
- `F_2 = (0,1,4)` (triangle; `v_0` vs `v_1,v_4`);
- `F_8 = (3,0,7)` (triangle; `v_0` vs `v_3,v_7`);
- `F_9 = (0,7,4)` (triangle; `v_0` vs `v_7,v_4`).

The other 6 faces contain no `v_0`, so all their vertices are on the same strict side of `H` and they are disjoint from `H`. Therefore `H ∩ ∂A` is a closed curve consisting of exactly 4 straight chords `L_{f_a}(H) ∩ F_a` in these 4 faces (each chord is non-degenerate since `v_0` and at least one other vertex of the face are strictly separated).

### 4.2 Disintegration of surface product measure by plane

Let `S = ∂A` and consider the map `H_map: (x_1,x_2,x_3) ∈ S³ → H(x_1,x_2,x_3)` (an unoriented plane in `ℝ³`) defined a.e. For any integrable function `F(H)` on plane space, disintegration (coarea formula applied to the smooth submersion `H_map` on each 6D face-interior cell of `S³`) writes
`∫_{S³} F(H(x_1,x_2,x_3)) dA_1 dA_2 dA_3 = ∫_{PlaneSpace} F(H) Φ(H) dH`,
where the fiber over `H` is `(H ∩ S)³` and `Φ(H)` integrates a Jacobian density over that fiber. Parametrize points `x_i ∈ H ∩ S` by chord segment parameters: for an ordered triple of faces `(f_1, f_2, f_3) ∈ FU³` and `x_i` on chord `f_i`, let `s_i ∈ [s_lo^{f_i}(H), s_hi^{f_i}(H)]` be arc-length parameter along `L_{f_i}(H) = H ∩ plane(f_i)` (`|dx_i/ds_i| = 1` since direction vector `e_i` is unit).

We now compute the fiber density explicitly and prove it is `|J|`.

*Explicit chord parametrization:* let `m_f` be the outward unit normal of face `f`, `O_f = V[f[0]]`, and let `(e_1^{(f)}, e_2^{(f)})` be an orthonormal basis of the face plane (`m_f, e_1, e_2` orthonormal in `ℝ³`) with face polygon in `(α, β)` coordinates defined by inward edge inequalities `A_{f,k} α + B_{f,k} β + C_{f,k} ≥ 0`:
- square `F_0`: `O = V_0`, `e_1 = V_1 − V_0`, `e_2 = V_3 − V_0` (both unit and orthogonal since edge length is 1), polygon `[0,1]²`;
- triangle `f`: `e_1 = (V[f[1]]−V[f[0]])` (unit edge), `e_2` = unit vector in face plane orthogonal to `e_1` toward `V[f[2]]`, polygon with vertices `(0,0), (1,0), (1/2, √3/2)` (equilateral side 1).

Given plane coordinates `q = (z, φ, h_off)` with `z = cos θ = n_z` and unit normal `n = (√(1−z²) cos φ, √(1−z²) sin φ, z)` (`θ ∈ (0,π)` polar angle, `φ` azimuth), plane `H` is `n·x = h_off`. For each face `f` set:

- `A_l = n·e_1`, `B_l = n·e_2`, `C_l = n·O − h_off`, `ρ² = A_l² + B_l²`, `ρ = √ρ²`.
  (Since `m_f, e_1, e_2` are orthonormal, `n×m_f` has squared norm `A_l² + B_l² = ρ² = 1 − (n·m_f)²`.)
- `u_b = −C_l A_l/ρ²`, `v_b = −C_l B_l/ρ²`, `base = O + u_b e_1 + v_b e_2`.
  Then `n·base = n·O − C_l = h_off` and `m_f·base = m_f·O`, so `base ∈ L_f(H)`.
- `e = (n × m_f)/ρ` (unit vector along `L_f(H)`; on `E_0`, `n ∦ m_f` except on a null set, so `ρ > 0`), and `w_0 = m_f × e` (unit vector in face plane perpendicular to `e`).

A point `x(s) = base + s e` has face coordinates `(u_b + s·(e·e_1), v_b + s·(e·e_2))`. Substituting into each face inequality `A_{f,k} α + B_{f,k} β + C_{f,k} ≥ 0` gives linear inequalities `c_0 + c_1 s ≥ 0` with `c_0 = A_k u_b + B_k v_b + C_k` and `c_1 = A_k (e·e_1) + B_k (e·e_2)`. Taking maxima of lower bounds (`c_1 > 0`) and minima of upper bounds (`c_1 < 0`) yields `[s_lo, s_hi]` exactly.

Derivatives of `base` and `e` with respect to `q = (z, φ, h_off)` at fixed `s` (used in `D` below) follow by exact quotient rule:

- For `q = z`: `n_q = ∂n/∂z = (−(z/√(1−z²)) cos φ, −(z/√(1−z²)) sin φ, 1)`, `h_q = 0`.
- For `q = φ`: `n_q = ∂n/∂φ = (−√(1−z²) sin φ, √(1−z²) cos φ, 0)`, `h_q = 0`.
- For `q = h_off`: `n_q = 0`, `h_q = 1` (so `A_{lq} = B_{lq} = ρ²_q = 0`, `C_{lq} = −1`, `e_q = 0`, and `u_{bq} = A_l/ρ²`, `v_{bq} = B_l/ρ²` constant in `h_off`).

In general, with `A_{lq} = n_q·e_1, B_{lq} = n_q·e_2, C_{lq} = n_q·O − h_q, ρ²_q = 2 A_l A_{lq} + 2 B_l B_{lq}`:
`u_{bq} = −(C_{lq} A_l + C_l A_{lq})/ρ² + C_l A_l ρ²_q/ρ⁴`,
`v_{bq} = −(C_{lq} B_l + C_l B_{lq})/ρ² + C_l B_l ρ²_q/ρ⁴`,
`base_q = u_{bq} e_1 + v_{bq} e_2`,
`e_q = (n_q × m_f)/ρ − (n × m_f) ρ_q/ρ²` with `ρ_q = ρ²_q/(2ρ)` (`e_q = 0` when `n_q = 0`).
Then `X_f(q, s) = base_f(q) + s·e_f(q)` satisfies `∂X_f/∂q = base_q + s·e_q` and `∂X_f/∂s = e_f`.

*Jacobian determinant `J`:* define the `3×3` matrix `D(q, s_1, s_2, s_3)` by
`D[i, k] = w_0^{(f_i)} · (base_{q_k}^{(f_i)} + s_i · (e_{q_k}^{(f_i)}))` for `i = 1,2,3`, `k = 1,2,3`,
and `J = det D`.

*Proof that fiber density is `|det D|`:* on a fixed ordered face triple `(f_1,f_2,f_3)`, map `(q_1,q_2,q_3, s_1,s_2,s_3) ∈ ℝ⁶ ↦ (x_1, x_2, x_3) = (X_{f_1}(q,s_1), X_{f_2}(q,s_2), X_{f_3}(q,s_3))`. For each `i`, `x_i` lies in the fixed affine face plane `plane(f_i)` for all `(q, s_i)` (it lies on line `H(q) ∩ plane(f_i)`). Use local orthonormal coordinates `(τ_i, σ_i)` of face `f_i` at the reference point `q` along the orthonormal basis `(w_0^{(f_i)}(q), e^{(f_i)}(q))`: since `w_0 ⊥ e`, `|w_0| = |e| = 1`, the surface area element on face `f_i` is exactly `dA_i = dτ_i dσ_i` (up to orientation sign). Compute partial derivatives of `(τ_i, σ_i)` with respect to `(q_1,q_2,q_3, s_1,s_2,s_3)`:

- `∂τ_i/∂q_k = w_0^{(f_i)} · ∂X_{f_i}/∂q_k = D[i,k]` (because `w_0 ⊥ e`, and projection onto `w_0` of `X_{f_i}` gives `τ_i` up to a constant);
- `∂τ_i/∂s_j = w_0^{(f_i)} · (δ_{ij} e^{(f_i)}) = 0` for all `i, j` (since `w_0 ⊥ e`);
- `∂σ_i/∂s_j = e^{(f_i)} · (δ_{ij} e^{(f_i)}) = δ_{ij}`.

Thus the `6×6` Jacobian matrix of `(τ_1,τ_2,τ_3, σ_1,σ_2,σ_3)` w.r.t. `(q_1,q_2,q_3, s_1,s_2,s_3)` is block triangular `[[D, 0], [A, I_3]]`, with determinant `det D`. Hence the pullback of `dA_1 dA_2 dA_3` to `(q, s)` space is `|det D| dq_1 dq_2 dq_3 ds_1 ds_2 ds_3`. Summing over all ordered triples `(f_1, f_2, f_3) ∈ FU³` covers `(H ∩ ∂A)³` up to null sets (chords on distinct faces meet at isolated endpoints of measure zero; diagonal slot triples `(f,f,f)` restrict all three points to one line and contribute zero). This gives the exact disintegration formula.

### 4.3 Kinematic measure `dH` and chart Jacobian `s^{-4}`

For plane `n·x = h_off` with `n = (st cos φ, st sin φ, z)`, `z = cos θ`, `st = sin θ = √(1−z²)`, the invariant kinematic measure on oriented planes is `sin θ dθ dφ dh_off = dz dφ dh_off` in absolute value (using `dz = −sin θ dθ`). We write `dH = dz dφ dh_off` with Jacobian factor `|det ∂(z, φ, h_off)/∂(u,v,h)|`.

Charts: for `k ∈ {0, 1, 2}` and `CHART_AB = {0:(1,2), 1:(0,2), 2:(0,1)}` (so `k = 0` has `(a,b) = (1,2)` and `k = 2` has `(a,b) = (0,1)`), set
`ν = e_k + u e_a + v e_b` (`ν_k = 1`), `s_len = √(1 + u² + v²)`, `n = ν/s_len`, `h = s_len·h_off` (so `h_off = h/s_len`, plane `ν·x = h`).

Symbolic `sympy` computation (`scripts/verify_integration.py`, check `det²·(1+u²+v²)^4 − 1` simplifies to `0` for both `k = 0` and `k = 2`) proves:
`|det ∂(z, φ, h_off)/∂(u, v, h)| = s_len^{-4}`.

### 4.4 The six `(k, sign)` cells and exact reduction to two convex domains

Take any unoriented plane with unit normal `±n`. Choose orientation `(n, h_off)` and dominant coordinate index `k` such that `|n_k| = max(|n_x|, |n_y|, |n_z|)` and `n_k > 0` (unique choice of orientation given `k`, since flipping `n` flips sign of `n_k`). Ties `|n_i| = |n_j|` and zeros `n_k = 0` form finitely many hyperplanes in plane space, measure zero. Define
`u = n_a/n_k`, `v = n_b/n_k`, `h = h_off/n_k` (so `ν = n/n_k` has `ν_k = 1`, plane equation `ν·x = h`, and `h = s_len·h_off` since `s_len = 1/|n_k|`).
Then `|u| ≤ 1` and `|v| ≤ 1` automatically (dominant axis property). Define `L_j(u,v,h) = ν·V_j − h` (`j = 0,…,7`). Define `sign = +1` if `L_0 > 0` (so `v_0` on positive side, all others negative, i.e., `L_0 > 0 > L_j` for `j ≥ 1`), and `sign = −1` if `L_0 < 0` (so `L_0 < 0 < L_j` for `j ≥ 1`).

Each unoriented plane therefore lands in **exactly one** `(k, sign)` cell with `|u|, |v| ≤ 1` (up to measure-zero ties and `n_k = 0`): for each unoriented plane and each `k`, there is a **unique** `ν` parallel to `n` with `ν_k = 1` (namely `ν = n/n_k`, unique scale to make `k`-th component `1`), so `(u,v,h)` in chart `k` is uniquely determined for each `k`, and `sign` is uniquely determined by strict `L_0` sign. Different `k` values correspond to `k` being a maximizer of `|n_i|`, which is unique a.s. Hence the six cells form an **a.e. exact partition** of unoriented plane space intersected with `|u|,|v| ≤ 1`, and therefore an a.e. partition of all unoriented strict-`E_0` planes (since every strict-`E_0` plane has some `k` with `|u|,|v| ≤ 1` and lands in its corresponding `(k, sign)`). Random sampling cross-check (`scripts/verify_domains.py`, 20,000 random unoriented strict-`E_0` planes): `0` overlaps, `0` misses (`14,390` in `(0,1)`, `5,610` in `(2,−1)`).

Now intersect with the box `|u| ≤ 1, |v| ≤ 1` (and `|h| ≤ H_MAX`, which never binds strictly on `E_0` — see below). Four of the six cells have **no strict interior points** at all, proved by one-line inequalities and exact Farkas/Motzkin certificates (`certificates/domain_farkas.json`, verified by `scripts/verify_domains.py`):

Recall for rows `0..7`, `chart_halfspaces(k, sign)` encodes `L_0 ≥ 0, L_j ≤ 0` (`j ≥ 1`) for `sign = +1`, and `L_0 ≤ 0, L_j ≥ 0` (`j ≥ 1`) for `sign = −1` (weak forms of the strict signs). Rows `8, 9` are `u ≤ 1` and `−u ≤ 1` (i.e., `u ≥ −1`), and rows `10, 11` are `v ≤ 1` and `−v ≤ 1`. The exact multipliers `λ` below satisfy `λ_i ≥ 0` on all 12 rows, `Σ_i λ_i A_i = 0` exactly, `Σ_i λ_i b_i ≤ 0` exactly, and `λ_i > 0` on at least one strict row `0..7` (with `Σ_{i<8} λ_i > 0`). If strict `L` inequalities and weak box inequalities both held at `x`, then `s_i = b_i − (A_i x) > 0` on rows `0..7` and `≥ 0` on rows `8..11`, giving `0 < Σ λ_i s_i = (b·λ) − (Σ λ A)·x ≤ 0` — contradiction (this is Motzkin's strict transposition theorem, verified directly in exact `sympy` arithmetic).

1. **`(k=0, sign=−1)`** (`ν = (1,u,v)`): requires `L_0 < 0 < L_2` (`L_j = ν·V_j − h`), so `ν·V_0 < h < ν·V_2`, hence `ν·(V_0 − V_2) < 0`. But `V_0 − V_2 = (2r, 0, 0)` and `ν_x = 1`, so `ν·(V_0 − V_2) = 2r > 0` — contradiction. Exact multipliers: `λ_0 = λ_2 = √2/2`, giving `Σ λ_i A_i = 0`, `Σ λ_i b_i = −√2 < 0`.
2. **`(k=1, sign=+1)`** (`ν = (u,1,v)`): requires `L_0 > 0` and `L_1 < 0`, so `ν·(V_0 − V_1) = L_0 − L_1 > 0`. But `V_0 − V_1 = (r, −r, 0)`, so `ν·(V_0 − V_1) = r(u − 1) ≤ 0` since `u ≤ 1` (`r > 0`). Contradiction. Exact multipliers: `λ_0 = 1, λ_1 = 1` (strict rows) and `λ_8 = √2/2` (on `u ≤ 1`), with `Σ λ A = 0`, `Σ λ b = 0`.
3. **`(k=1, sign=−1)`** (`ν = (u,1,v)`): requires `L_0 < 0` and `L_3 > 0`, so `L_3 − L_0 > 0`, i.e. `ν·(V_3 − V_0) > 0`. Since `V_3 − V_0 = (−r, −r, 0)` and `ν = (u,1,v)`, `ν·(V_3 − V_0) = −r u − r = −r(u + 1) ≤ 0` because `u ≥ −1`. Contradiction. Exact multipliers: `λ_0 = 1, λ_3 = 1` (strict rows) and `λ_9 = √2/2` (on `−u ≤ 1`), with `Σ λ A = 0`, `Σ λ b = 0`.
4. **`(k=2, sign=+1)`** (`ν = (u,v,1)`): requires `L_0 > 0` and `L_4 < 0`, i.e. `h < ν·V_0` and `h > ν·V_4`, so `ν·(V_0 − V_4) > 0`. Compute `V_0 − V_4 = (r − 1/2, −1/2, −2c)`. With `u ≤ 1` and `v ≥ −1`:
   `ν·(V_0 − V_4) = u(r − 1/2) − v/2 − 2c ≤ (r − 1/2) + 1/2 − 2c = r − 2c = 2^{-1/2} − 2^{-1/4} < 0`
   (since `2^{-1/2} < 2^{-1/4}`). Contradiction. Equivalent exact multipliers `λ_0 = 2, λ_4 = 2` (strict rows), `λ_8 = √2 − 1` (on `u ≤ 1`), `λ_11 = 1` (on `−v ≤ 1`), giving `Σ λ b = √2 − 2^{3/4} < 0` (stored in `domain_farkas.json` scaled to `b·λ = −1`; both verified).

The remaining two cells are non-empty with explicit rational interior points (exact strict slack positivity verified in `sympy`, `certificates/domain_check.json`):
- `(0, +1)` at `(u, v, h) = (0, −702859/1000000, 136057/200000)`;
- `(2, −1)` at `(u, v, h) = (−775991/1000000, 0, −347401/500000)`.

**`H_MAX` never binds:** on strict `E_0`, `h_off` lies strictly between `n·V_0` and the value of `n` at the other vertices; since every `|n·V_j| ≤ ||V_j|| = R_MAX` by Cauchy–Schwarz, all these values lie in `(−R_MAX, R_MAX)` and their convex combinations lie in `(−R_MAX, R_MAX)`, so `|h_off| < R_MAX`. With `s_len = √(1+u²+v²) ≤ √3` on `|u|,|v| ≤ 1`, `|h| = s_len |h_off| < √3 R_MAX = H_MAX`. Hence `h_lo` and `h_hi` come purely from vertex offsets `ν·V_j`:

- Chart `(0, +1)` (`ν = (1,u,v)`): `h_lo(u,v) = max_{j=1..7} (ν·V_j)`, `h_hi(u,v) = ν·V_0`.
- Chart `(2, −1)` (`ν = (u,v,1)`): `h_lo(u,v) = ν·V_0`, `h_hi(u,v) = min_{j=1..7} (ν·V_j)`.

**Exact projection polygons** (derived by pure exact algebraic half-plane clipping in `scripts/verify_exact_domains_poly.py`, all sign tests exact, stored in `certificates/exact_domain_geometry.json`):

- `Proj_0` (chart `(0,+1)`): convex pentagon with CCW vertices, where `v_a = 2^{3/4}/2 − 2^{1/4}` and `v_b = (2^{3/4} − 2^{1/4})/2`:
  `(−1, −1)`, `(1, −1)`, `(1, v_a)`, `(0, v_b)`, `(−1, v_a)`.
  Exact area: `Area(Proj_0) = 2 + 2^{3/4} − (3/2)·2^{1/4} = 1.897982158003347485986000996625715917141…`
- `Proj_2` (chart `(2,−1)`): triangle with CCW vertices `(−1, −1)`, `(0, 0)`, `(−1, 1)` (base `2` along `u = −1` from `v = −1` to `v = 1`, horizontal height `1` to apex `(0,0)`). Exact area `Area(Proj_2) = 1`.

**Exact integral formula for `P(E_0)`:**
For each of the two non-empty cells `(k, sgn_cell)` with `k ∈ {0, 2}` (`sgn_cell = +1` for `k = 0`, `−1` for `k = 2`), define on `(u,v) ∈ Proj_k` and `h ∈ (h_lo(u,v), h_hi(u,v))` the exact fiber integral
`Φ_{exact}(u,v,h) = Σ_{(f_1,f_2,f_3) ∈ {0,1,2,3}³, not all equal} ∫_{s_lo^{f_1}}^{s_hi^{f_1}} ∫_{s_lo^{f_2}}^{s_hi^{f_2}} ∫_{s_lo^{f_3}}^{s_hi^{f_3}} |J(u,v,h; s_1,s_2,s_3)| ds_3 ds_2 ds_1`.
Then, since `P(E_0) = (1/σ³) ∫_{unoriented E_0 planes} Φ_{exact}(H) dH` (product density of three independent uniform points is `1/σ³` w.r.t. `dA_1 dA_2 dA_3`) and unoriented strict-`E_0` planes are partitioned a.e. into `(0,+1)` and `(2,−1)`:

`P(K = 4) = (3√3 − 5)/16 + (8/σ³) [ ∫∫_{Proj_0} s^{-4} Φ_{exact}(u,v,h; k=0) dh du dv + ∫∫_{Proj_2} s^{-4} Φ_{exact}(u,v,h; k=2) dh du dv ]`,

where the inner `h` integral runs from `h_lo(u,v)` to `h_hi(u,v)` and `s = √(1+u²+v²)`. This is an exact integral identity (proved by Sections 3–4).

## 5. Inner `s` integrals: multilinear structure and the 28-node rule

From `D[i,k] = w_0^{(f_i)}·base_{q_k}^{(f_i)} + s_i·(w_0^{(f_i)}·e_{q_k}^{(f_i)})`, row `i` of `D` is affine in `s_i` and independent of `s_j` for `j ≠ i`. Hence `J = det D` is **multilinear** in `(s_1, s_2, s_3)` (degree `≤ 1` in each variable separately).

Diagonal slot multisets `(sa, sa, sa)` give `J = 0` (all three points on one line; determinant vanishes — numerically `|J| ~ 1e-19` roundoff on test grids). The remaining `64 − 4 = 60` ordered slot triples split into:

- **4 distinct slot multisets** `{(0,1,2), (0,1,3), (0,2,3), (1,2,3)}`: each corresponds to `3! = 6` permutations of coordinates on the full unit cube `u ∈ [0,1]³`. Each unordered box contributes `6 ∫_{[0,1]³} |J| du` (integrals for the 6 permutations are equal by symmetry of the cube under coordinate permutation). Total contribution `4 × 6 ∫_{cube}` = integral over all `24` ordered distinct-slot triples.
- **12 pair multisets** `{sa, sa, sb}` indexed by ordered pairs `(sa, sb)` with `sa ≠ sb` (different ordered pairs `(sa, sb)` and `(sb, sa)` give different multisets `{sa, sa, sb}` and `{sb, sb, sa}`, so all `4·3 = 12` multisets are distinct): each multiset `{sa, sa, sb}` corresponds to `3!/2! = 3` ordered position patterns (`(sa,sa,sb)`, `(sa,sb,sa)`, `(sb,sa,sa)`). On the full cube `[0,1]³` of `(u_0, u_1, u_2)` for the pattern `(sa,sa,sb)`, `J` is antisymmetric under swapping `u_0 ↔ u_1` (two rows of `D` swap, so determinant sign flips), hence `|J|` is symmetric in `u_0, u_1` and `∫_{full cube} |J| du = 2 ∫_{u_0 ≤ u_1} |J| du`. Each of the 3 position permutations has the same full-cube integral of `|J|` by coordinate permutation of the cube. Hence each multiset contributes `3 × 2 ∫_{half-cube} |J|`, with half-cube `{0 ≤ u_0 ≤ u_1 ≤ 1} × {0 ≤ u_2 ≤ 1}`.

Parameterize the half-cube by `(r, t, w) ∈ [0,1]³` via `u_1 = u_q = 1 − r`, `u_0 = u_q·t` (evaluated at `t = 1/2`), `u_2 = w`; the Jacobian is `|∂(u_0,u_1)/∂(r,t)| = 1 − r = u_q`. Since `J` is multilinear in `(u_0, u_1, u_2)`, `J·u_q` is a polynomial of **degree `≤ 3` in `r`, `≤ 1` in `t`, `≤ 1` in `w`**. Hence 2-point Gauss–Legendre in `r` (`ng_r = 2`, weights `1/2` each on `[0,1]`, exact for degree `≤ 3`), 1-point midpoint in `t` (weight `1`), and 1-point midpoint in `w` (weight `1`) integrate `J` **exactly** on the half-domain. Including unfold factor `2` and position factor `3`, the effective weight per node in terms of `u_q` is `2 · 3 · (1/2) · u_q = 3·u_q` — precisely the `NODES28` weights below.

**Exact `NODES28` formula (matching `mp_hi_prec.py` and `ld_ultra.py` verbatim):**
For each `m = 1,…,28`, let node slot triple `(sl_0, sl_1, sl_2)`, parameters `(u_0,u_1,u_2)` and weight `w_m` be:

- 4 distinct nodes: for `sl ∈ {(0,1,2),(0,1,3),(0,2,3),(1,2,3)}` (in this order), `u = (1/2, 1/2, 1/2)`, `w_m = 6`.
- 24 pair nodes: for `(sa, sb)` with `sa ≠ sb` (`sa` in `0..3` outer loop, `sb` inner loop), for `ε ∈ {+1, −1}`:
  `u_q = 1/2 + ε/(2√3)`, `u_0 = u_q/2`, `u_1 = u_q`, `u_2 = 1/2`, `w_m = 3 u_q` (`= 3/2 + ε√3/2`, weights `2.366025403784…` and `0.633974596215…`).

Each node evaluates `s_{slot_i} = s_lo^{slot_i} + u_i · ds^{slot_i}` and contributes `w_m · sgn28_m · J(u(m)) · (ds^{slot_0} ds^{slot_1} ds^{slot_2})` with
`sgn28[0] = [−1, −1, 1, 1, −1, …, −1]` (24 trailing `−1`s),
`sgn28[2] = [1, 1, −1, −1, −1, …, −1]` (24 trailing `−1`s),
or equivalently `w_m · |J(u(m))| · vol_m` (`Phi_ldc28` computes `|J|` directly).

Exactness in `s` and verification:
- `J` is multilinear; midpoint on the full cube and Duffy `(ng_r, ng_t, ng_w) = (2,1,1)` on the half-cube integrate multilinear polynomials **exactly**.
- Wherever `J` is single-signed on each integration cell (and `sgn28_m` matches that sign), `sgn28_m·J = |J|` pointwise and the 28-node sum equals `Φ_{exact}` with zero quadrature error in `s`.
- Single-signedness of `J` on each integration cell is **numerically verified** (grid scans and direct check `sgn28_m·J_m = |J_m|` at every evaluated node) rather than proved by interval arithmetic. At all nodes where `sgn28·J = |J|`, the signed sum and the `|J|` cubature sum are **identically equal**. Over 120 random interior test planes (`scripts/verify_integration.py`), the 28-node rule agreed with independent exact multilinear integration of `|J|` on all 16 cells to `5.17e-16` maximum relative difference, and `sgn28·J` matched `|J|` at the nodes to `0.0` difference.
- In the packaged `mp_hi_prec.py`, `precompute_mp` explicitly computes both `Σ sgn28·J` and `Σ |J|` and asserts `|difference| < 10^{-40}·max(1, Σ|J|)` at **every** evaluated plane, so every point in our high-precision integration provably satisfies `sgn28·J = |J|` at its 28 nodes.

We write `Φ_{28}(u,v,h)` for this explicit 28-node sum. The exact reduction is stated with `Φ_{exact}` above, and the deterministic quadrature evaluates the explicit 2D integral of `Φ_{28}` (which equals `Φ_{exact}` wherever cell single-signedness holds, and differs by `< 10^{-15}` relative on all tested planes).

## 6. Exact inner `h` integration (polynomial of degree `≤ 6` in `h`)

Fix `(u,v)` in the interior of `Proj_k`, so `k` is fixed, unit normal `n = ν/s_len` and `s_len` are **constant in `h`**, and `h_off = h/s_len` varies linearly with `h`. The plane `H(h)` translates parallel to itself as `h` varies over `(h_lo(u,v), h_hi(u,v))`.

**Key geometric fact — no binding-edge switches along `h`:**
For each of the four faces `F ∈ {F_0, F_2, F_8, F_9}`, all vertices of `F` except `v_0` lie strictly on one side of `H(h)` and `v_0` lies strictly on the other (by definition of `E_0` throughout `(h_lo, h_hi)`). Hence the line `L_F(h) = H(h) ∩ plane(F)` separates the 2D convex polygon `F` with **`v_0` alone on one side**. A line intersecting the relative interior of a convex polygon with exactly one vertex on one open half-plane must cross **the two edges of the polygon incident to that vertex** (every other edge joins two vertices on the opposite side, and thus lies strictly on the other side except for its endpoints on that side). Therefore `L_F(h)` intersects face `F` along a segment whose endpoints lie on **two fixed edges of `F` (the two edges incident to `v_0`) for every `h ∈ (h_lo(u,v), h_hi(u,v))`**.

Consequently, in the face-inequality computation of `s_lo` and `s_hi`, the binding inequalities are **two fixed edge inequalities** for all `h` in the open interval (endpoint values by continuity do not affect the integral). Since at fixed `(u,v)`:

- `n` is constant, so `e = (n×m_f)/ρ` and `w_0 = m_f × e` are **independent of `h`**;
- `C_l = n·O − h_off = n·O − h/s_len` is **affine in `h`** while `A_l, B_l, ρ²` are constant in `h`;
- hence `u_b = −C_l·A_l/ρ²` and `v_b = −C_l·B_l/ρ²` are **affine in `h`**.

For a fixed binding edge inequality `c_0(h) + c_1·s = 0`, `c_0(h) = A_k u_b(h) + B_k v_b(h) + C_k` is affine in `h` and `c_1` is constant in `h`, so its root `s(h)` is **affine in `h`**. Therefore for each of the 4 faces `s_lo^{(f)}(h)`, `s_hi^{(f)}(h)`, `ds^{(f)}(h) = s_hi − s_lo`, and every quadrature `s`-parameter `s^{(node)}(h) = s_lo + u_node·ds` are **affine functions of `h`**.

Next examine matrix entries `D[i,k](h)`:

- For `q = h_off`: `u_{bq} = A_l/ρ²`, `v_{bq} = B_l/ρ²` are **constant in `h`**, and `e_q = 0`. Thus `A_arr` (`w_0·base_q`) and `B_arr` (`w_0·e_q`) are both constant in `h`, so `D[i, q_{h_off}]` is constant in `h` (hence affine).
- For `q = z` and `q = φ`: `n_q` is constant in `h` (`n` depends only on `u,v`), so `A_{lq}, B_{lq}, C_{lq}, ρ²_q` are all constant in `h`. Then
  `u_{bq} = −(C_{lq} A_l + C_l A_{lq})/ρ² + C_l A_l ρ²_q/ρ⁴`
  is **affine in `C_l`**, hence **affine in `h`** (similarly `v_{bq}`). Also `e_q` is independent of `h`, so `B_arr[i,k]` is constant in `h`. Hence `D[i,k](h) = A_arr[i,k] + s_i(h) B_arr[i,k]` (with `s_i(h)` affine in `h`) is **affine in `h`**.

Therefore:

1. `J(h) = det D(h)` is a polynomial in `h` of **degree `≤ 3`** (3×3 determinant of affine entries).
2. `vol(h) = ds_{a}(h) ds_{b}(h) ds_{c}(h)` is a polynomial in `h` of **degree `≤ 3`**.
3. Multiplying each `J_m(h)·vol_m(h)` (degree `≤ 6` in `h`) by constant node weights `w_m·sgn28_m` and summing over `m = 1..28`, then multiplying by `s_len^{-4}` (**independent of `h`**), shows:
   `g(u,v,h) := Φ_{28}(u,v,h)·s_len^{-4}` is a polynomial in `h` of **degree `≤ 6`** on every `(u,v) ∈ Proj_k`!

Because `g` is a polynomial of degree `≤ 6` on the entire closed interval `[h_lo(u,v), h_hi(u,v)]`, its integral over `h` is given **exactly** by the 7-point Chebyshev–Lobatto quadrature formula (exact for all polynomials of degree `≤ 6` on `[−1,1]`):

Nodes and exact rational weights on `[-1,1]`:
- `τ = (1, √3/2, 1/2, 0, −1/2, −√3/2, −1)` (`τ_j = cos(jπ/6)`, `j = 0,…,6`),
- `W = (1/35, 16/63, 16/35, 164/315, 16/35, 16/63, 1/35)` (sum `= 2` exactly; computed symbolically from exact Lagrange basis integrals in `sympy` and verified in `certificates/exact_domain_geometry.json`).

Hence with `hmid = (h_lo + h_hi)/2`, `hhalf = (h_hi − h_lo)/2`, the exact inner-`h` integral of `Φ_28·s^{-4}` is

`I_{2d}(u,v) = hhalf · Σ_{j=0}^{6} W_j · Φ_{28}(u,v, hmid + hhalf·τ_j) · s_len^{-4}`.

Substituting `I_{2d}` gives an **explicit closed-form double integral over two explicit algebraic polygons** for `P(K=4)`:
`P(K=4) = (3√3 − 5)/16 + (8/σ³) [ ∬_{Proj_0} I_{2d}^{(0,+1)}(u,v) du dv + ∬_{Proj_2} I_{2d}^{(2,−1)}(u,v) du dv ]`.

Non-smooth `(u,v)` points occur only where a chord degenerates (`n ∥ m_f`, i.e., `ν ∥ m_f`, so `ρ → 0` or chord endpoint geometry degenerates): explicitly for `m_f` coordinates, `ν ∥ m_f` means `(u,v)` proportional to `m_f` components with ratio `m_f[a]/m_f[k]`, `m_f[b]/m_f[k]`. These points lie at vertices of `Proj_k` or on its boundary:
- Chart 0: `(±1, v_a)` and `(0, v_b)` (note `(0, v_b) = (0, 2^{1/4}(√2−1)/2)` is vertex 4 of `Proj_0` and `(±1, v_a)` are vertices 3 and 5 — all three special points are vertices of `Proj_0`!). Earlier computation also printed `mf` direction ratios `(0, 0.24629286)` equal to `v_b = 0.24629285775235396…`.
- Chart 2: `(0,0)` (vertex 2 of `Proj_2`).

We partition `Proj_0` and `Proj_2` into convex cells bounded by envelope switch lines (`h_lo` and `h_hi` piecewise affine functions of `(u,v)`: switch lines are `L_i(u,v) = L_j(u,v)` for pairs of lower bounds and for pairs of upper bounds, together with projection boundary lines), and triangulate while splitting triangles at special points with the special point placed at `P_0` (the Duffy apex), so every triangle has fixed linear `h_lo(u,v), h_hi(u,v)` (after envelope cell splitting) and any non-smooth point at vertex `P_0`. The exact provenance triangle builder (`scripts/exact_tris_prov.py`) computes all line intersections, midpoints, and barycentric operations in 80-digit `mpmath` with `mp` coordinates propagated alongside `float64` coordinates for geometry predicates (`max |mp − float| = 2.22e-16`). The exact tiling property was verified (`scripts/verify_integration.py`, `certificates/integration_checks.json`):

- all triangle vertices lie in `Proj_k` (`max` inequality violation `2.64e-82` and `0.0` at `dps = 80`),
- sum of exact `mp` triangle areas equals exact `mp` convex-hull area (`area_difference = 4.22e-81` for chart 0 where `Area = 1.897982158003347485986000996625715917…`, and `0.0` for chart 2 where both equal `1` exactly),
- which by measure theory proves the triangles tile `Proj_k` up to Lebesgue-null overlaps and boundary effects (88 triangles for `Proj_0`, 14 triangles for `Proj_2`).

## 7. Numerical evaluation of the 2D integrals (numerical, not symbolic)

On each of the `88 + 14` triangles `T` with CCW vertices `(P_0, P_1, P_2)`, use the 2D Duffy transformation to `[0,1]²` with Gauss–Legendre nodes of order `ngl` in `r` and `s` (`r, s` mapped from `[-1,1]` to `[0,1]` with weights `0.5·gw`, barycentric `l_1 = r(1−s)`, `l_2 = rs`, `l_0 = 1−l_1−l_2`, Jacobian factor `r·|det(P_1−P_0, P_2−P_0)|`), and integrate `h` by the exact 7-point Lobatto rule above. Summing over both charts gives `I_tot` (an approximation to `∬ I_{2d} du dv`), and

`P(E_0) ≈ I_tot/σ³`, `P(K=4) ≈ 2/σ³ + 8·P(E_0)`.

### 7.1 High-precision sequence (`mpmath` `dps = 70`, exact provenance triangles)

Full log: `logs/mp_prov_high_precision.log`; machine-readable subset `ngl = 12, 16` in `certificates/deterministic_quad.json`.

| `ngl` | `P(K = 4)` (from `mpmath` run) | agreement with `ngl = 26` |
|---|---|---|
| 10 | `0.07518211537454651194908917488601516476487483543726243872937` | 12 decimals |
| 14 | `0.07518211537456434245802580912151427815024540533590459811097` | 19 decimals |
| 18 | `0.07518211537456434249564091098433017831521306106609095381574` | 25 decimals |
| 22 | `0.07518211537456434249564097198896541171486672743568132924236` | 29 decimals |
| 26 | `0.07518211537456434249564097198904995410073617166686399296087` | — |

- `ngl = 22` and `ngl = 26` share the exact prefix `0.075182115374564342495640971989` (`29` digits after the decimal point, `28` significant digits; absolute difference `|PK4_22 − PK4_26| ≈ 8.45e-32`).
- `ngl = 18` and `ngl = 26` agree to 25 decimal places.
- Superexponential convergence in `ngl` (expected for an analytic integrand away from finitely many apex-split singularities, with Duffy smoothing at singular vertices).
- Internal precision cross-check: `mpmath` `dps = 60` vs `dps = 90` inner evaluations agreed to `~1e-79` (well below the `dps = 70` working precision; inner Lobatto weights sum to 2 to `< 1e-55`).
- Independent mpmath signed-vs-absolute node check: in the packaged `mp_hi_prec.py`, `precompute_mp` explicitly computes both `Σ sgn28·J` and `Σ |J|` at every call and asserts `|difference| < 1e-40·max(1, Σ|J|)` — this assertion passed on **every** quadrature point in all runs, proving that at all evaluated nodes `sgn28·J = |J|` identically.

### 7.2 Fast float64 quadrature and independent triangulation cross-check

`scripts/deterministic_quad.py` (default fast mode) runs in seconds on two triangulation constructions:

- `provenance_triangles` (88 + 14 triangles): `ngl = 12, 14, 16` give `PK4 = 0.07518211537456425`, `0.07518211537456428`, `0.07518211537456422` (all agree with high-precision value to 15 decimal places / 14–15 significant digits, limited only by `float64` `longdouble` precision).
- `refined_envelope_triangles` (different subdivision of envelope cells, also 88 + 14 triangles): identical values to 15 significant digits.

The two inner `h` formulas (`poly_h.py` 7-point Lobatto and `mp_hi_prec.py` 7-point Lobatto) and 2D integration drivers are structurally independent code paths and agree.

### 7.3 Summary of numerical value

High-precision deterministic quadrature gives

`P(K = 4) ≈ 0.07518211537456434249564097198905`

(credible to ~28 significant digits by cross-order convergence, **not** a rigorous interval bound), and correspondingly

`P(E_0) ≈ 0.007865323619424981244905597869587…`, `8 P(E_0) ≈ 0.062922588955399849959244782956699…`,
`2/σ³ = (3√3 − 5)/16 ≈ 0.0122595264191644925363961890324…`.

Independent statistical checks:
- Own 20M MC: `0.07516865 ± 5.90e-5` (within `0.23` SE).
- Own 33.55M Sobol QMC: `0.07519722 ± 3.57e-5` (within `0.42` SE).
- Coordinator's independent 20M MC (reported in coordinator review checklist): `0.07512995 ± 0.00005894` — differs from our quadrature by `5.22e-5`, i.e., **`0.88` SE**.
- Coordinator's independent deterministic adaptive integration at 20:07 (reported in review checklist): `0.0751821153590…`, extrapolated `≈ 0.075182115375` — agrees with our value to **11 decimal places** (`0.075182115375` vs `0.07518211537456`, difference `4.4e-13`).

## 8. Why no closed form is claimed (PSLQ negative evidence — numerical)

We tested whether `0.07518211537456434249564097198905…` (or `P(E_0)` or `I_tot`) is a simple combination of natural constants associated with the geometry of `A`:

1. **Algebraicity:** PSLQ on powers `[val^d, …, val, 1]` for `val ∈ {P(K=4), P(E_0), I_tot, I_tot·√3}` and degrees `d ∈ {2,3,4,6,8}` with `maxcoeff = 10^8`, `maxsteps = 200000`, `dps = 100`, residual filter `< 10^-25` found **0** algebraic relations (`scripts/pslq_li2_alg.py`).
2. **Linear integer relations (PSLQ)** over thousands of bases combining:
   - algebraic basis elements `{1, √2, √3, √6, 2^{1/4}, 2^{3/4}}` in subfields of `Q(2^{1/4}, √3)` (at rational `(u,v,h)`, `Φ·s^{-4}` numerically lies in `Q(2^{1/4}, √3)` — consistent with rationality in `(u,v,h)` over `Q(2^{1/4}, √2, √3)`),
   - transcendentals `π, π², π√2, π√3, π√6`, logarithms `L1 = ln(1+√2)`, `L2 = ln(2+√3)`, `ln 2`, `ln 3`, `L4 = ln(√2+√3)`, log squares and products (`L1², L2², ln²2, L1·L2, L1·ln2, L2·ln2`), log-`π` products,
   - inverse trig values of dihedral cosine and tangent expressions (`acos((√6−√3)/3)`, `acos((2√2−1)/3)`, `acos(1 − 2√2/3)`, `acos(1/3)`, `acos(√3/3)`, `atan(√2)`, `atan(2^{1/4})`, `ln(1+2^{1/4})`, and angles from `Q(√2)` cosines),
   - dilogarithms `Li_2` at ~20 simple algebraic arguments in `(0,1)` (and pairs of such `Li_2` values with small support),
   with spurious-coincidence caps `(dim+1)·log10(maxcoeff)` kept around `≤ 25.5–30.5` and independent residual checks on every returned relation (`diff < 10^-30` or `< 10^-32`, coefficient size bounds).

   Documented clean runs (`logs/pslq/pslq_parallel_run.log`, `logs/pslq/pslq_wave2_run.log`, `logs/pslq/probe_cf_run.log`, plus angle sweep of 660 tasks and `scripts/pslq_*.py`):
   - Wave 1: 10,927 basis configurations (`maxsteps = 20000`, `tol = maxc·10^-29`, candidate `diff < 10^-32`, `maxr ≤ 10^7`): **0** hits.
   - Wave 2: 4,176 basis configurations (`maxsteps = 30000`, `tol = maxc·10^-30`, candidate `diff < 10^-30`): **0** hits.
   - `Li_2` / log-product + algebraic sweep: 2,710 tasks: **0** hits; algebraic degree tests: 0 hits.
   - `Q(√2)` angle sweep: 660 tasks: **0** hits.
   - Additional exploratory sweeps (roughly 20,000+ further small/medium basis combinations at 25–32 digits precision) likewise found **0** verified closed forms; occasional lattice coincidences at lower precision (13–19 digits) failed residual checks at 30 digits (differed around digit 18–19 and were rejected).

Given the algebraic-rational structure of `Φ` in `(u,v)` over extensions involving square roots (`Q(u,v)` and other face discriminants), integration over the 2D polygonal cells naturally produces **higher-weight periods** (dilogarithms at algebraic arguments in algebraic extensions of degree > 2, products of logarithms at algebraic-extension arguments, elliptic-type or generalized polylogarithm terms) rather than simple combinations of `{π, √2, √3, ln(1+√2), ln(2+√3)}`. A rigorous closed-form evaluation of the remaining 2D integrals remains open.

## 9. Map of claims to executable certificates

| Claim | Type | Script / certificate |
|---|---|---|
| Edge lengths 1, `σ = 2+2√3`, 16 exact isometries transitive on vertices | Exact symbolic | `scripts/verify_reduction.py` → `certificates/verification_reduction.json` |
| All 127 bipartition cut sizes; `cut = 4 ⟺ singleton` | Exact finite enumeration | `verify_reduction.py`; `cut_histogram.json` |
| Same-face probabilities `2/σ³ = (3√3−5)/16`, `P(S_tr) = (27−15√3)/256` | Exact symbolic | `verify_reduction.py` (`sympy`) |
| Crossed faces on `E_0` = faces incident to `v_0` = `[0,2,8,9]` | Exact combinatorial (proved §4.1) | `PROOF.md` §4.1; MC `K` cross-checks |
| Exclusion of `(0,−1),(1,+1),(1,−1),(2,+1)` | Exact Farkas/Motzkin certificates | `scripts/verify_domains.py` → `domain_check.json`, `domain_farkas.json` |
| Explicit rational interior points of `(0,+1)`, `(2,−1)`; `H_MAX` non-binding | Exact symbolic | `scripts/verify_domains.py` → `domain_check.json` |
| Exact `Proj_0`, `Proj_2` vertices and areas (`2 + 2^{3/4} − (3/2)2^{1/4}` and `1`) | Exact symbolic (`sympy`) | `scripts/verify_exact_domains_poly.py` → `exact_domain_geometry.json` |
| Exact `dH = s^{-4} du dv dh` Jacobian factor | Exact symbolic (`sympy`) | `scripts/verify_integration.py` → `integration_checks.json` |
| Disintegration Jacobian `J` formula cross-check vs `plane_jac2.J_at` | Numerical (`~1.8e-13` rel max) | `scripts/verify_integration.py` |
| 28-node inner `s` rule vs exact multilinear `|J|` integration; signed = `|J|` at nodes | Exact-at-nodes (`0.0` diff) + numerical (`~5e-16` rel) | `scripts/verify_integration.py` and runtime assert in `mp_hi_prec.py` |
| Inner `h` polynomial degree `≤ 6` and exact Lobatto weights | Analytic proof (§6) + numerical check | `PROOF.md` §6; `verify_integration.py`; `exact_domain_geometry.json` |
| Provenance triangle tiling of `Proj_0, Proj_2` | Exact `mp` area/containment certificate to `1e-81` | `scripts/verify_integration.py` → `integration_checks.json` |
| Value `0.07518211537456434249564097198905…` | Deterministic quadrature (numerical) | `scripts/deterministic_quad.py` → `deterministic_quad.json`; `logs/mp_prov_high_precision.log` |
| MC / QMC agreement | Statistical (numerical) | `scripts/verify_reduction.py`, `scripts/qmc_surface.py` |
| PSLQ negative search | Numerical heuristic evidence only | `scripts/pslq_*.py`, logs |
