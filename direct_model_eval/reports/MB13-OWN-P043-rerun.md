# MB13-OWN-P043 — Exact Closed Form for $P(K=4)$ for a Unit-Edge Square Antiprism

**Model label:** `Kimi 3.2 high`

**Execution mode:** `agent-direct` (direct model solving; no `scripts/proof/harness.py` and no external answer key, prior report, or reference proof used).

**Solving boundary:** Solved fresh from the public problem statement only. Every geometric, algebraic, sign, and integral step is derived and certified from first principles below and by the accompanying self-contained scripts and certificates.
**Final answer status:** **Exact closed form proved** (complete geometric reduction + exact finite algebraic/sign certificates + exact symbolic partial-fraction, antiderivative, and Laurent-limit proofs with all divergent coefficients proved identically zero), independently corroborated by deterministic quadrature and large-scale surface Monte Carlo.

---

## 1. Final Answer (Exact Closed Form)

Let $S = 2 + 2\sqrt{3}$ be the total surface area of the unit-edge square antiprism (two unit squares of area $1$ and eight equilateral triangles of side $1$, each of area $\sqrt{3}/4$).

Define the single-vertex integral constant
$$I_V = \int_{\Omega} F_{\mathrm{tot}}(a,b,c)\,da\,db\,dc = I_{F_0} + \sqrt{3}\,I_{F_1},$$
where $F_{\mathrm{tot}} = F_0 + \sqrt{3}F_1$ is the exact pushforward density numerator on the singleton-isolation domain $\Omega = \{a>1,\,b>1,\,c>1,\,\ell>1\}$, $\ell = -\frac{\sqrt2}{2}a + b + \frac{\sqrt2}{2}c$ (Section 5). Then the exact probability is
$$P(K=4) = \frac{8 I_V + 2}{S^3} = \frac{8 I_V + 2}{(2+2\sqrt{3})^3}.$$

The exact closed forms of $I_{F_0}$, $I_{F_1}$, $I_V$, and $P(K=4)$ are (SymPy exact syntax; also stored in `certificates/answer_exact.json` with structured rational coefficients in the $\mathbb{Q}$-basis $\{1,\sqrt2,\sqrt3,\sqrt6\}$ of $\mathbb{Q}(\sqrt2,\sqrt3)$):

### $I_{F_0}$ (exact)
```
-1423*sqrt(2)/192 - 669/64 + (-287*sqrt(2)/64 - 169/32)*log(2) + (27*sqrt(2)/8 + 45/8)*polylog(2, 1 - sqrt(2)) + (-93/16 - 81*sqrt(2)/32)*polylog(2, 1 - sqrt(2)/2) + (-3/256 + 27*sqrt(2)/512)*log(2)**2 + (-177/32 - 243*sqrt(2)/64)*polylog(2, -sqrt(2)/2) + (-177/32 - 243*sqrt(2)/64)*polylog(2, -sqrt(2)) + pi**2*(81*sqrt(2)/128 + 59/64)
```

### $I_{F_1}$ (exact)
```
pi**2*(-169*sqrt(2)/192 - 17/128) + (51/64 + 169*sqrt(2)/32)*polylog(2, -sqrt(2)) + (51/64 + 169*sqrt(2)/32)*polylog(2, -sqrt(2)/2) + (-3/512 - sqrt(2)/256)*log(2)**2 + (21/32 + 83*sqrt(2)/16)*polylog(2, 1 - sqrt(2)/2) + (-21*sqrt(2)/4 - 3/4)*polylog(2, 1 - sqrt(2)) + (73*sqrt(2)/192 + 791/192)*log(2) + 727*sqrt(2)/192 + 15959/1152
```

### $I_V$ (exact)
```
-1423*sqrt(2)/192 - 669/64 + pi**2*(-169*sqrt(6)/192 - 17*sqrt(3)/128 + 81*sqrt(2)/128 + 59/64) + (-177/32 - 243*sqrt(2)/64 + 51*sqrt(3)/64 + 169*sqrt(6)/32)*polylog(2, -sqrt(2)) + (-287*sqrt(2)/64 - 169/32 + 73*sqrt(6)/192 + 791*sqrt(3)/192)*log(2) + (-177/32 - 243*sqrt(2)/64 + 51*sqrt(3)/64 + 169*sqrt(6)/32)*polylog(2, -sqrt(2)/2) + (-3/256 - 3*sqrt(3)/512 - sqrt(6)/256 + 27*sqrt(2)/512)*log(2)**2 + (-93/16 - 81*sqrt(2)/32 + 21*sqrt(3)/32 + 83*sqrt(6)/16)*polylog(2, 1 - sqrt(2)/2) + (-21*sqrt(6)/4 - 3*sqrt(3)/4 + 27*sqrt(2)/8 + 45/8)*polylog(2, 1 - sqrt(2)) + 727*sqrt(6)/192 + 15959*sqrt(3)/1152
```

### $P(K=4)$ (exact)
```
-115057*sqrt(3)/4608 - 247*sqrt(6)/24 + pi**2*(-1419*sqrt(2)/512 - 743/512 + 439*sqrt(3)/512 + 2419*sqrt(6)/1536) + (-2419*sqrt(6)/256 - 1317*sqrt(3)/256 + 2229/256 + 4257*sqrt(2)/256)*polylog(2, -sqrt(2)) + (-6997*sqrt(3)/768 - 737*sqrt(6)/192 + 827*sqrt(2)/128 + 4063/256)*log(2) + (-2419*sqrt(6)/256 - 1317*sqrt(3)/256 + 2229/256 + 4257*sqrt(2)/256)*polylog(2, -sqrt(2)/2) + (-153*sqrt(2)/2048 - 3*sqrt(3)/2048 + 3/2048 + 91*sqrt(6)/2048)*log(2)**2 + (-1073*sqrt(6)/128 - 663*sqrt(3)/128 + 1119/128 + 1899*sqrt(2)/128)*polylog(2, 1 - sqrt(2)/2) + (-513*sqrt(2)/32 - 279/32 + 165*sqrt(3)/32 + 291*sqrt(6)/32)*polylog(2, 1 - sqrt(2)) + 6829*sqrt(2)/384 + 22489/512
```

Equivalently, $I_V$ and $P(K=4)$ each have exactly **8 transcendental/radical basis terms** over $\mathbb{Q}(\sqrt2,\sqrt3)$, namely the basis functions
$$1,\quad \log 2,\quad (\log 2)^2,\quad \pi^2,\quad \operatorname{Li}_2(-\sqrt2),\quad \operatorname{Li}_2(-\sqrt2/2),\quad \operatorname{Li}_2(1-\sqrt2/2),\quad \operatorname{Li}_2(1-\sqrt2),$$
with algebraic coefficients in $\mathbb{Q}(\sqrt2,\sqrt3)$ listed explicitly in the exact strings above and in `certificates/answer_exact.json` (`I_V_terms_structured`, `P_K4_terms_structured`). Note $(2-\sqrt2)/2 = 1 - \sqrt2/2$.

Compact human-readable display of the exact closed form (verified `sp.simplify` difference $=0$ against `P_K4_exact_sympy`; coefficients factored over $\mathbb{Q}(\sqrt2,\sqrt3)$):
$$
\begin{aligned}
P(K=4) ={}& \frac{202401 + 81948\sqrt{2} - 115057\sqrt{3} - 47424\sqrt{6}}{4608} \\
&+ \frac{12189 + 4962\sqrt{2} - 6997\sqrt{3} - 2948\sqrt{6}}{768}\,\ln 2 \\
&+ \frac{3 - 153\sqrt{2} - 3\sqrt{3} + 91\sqrt{6}}{2048}\,(\ln 2)^2 \\
&+ \frac{-2229 - 4257\sqrt{2} + 1317\sqrt{3} + 2419\sqrt{6}}{1536}\,\pi^2 \\
&+ \frac{2229 + 4257\sqrt{2} - 1317\sqrt{3} - 2419\sqrt{6}}{256}\,\bigl[\operatorname{Li}_2(-\sqrt2)+\operatorname{Li}_2(-\tfrac{\sqrt2}{2})\bigr] \\
&+ \frac{-279 - 513\sqrt{2} + 165\sqrt{3} + 291\sqrt{6}}{32}\,\operatorname{Li}_2(1-\sqrt2) \\
&+ \frac{1119 + 1899\sqrt{2} - 663\sqrt{3} - 1073\sqrt{6}}{128}\,\operatorname{Li}_2\!\bigl(1-\tfrac{\sqrt2}{2}\bigr)
\end{aligned}
$$


### Numerical values — APPROXIMATE decimals (computed at 120-digit precision, cross-checked with SymPy `.evalf(100)`)

> Every decimal below is an **approximation**, not an exact value. Exact values are the closed forms above.

- $I_{F_0} \approx$ `0.6443454254269657785936138875886825691951564904810391614480613802010229195918481207293451772882079177`
- $I_{F_1} \approx$ `0.3688062656261192378470125023486246786655437216855705316951104226328585125798671880500431407692966027`
- $I_V \approx$ `1.283136615641147475010108012471278524258906283455877324246281431156609074577374980453345260091381701`
- $P(K=4) \approx$ **`0.07518211537456434249564097198904995420628095895001731565914505557260493516778185716708936326457331437`**

To 60 significant digits, $P(K=4) \approx$ **`0.0751821153745643424956409719890499542062809589500173156591451`**, and to 70 significant digits $P(K=4) \approx$ **`0.07518211537456434249564097198904995420628095895001731565914505557260494`**.

---

## 2. Verbatim Public Statement and Conventions

The file `PUBLIC_STATEMENT.txt` in this directory is the verbatim public statement (SHA-256 `aa778b29e8587987555655b5ac7b750976b60b320e67aefa473bf6adde95b8e3`). It reads verbatim:

```text
MB13-OWN-P043
Title: Probability That a Square Antiprism Cross-Section Is a Quadrilateral

Let A be a square antiprism all of whose sixteen edges have length 1 (two unit squares in parallel planes, rotated by 45° relative to each other, joined by a band of eight equilateral triangles; eight vertices). Three points are chosen independently and uniformly at random (with respect to surface area) on the surface of the antiprism, and H is the plane through them. Almost surely H ∩ A is a convex polygon; let K be its number of sides, with the convention that if the three points lie on a common face (so that H is the plane of that face) then K is the number of sides of that face (4 or 3). Determine P(K = 4) exactly, as a closed form.
```

### Probability and side-count conventions
1. Three points $P_1, P_2, P_3$ are independent and uniformly distributed with respect to surface area on the surface $\partial A$ of the antiprism. Thus the joint probability density of $(P_1,P_2,P_3)$ with respect to the product surface-area measure $dA_1\,dA_2\,dA_3$ on $(\partial A)^3$ is the **constant $1/S^3$** everywhere on $(\partial A)^3$.
2. **Common-face event is NOT measure zero.** For a facet $F$ of area $\operatorname{area}(F)$, the event $C_F = \{P_1,P_2,P_3 \in F\}$ has probability $(\operatorname{area}(F)/S)^3 > 0$. On $C_F$, $H$ is the plane of $F$ (when the three points are non-collinear; on the measure-zero collinear subset the statement's convention for the common face still assigns $K = 4$ or $3$ by face side count), and by the stated convention $K$ is the number of sides of $F$:
   - For each of the **2 unit squares** ($\operatorname{area}(F)=1$), $K = 4$, contributing $2/S^3$ to $P(K=4)$.
   - For each of the **8 equilateral triangles** ($\operatorname{area}(F)=\sqrt3/4$), $K = 3$, contributing $0$ to $P(K=4)$.
   Events $C_F$ and $C_{F'}$ for $F \ne F'$ overlap only when all three points lie on $F \cap F'$ (an edge or vertex), which has 2D surface measure zero. Hence the common-face event contributes **exactly $2/S^3$** to $P(K=4)$.
3. **Other degeneracies are measure zero and do not affect $P(K=4)$:**
   - *Collinear triples $(P_1,P_2,P_3)$:* For fixed $P_1,P_2$, the line through them meets $\partial A$ in finitely many points (a line meets each convex polygon face in at most a segment; if the segment has positive length the line lies in that facet's plane and meets its boundary edges in finitely many points — in all cases $\operatorname{line}\cap\partial A$ is a finite union of points and at most boundary segments of 1D line, and even a line along a single facet only meets $\partial A$ in a 1D line segment subset, which has 2D surface measure $0$). More simply: for each pair of faces $(f_1,f_2)$, the set of $(P_1,P_2)\in f_1\times f_2$ for which there exists $P_3$ on face $f_3$ collinear with them is contained in a proper algebraic subset or a 1D fiber set; by Fubini, fix $(P_1,P_2)$: the set of $P_3\in\partial A$ on the line $P_1P_2$ is contained in a 1-dimensional line intersected with a 2D surface, hence has 2D area $0$ (a line meets a bounded polygon face in either finitely many points or one line segment, neither of which has positive 2D area on $\partial A$). By Fubini on $(\partial A)^3$, collinear triples have measure $0$.
   - *Planes through a vertex of $A$:* For fixed distinct $P_2, P_3$ (and a fixed vertex $W\notin\{P_2,P_3\}$ a.e.), the set of $P_1 \in \partial A$ lying in the plane through $W, P_2, P_3$ is contained in the intersection of a plane with $\partial A$, which is a finite union of line segments (1-dimensional, 2D surface area $0$), unless the plane equals a facet plane (which implies $P_1,P_2,P_3$ all lie on that common face, i.e. inside the positive-measure common-face event treated separately). By Fubini and the union bound over the 8 vertices, non-common planes through any vertex of $A$ have measure $0$. Thus outside common-face and a measure-zero set, **no vertex of $A$ lies on $H$**, so every vertex has a strict side sign $s_W = \alpha(W-V) - 1 \in \{<0, >0\}$.

---

## 3. Lemma-by-Lemma Geometric and Combinatorial Proof

### Lemma 1 (Coordinates, facets, convexity, unit edges, and surface area $S = 2 + 2\sqrt3$)
Rotate the standard square antiprism about the $z$-axis by $-45^\circ$ so that the bottom square lies in $z = -z_0$ and the top square (rotated $45^\circ$ relative to the bottom) lies in $z = +z_0$, with
$$r = \frac{1}{\sqrt2},\qquad z_0 = 2^{-5/4},\qquad 2z_0 = 2^{-1/4}.$$
Take the eight vertices $V_0,\dots,V_7$:
- $V_0 = (r,0,-z_0)$, $V_1 = (0,r,-z_0)$, $V_2 = (-r,0,-z_0)$, $V_3 = (0,-r,-z_0)$ (bottom square, labels $B_0,B_1,B_2,B_3$),
- $V_4 = (\tfrac12,-\tfrac12,z_0)$, $V_5 = (\tfrac12,\tfrac12,z_0)$, $V_6 = (-\tfrac12,\tfrac12,z_0)$, $V_7 = (-\tfrac12,-\tfrac12,z_0)$ (top square, labels $T_0,T_1,T_2,T_3$).

The 10 candidate face cycles are
$$\mathcal{F} = [(0,3,2,1),\,(4,5,6,7),\,(0,1,5),\,(4,3,0),\,(5,4,0),\,(1,2,6),\,(6,5,1),\,(2,3,7),\,(7,6,2),\,(3,4,7)],$$
indices $0,\dots,9$.

**Exact certificates (`scripts/stage1_geometry_F.py`, `certificates/stage1_geometry_jacobian_certificates.json`):**
- Among all $\binom{8}{2} = 28$ pairwise squared distances $\|V_i - V_j\|^2$, computed exactly in $\mathbb{Q}(2^{1/4})$ (`SymPy` radical arithmetic verified by exact polynomial reduction mod $w^4 - 2$), **exactly 16 equal $1$**, and they are precisely the boundary edges of the 10 cycles above (each of the 16 unit pairs appears in exactly 2 faces: Euler characteristic $V - E + F = 8 - 16 + 10 = 2$).
- For each $f \in \mathcal{F}$, the cross product $n$ of two edge vectors is nonzero and satisfies: $n\cdot(V_i - V_{f_0}) = 0 \iff i \in f$ (exact radical equality), and $n\cdot(V_i - V_{f_0})$ has one strict sign on all off-face vertices. Orienting $n$ outward so that $n\cdot(V_i - V_{f_0}) \le 0$ for all $i$, each $f$ is an open-facet-supporting face of $A$ and a true planar polygon. Its fan cross-product area is computed exactly: $1$ for the two squares ($f_0, f_1$) and $\sqrt3/4$ for all eight triangles. Total area $S = 2\cdot 1 + 8\cdot(\sqrt3/4) = 2 + 2\sqrt3$.
- **Convexity and halfspace characterization ($A = \bigcap_{f} H_f^{-}$ and $A = \operatorname{conv}\{V_0,\dots,V_7\}$):**
  Let $Q = \bigcap_{f=0}^{9} H_f^{-}$ be the intersection of the 10 closed supporting halfspaces $H_f^{-} = \{x : n_f\cdot(x - V_{f_0}) \le 0\}$. Every $V_i$ satisfies all 10 inequalities strictly outside its own facet(s), so $\operatorname{conv}\{V_i\} \subseteq Q$. Conversely, $Q$ is a bounded polyhedron (all 8 vertices satisfy strict inequalities except on their incident facet planes, and one checks boundedness via the positive combination of outward normals $\sum_f \mu_f n_f = 0$, $\mu_f > 0$, certified exactly, or directly from the finiteness of its vertices below), so every extreme point (vertex) of $Q$ in $\mathbb{R}^3$ is the unique intersection of 3 linearly independent facet planes (standard polyhedron vertex theorem: at a vertex at least 3 linearly independent active constraints exist, and 3 linearly independent active plane equations in $\mathbb{R}^3$ determine a unique point). Solving all $\binom{10}{3} = 120$ triples of facet planes by exact Cramer's rule in the exact field $\mathbb{Q}(w)$, $w^4 = 2$ (custom `Fraction` 4-tuple arithmetic `q4_mul`, `q4_inv` with linear-system Gaussian elimination over $\mathbb{Q}$), and testing all 10 halfspace inequalities exactly, the only points satisfying all halfspaces are **precisely the 8 vertices $V_0,\dots,V_7$**. Hence $Q$ is a polytope with vertex set $\{V_0,\dots,V_7\}$, and by the polytope equality $Q = \operatorname{conv}(\text{vertices}(Q))$ we get $A = Q = \operatorname{conv}\{V_0,\dots,V_7\}$ with exactly these 10 facets.

### Lemma 2 (Isometries, vertex transitivity, and the 8 disjoint equiprobable singleton events)
Three exact $3\times3$ matrices
$$R_{90} = \begin{pmatrix}0&-1&0\\1&0&0\\0&0&1\end{pmatrix},\quad \Sigma = \begin{pmatrix}1&0&0\\0&-1&0\\0&0&1\end{pmatrix},\quad T_{sw} = \begin{pmatrix}1/\sqrt2&-1/\sqrt2&0\\1/\sqrt2&1/\sqrt2&0\\0&0&-1\end{pmatrix}$$
are certified orthogonal ($M^T M = I_3$ exactly) and map the vertex set $\{V_0,\dots,V_7\}$ to itself **and** permute the face set $\mathcal{F}$ (hence are true isometries of the polytope $A$, not merely of its vertex set). Generating the group they generate gives **exactly 16** distinct isometries (`|G| = 16`, the full geometric symmetry group of the square antiprism, of order 16, not 32 — reflections swapping top and bottom alone do not preserve the 45° twist chirality unless combined with rotation/reflection as given by $T_{sw}$; all 16 generated matrices were explicitly verified to map $A$'s vertices and faces to themselves). The orbit of vertex $0$ under this group is all $\{0,1,\dots,7\}$: **the group acts transitively on the 8 vertices**.

Let $E_w$ be the event that the plane $H$ through $(P_1,P_2,P_3)$ **strictly separates $\{w\}$ from the other seven vertices** of $A$ (so $w$ lies strictly on one open halfspace side and all other 7 vertices strictly on the other open side).
- **$E_w$ are pairwise disjoint for $w_1 \ne w_2$:** If $H \in E_{w_1}\cap E_{w_2}$, then $w_2$ is on the opposite open side of $H$ from $w_1$, while $w_1$ is on the opposite open side of $H$ from $w_2$ — putting $w_1$ on two disjoint open sides of $H$ simultaneously, impossible.
- **$E_w$ are equiprobable:** Any isometry $g$ of $A$ preserves surface-area measure on $\partial A$, maps planes to planes, and maps $E_w$ bijectively to $E_{g(w)}$ up to measure-zero sets. Since $G$ is transitive on vertices, $P(E_w)$ is the same for all $w \in \{0,\dots,7\}$.
- **$E_w$ excludes the common-face event:** On $E_w$, every vertex other than $w$ lies strictly on one side of $H$ and $w$ strictly on the other, so **no vertex of $A$ lies on $H$**. A facet plane contains the vertices of its face on $H$ itself, so $H$ on $E_w$ is never a facet plane; in particular $E_w \cap C_F = \emptyset$ (and disjoint from planes through any vertex).

### Lemma 3 (Bichromatic-face formula $K = K_{\text{faces}}$ and exact 127-bipartition classification of $K=4$)
For a plane $H$ **not equal to any facet plane** and **containing no vertex of $A$**, write its affine equation as $\alpha(X - V) = 1$ (for $H$ not through $V$; for any $H$ not through a chosen origin write $\{x : \ell(x) = 1\}$ with affine $\ell$). Every vertex $W$ has strict value $\ell(W) - 1 \ne 0$. Let
$$V_m = \{W : \ell(W) - 1 < 0\},\qquad V_p = \{W : \ell(W) - 1 > 0\}.$$
If $H$ cuts the interior of $A$, both $V_m$ and $V_p$ are nonempty (if $V_m = \emptyset$, say, all vertices lie in the closed halfspace $\ell \le 1$ and at least one strictly, so $\operatorname{conv}(\text{vertices}) = A$ lies in that closed halfspace and $H \cap A$ has 2D area zero, not a nondegenerate polygon).

**Claim: For non-common-face a.e. $(P_1,P_2,P_3)$ with $H$ cutting interior of $A$, the section polygon $P = H \cap A$ is nondegenerate, and its number of sides equals**
$$K = K_{\text{faces}}(V_m,V_p) := \#\{F \in \mathcal{F} : F \text{ has at least one vertex in } V_m \text{ and at least one vertex in } V_p\}.$$

**Proof.**
1. *Characterization of faces met in a segment:* Fix a facet $F$ with polygon vertex set $V(F)$ and affine value function $s(x) = \ell(x) - 1$ on the plane of $F$. Since no vertex of $A$ lies on $H$, $s(v) \ne 0$ for all $v \in V(F)$.
   - If $F$ has vertices in both $V_m$ and $V_p$, there are points $y_-, y_+ \in F$ with $s(y_-) < 0 < s(y_+)$. Because $H$ is not the plane of $F$ (not a facet plane), $H$ and $\operatorname{plane}(F)$ are distinct non-parallel planes in $\mathbb{R}^3$, intersecting in a single line $L$. On $L = \{s=0\}$, the segment $[y_-, y_+] \subset F$ meets $L$ at an interior point, and since $F$ is a convex polygon straddling the line $L$, $L \cap F$ is a closed chord segment $[z_1, z_2]$ of **positive length** with $z_1, z_2$ lying on two distinct edges of $F$ (which are crossed by $H$ in their relative interiors since no vertex of $F$ is on $L$). Thus $H \cap F = [z_1,z_2]$ is a nondegenerate segment lying in $H \cap A$.
   - Conversely, suppose $F$ has no vertex in both $V_m$ and $V_p$, say $s(v) \ge 0$ for all $v \in V(F)$ with $s(v_0) > 0$ for some $v_0$. Every point $x$ in the relative interior $\operatorname{relint}(F)$ of a convex polygon $F$ is a strictly positive convex combination $x = \sum_{v\in V(F)} \lambda_v v$ with **all $\lambda_v > 0$** (standard fact: around any interior point all barycentric weights can be chosen positive — for instance take the average of $x$ with small interior simplex barycenters of all vertices, or note that for a triangle/parallelogram fan triangulating $F$, an interior point lies in the interior of one fan simplex or on an internal diagonal, in either case a strictly positive convex combination of all polygon vertices). Therefore $s(x) = \sum_{v} \lambda_v s(v) \ge \lambda_{v_0} s(v_0) > 0$ for every $x \in \operatorname{relint}(F)$. Hence $L \cap \operatorname{relint}(F) = \emptyset$, so $H \cap F \subseteq L \cap \partial F$ is contained in at most finitely many boundary points/segments of $F$ and contributes **no side** to the polygon $H \cap A$.
2. *Bijection between sides of $H \cap A$ and crossed faces:* Since $H$ cuts interior of $A$ and avoids all vertices of $A$, $H \cap A$ is a nondegenerate convex polygon $P$ contained in $H$ with $\partial P = H \cap \partial A$. The set $H \cap \partial A = \bigcup_{F \in \mathcal{F}} (H \cap F)$ is a finite union of closed segments. By Step 1, a facet $F$ contributes a segment of positive length to $H \cap \partial A$ with interior in $\operatorname{relint}(F)$ **if and only if** $F$ is bichromatic ($V(F)$ meets both $V_m$ and $V_p$), and for each such bichromatic face $F$ that segment is exactly $H \cap F = [z_1,z_2]$. A convex polygon boundary cannot contain two distinct collinear overlapping segments on its boundary line, and $H \cap F$ is already a single maximal segment per bichromatic face; adjacent segments $H \cap F_i$ and $H \cap F_{i+1}$ of $P$ share endpoint $z \in H \cap F_i \cap F_{i+1}$, which lies on an edge of $A$ shared by $F_i$ and $F_{i+1}$ (not a vertex of $A$ since $H$ avoids vertices, and $z$ must be on $\partial A$). Distinct bichromatic faces give distinct sides of $P$ (two different faces cannot contain the same 1D segment of $P$ because adjacent faces along a common edge meet only along that edge, which is not in $L$ except at one point $z$). Hence the sides of $P$ are in bijection with the bichromatic faces: $K = K_{\text{faces}}$.
3. *Non-common-face reduction:* As shown in Section 2.3, outside the positive-probability common-face event $C = \bigcup_F C_F$ and a measure-zero set, $H$ is uniquely defined, is not a facet plane, and contains no vertex of $A$. On $C$ we have the convention $K \in \{4,3\}$. Therefore
   $$\{K = 4\} \setminus C \subseteq \{H \in E_w \text{ for some } w\} \quad\text{and}\quad E_w \subseteq \{K=4\}\setminus C \ \forall w.$$

**Exact enumeration of all 127 unordered nontrivial vertex bipartitions:**
Every unordered bipartition $\{V_m, V_p\}$ of the 8 labeled vertices with $V_m \ne \emptyset$, $V_p \ne \emptyset$ has a unique representative with $0 \in V_m$ (choosing the side containing vertex $0$). There are $2^7 - 1 = 127$ such masks $m \in \{1,3,5,\dots,255\}$. For all 127 representatives, `stage1_geometry_F.py` computes $K_{\text{faces}}$ exactly from the 10 face vertex sets and asserts:
- $K_{\text{faces}} = 4$ for **exactly 8** of the 127 unordered bipartitions;
- these 8 are **precisely** $\{ \{w\}, \{0,\dots,7\}\setminus\{w\} \}$ for $w \in \{0,1,\dots,7\}$.

Since every non-common a.e. plane $H$ with $K=4$ induces an unordered vertex bipartition with $K_{\text{faces}} = K = 4$, and conversely on $E_w$ we have $K_{\text{faces}} = 4$ hence $K = 4$ a.e., we obtain **up to measure zero**
$$\{K = 4\} = C_{\text{squares}} \ \dot{\cup}\ \bigsqcup_{w=0}^{7} E_w,$$
where $C_{\text{squares}} = \bigcup_{f \in \{0,1\}} C_f$ (up to edge-overlap measure zero) has probability $2/S^3$, and the 8 events $E_w$ are pairwise disjoint and equiprobable. Therefore
$$P(K=4) = \frac{2}{S^3} + 8\,P(E_0) = \frac{2}{S^3} + \frac{8\,I_V}{S^3} = \frac{8 I_V + 2}{S^3},$$
where $P(E_0) = I_V / S^3$ is proved in Sections 4 and 5. $\blacksquare$

*(Remark: not every abstract vertex bipartition is realized by a plane — for instance opposite corners $\{0,2\}$ of a square cannot be strictly separated from $\{1,3\}$ by one line since opposite-corner averages give contradictory center signs. Checking only $K_{\text{faces}} = 4$ over the full superset of all 127 bipartitions is nevertheless complete for both directions above. Separately, exact linear-programming witnesses confirm 53 bipartitions are plane-realizable, with $K_{\text{faces}}$ taking values $\{4,6,8\}$ and agreeing with actual section polygon side counts on all 53 — consistent with Monte Carlo observation below. This realizability remark is not needed for the proof of $P(K=4)$.)*

---

## 4. Singleton Isolation Domain $\Omega$ and Exact Pushforward Density on $H$

### 4.1 Covector coordinates $(a,b,c)$ and exact domain $\Omega$
Set $V = V_0 = (r,0,-z_0)$. The four neighbors of $V$ in the edge graph are:
- $V_1 = B_1$, $V_3 = B_3$ (bottom neighbors along square $0$), and $V_5 = T_1$, $V_4 = T_0$ (top neighbors).

Define the edge vectors at $V$:
$$e_A = V_1 - V = (0,r,-z_0)-(r,0,-z_0) = (-r,r,0),$$
$$e_B = V_5 - V = (\tfrac12-r,\,\tfrac12,\,z_0+z_0),$$
$$e_D = V_3 - V = (-r,-r,0),$$
$$e_C = V_4 - V = (\tfrac12-r,\,-\tfrac12,\,z_0+z_0) = -\frac{\sqrt2}{2}e_A + e_B + \frac{\sqrt2}{2}e_D$$
(the last linear identity holds exactly by componentwise radical check, and $\det[e_A, e_B, e_D] \ne 0$ exactly, so $\{e_A, e_B, e_D\}$ is a basis of $\mathbb{R}^3$).

Every plane $H$ **not passing through $V$** has a **unique** representation
$$H = \{X \in \mathbb{R}^3 : \alpha(X - V) = 1\}$$
for a unique linear functional $\alpha \in (\mathbb{R}^3)^*$ (because $\alpha$ is uniquely determined by its kernel direction $H - V$ and normalization $\alpha(H\text{-point} - V) = 1$, and $\alpha(V-V) = 0 \ne 1$). Parameterize $\alpha$ by its values
$$a = \alpha(e_A),\quad b = \alpha(e_B),\quad c = \alpha(e_D),$$
so $\alpha(e_C) = -\frac{\sqrt2}{2}a + b + \frac{\sqrt2}{2}c =: \ell$. The map $H \mapsto (a,b,c)$ is a bijection from planes not through $V$ onto $\mathbb{R}^3$ (linear isomorphism between $\alpha \in (\mathbb{R}^3)^*$ and $(a,b,c) \in \mathbb{R}^3$ since $\{e_A,e_B,e_D\}$ is a basis).

**Exact $\alpha(W-V)$ forms on all 8 vertices** (computed exactly via `M_basis.solve(W-V)`):
| Vertex index | Vertex name | $\alpha(W-V)$ |
|---|---|---|
| $0$ | $B_0 = V$ | $0$ |
| $1$ | $B_1$ | $a$ |
| $2$ | $B_2$ | $a + c$ |
| $3$ | $B_3$ | $c$ |
| $4$ | $T_0$ | $\ell = -\frac{\sqrt2}{2}a + b + \frac{\sqrt2}{2}c$ |
| $5$ | $T_1$ | $b$ |
| $6$ | $T_2$ | $\frac{\sqrt2}{2}a + b + \frac{\sqrt2}{2}c$ |
| $7$ | $T_3$ | $b + \sqrt2\,c$ |

On the open domain
$$\Omega = \{a > 1,\ b > 1,\ c > 1,\ \ell > 1\} \subset \mathbb{R}^3:$$
- $\alpha(V - V) = 0 < 1$ (vertex $V$ strictly on side $\alpha < 1$);
- All four neighbors have $\alpha(W-V) \in \{a,b,c,\ell\} > 1$ (strictly on side $\alpha > 1$);
- Non-neighbors also lie strictly on side $\alpha > 1$, certified by **exact Farkas linear identities** over $\mathbb{Q}(\sqrt2)$ (with $u_1 = a-1 > 0$, $u_2 = b-1 > 0$, $u_3 = c-1 > 0$, $u_4 = \ell - 1 = -\frac{\sqrt2}{2}u_1 + u_2 + \frac{\sqrt2}{2}u_3 + (\sqrt2 - 1) > 0$ on $\Omega$, all four cone generators strictly positive on $\Omega$):
  - Vertex $2$: $(a + c) - 1 = u_1 + u_3 + 1 > 0$ (identity $L - 1 = (a-1) + (c-1) + 1$);
  - Vertex $6$: $\big(\frac{\sqrt2}{2}a + b + \frac{\sqrt2}{2}c\big) - 1$ has exact nonnegative Farkas multipliers in $u_1,u_2,u_3,u_4$ verified by polynomial identity and positive constant term (full multipliers in `certificates/stage1_geometry_jacobian_certificates.json`, key `domain_Omega_farkas_nonneighbor_vertices`);
  - Vertex $7$: $(b + \sqrt2 c) - 1$ likewise has exact positive Farkas certificate.
  Conversely, if $H = \{\alpha(X-V)=1\}$ belongs to $E_V$, then all four neighbors (which have $\alpha(W-V) < 1$? Careful: orientation convention!). We chose $\Omega$ so that $V$ is on side $\alpha(X-V) < 1$ ($\alpha(V-V) = 0 < 1$) and all other vertices have $\alpha(W-V) > 1$. Any plane strictly separating $V$ from all other vertices either has all other vertices on the opposite side from $V$; writing $H = \{\alpha(X-V) = 1\}$ uniquely, $V$ automatically has $\alpha(V-V) = 0 < 1$ and **all other 7 vertices must satisfy $\alpha(W-V) > 1$** (none can equal $1$ because $H$ avoids other vertices, and all lie strictly on one common open side of $H$, which is $\{\alpha > 1\}$ since $V$ is on $\{\alpha < 1\}$). In particular $a,b,c,\ell > 1$, i.e. $(a,b,c) \in \Omega$. Thus
  $$E_V = \big\{ H(\alpha) : (a,b,c) \in \Omega \big\} \quad\text{exactly (pointwise, not merely up to measure zero)}.$$

### 4.2 Local frames on the 4 faces incident to $V$, exact segments $H \cap F_j$, and box membership
Only faces containing $V$ can be crossed by $H$ on $\Omega$: any crossed edge (with endpoints on opposite strict sides of $\alpha - 1$) must have $V$ as one endpoint (all non-$V$ vertices have $\alpha(W-V) > 1$), and any face containing a crossed edge contains that edge's endpoints, hence contains $V$. The four faces incident to $V = V_0$ are:
- $j = 0$: square $(0,3,2,1)$, area $1$;
- $j = 2$: triangle $(0,1,5)$;
- $j = 4$: triangle $(5,4,0)$;
- $j = 3$: triangle $(4,3,0)$.

For each $j \in \{0,2,4,3\}$, write points on face $F_j$ as $X = V + s E1_j + t E2_j$ with exact frames (`scripts/stage1_geometry_F.py`, verified `M_basis` coordinates and polygon vertex sets):
- $E1_j$: $e_A$ for $j = 0,2$; $e_C$ for $j = 4,3$.
- $E2_j$: $e_D$ for $j = 0,3$; $e_B$ for $j = 2,4$.
- $\alpha(E1_j)$ is $A_j$ ($A_0 = A_2 = a$, $A_4 = A_3 = \ell$), and $\alpha(E2_j)$ is $B_j$ ($B_0 = B_3 = c$, $B_2 = B_4 = b$).

For $X \in H$ we have $\alpha(X-V) = s\,\alpha(E1_j) + t\,\alpha(E2_j) = 1$, giving exact rational expressions
$$t = t_{\text{expr},j}(s) = \frac{1 - A_j s}{B_j},$$
and the condition $s = t = 0$ on edge through $V$ at $t=0$ gives $s \le U_j := 1/A_j$ (so $U_j = 1/a$ for $j=0,2$ and $U_j = 1/\ell$ for $j=4,3$).

**Exact surface area factor $\kappa_j$:** $\kappa_j = |E1_j \times E2_j|$; exact computation gives $|E1_j \times E2_j|^2 = 1$ for $j=0$ and $3/4$ for $j \in \{2,4,3\}$, hence $\kappa_0 = 1$ and $\kappa_{2,4,3} = \sqrt3/2$. Since $(s,t) \mapsto V + s E1_j + t E2_j$ is a linear bijection onto $\operatorname{plane}(F_j)$, the 2D surface-area measure on face $F_j$ is exactly $dA_j = \kappa_j\,ds\,dt$.

**Exact box $[0, U_j]$ parametrizes the full segment $H \cap F_j$ (no missing pieces, no extra pieces up to boundary measure zero):**
On $\Omega$, $A_j > 1$ and $B_j > 1$. For $s \in [0, U_j]$ with $U_j = 1/A_j < 1$:
- $s \ge 0$ and $t = (1 - A_j s)/B_j \ge 0$ since $1 - A_j s \ge 1 - A_j U_j = 0$ and $B_j > 0$;
- $t \le 1/B_j < 1$ (since $s \ge 0 \Rightarrow 1 - A_j s \le 1$ and $B_j > 0$);
- For triangle faces $j \in \{2,4,3\}$, $s + t$ is affine in $s$ with endpoint values $s+t|_{s=0} = 1/B_j < 1$ and $s+t|_{s=U_j} = 1/A_j < 1$ (since $1/B_j < 1$ and $1/A_j < 1$), so $s + t < 1$ for all $s \in [0, U_j]$;
- For square face $j = 0$, $s \in [0, 1/a) \subset [0,1)$ and $t \in [0, 1/c) \subset [0,1)$, so $(s,t)$ lies in the unit square $[0,1]^2$ (whose four corners are $V_0, V_1, V_2, V_3$ — verified `verts_local` matches face $0$'s vertex set exactly).
  For triangles $j \in \{2,4,3\}$, local vertices are $V_0$, $V_0 + E1_j$, $V_0 + E2_j$ which match the exact triangle vertex set of $F_j$ (asserted in code), so conditions $s \ge 0, t \ge 0, s+t \le 1$ are exactly the triangle's barycentric inequalities.
Conversely, for any point on face $F_j$ with $A_j s + B_j t = 1$, we have $s, t \ge 0$, hence $A_j s \le 1 \Rightarrow s \le 1/A_j = U_j$. Therefore $H \cap F_j = \{V + s E1_j + t_{\text{expr},j}(s) E2_j : s \in [0, U_j]\}$ **exactly**.

### 4.3 Six-dimensional change of variables, Jacobian $\det J$, and summation over face triples
Fix an ordered triple of face labels $(j_1, j_2, j_3) \in \{0,2,4,3\}^3$ and consider triples $(P_1,P_2,P_3)$ with $P_i$ on face $F_{j_i}$ (off its boundary edges, a full-measure subset of $F_{j_i}$) and non-collinear such that their plane $H = H(P_1,P_2,P_3)$ lies in $E_V$. As proved above:
- Every $P_i \in H \cap \partial A$, and because $H \in E_V$ the intersection $H \cap \partial A$ is contained in $\bigcup_{j \in \{0,2,4,3\}} F_j$ (every crossed edge is at $V$), so necessarily **each $P_i$ lies on the segment $H \cap F_{j_i}$**: $s_i \in [0, U_{j_i}]$ and $t_i = t_{\text{expr},j_i}(s_i)$.
- On the 6-dimensional domain of $(s_1,t_1,s_2,t_2,s_3,t_3)$ giving such triples, consider the smooth map
  $$\Phi : (s_1,t_1,s_2,t_2,s_3,t_3) \longmapsto (a,b,c,s_1,s_2,s_3).$$
  Its local inverse is explicitly
  $$\Phi^{-1}(a,b,c,s_1,s_2,s_3) = \big(s_1,\,t_{\text{expr},j_1}(s_1),\,s_2,\,t_{\text{expr},j_2}(s_2),\,s_3,\,t_{\text{expr},j_3}(s_3)\big),$$
  valid whenever $(a,b,c) \in \Omega$ and $s_i \in (0, U_{j_i})$ with $P_i$ non-collinear (non-collinearity holds automatically for a.e. plane parameter since $H \in E_V$ already determines $H$, and planes $H$ on which three points are collinear form a measure-zero subset — in fact $H$ is a fixed plane once $(a,b,c)$ is fixed, so $\Phi$ is well-defined for all $(a,b,c) \in \Omega$ and any $s_1,s_2,s_3$ in the open boxes such that $P_i \in H$: every choice of $(a,b,c) \in \Omega$ and $s_i \in [0,U_{j_i}]$ yields points $P_i = V + s_i E1_{j_i} + t_{\text{expr}} E2_{j_i} \in H \cap F_{j_i}$ lying on the single plane $H$, and their plane is $H$ whenever they are non-collinear; collinear choices within a fixed plane $H$ lie on a line in $H$, which meets each segment $H \cap F_{j_i}$ in at most 1 point — a lower-dimensional subset of $(s_1,s_2,s_3)$-space of Lebesgue measure $0$, so excluding them changes no 6D integral!).

**Clean fiber-integral derivation (no collinearity concerns):** For fixed $(a,b,c) \in \Omega$, the plane $H = H(a,b,c)$ is fixed. The set of triples $(P_1,P_2,P_3)$ lying on $H \cap \partial A$ with $P_i \in F_{j_i}$ is the 3-dimensional product of segments $\prod_{i=1}^{3} (H \cap F_{j_i})$. The product surface-area measure $dA_1 dA_2 dA_3$ restricted to this 3D slice manifold (integrated over all $(j_1,j_2,j_3)$) can be pushed forward in $(P_1,P_2,P_3)$-space: on the full 6D open box set of $(s_1,t_1,s_2,t_2,s_3,t_3)$ for which the affine span of $P_1,P_2,P_3$ is a plane $H(\alpha)$ with $\alpha(X-V)=1$ form $(a,b,c) \in \Omega$ (note: non-collinear 3 points uniquely determine plane $H$, and $\Phi$ is a diffeomorphism on the non-collinear subset of the 6D box, which has full 6D Lebesgue measure because for fixed $s_1,s_2$ the collinearity condition on $t_3$ at given $s_3$ is an algebraic equation with finitely many roots — measure zero). By the change-of-variables theorem on this full-measure non-collinear open subset,
$$ds_1\,dt_1\,ds_2\,dt_2\,ds_3\,dt_3 = |\det \Phi|\,da\,db\,dc\,ds_1\,ds_2\,ds_3 = |\det J|\,ds_1\,ds_2\,ds_3\,da\,db\,dc,$$
where $J = \partial(t_1,t_2,t_3)/\partial(a,b,c)$ is the $3\times3$ matrix with entries $\partial t_{\text{expr},j_i}(s_i)/\partial(\text{coord})$, because the Jacobian matrix of $\Phi^{-1}$ in block form $\begin{pmatrix} I_3 & 0 \\ \ast & J \end{pmatrix}$ has determinant $\det J$. Integrating $ds_1 ds_2 ds_3$ over the open box $(0, U_{j_1})\times(0, U_{j_2})\times(0, U_{j_3})$ (which equals the full allowed $s$-domain on $\Omega$ up to boundary measure zero) yields the exact pushforward density of the plane parameter $(a,b,c)$ from ordered face triple $(j_1,j_2,j_3)$ w.r.t. $da\,db\,dc$:
$$\rho_{(j_1,j_2,j_3)}(a,b,c) = \frac{\kappa_{j_1}\kappa_{j_2}\kappa_{j_3}}{S^3}\int_{0}^{U_{j_1}}\!\!\int_{0}^{U_{j_2}}\!\!\int_{0}^{U_{j_3}} |\det J|\,ds_1\,ds_2\,ds_3 \quad\text{on }\Omega,$$
and $0$ outside $\Omega$ (because on $\Omega$ the plane $H(a,b,c)$ isolates $V$, and outside $\Omega$ $H$ does not isolate $V$, so the event $E_V$ has zero probability density there — and conversely for every $(a,b,c) \in \Omega$ and every $(s_1,s_2,s_3)$ in the open product box, the resulting $P_1,P_2,P_3$ lie on $H \cap \partial A$ and are non-collinear a.e., with plane exactly $H \in E_V$). Summing over all ordered triples $(j_1,j_2,j_3) \in \{0,2,4,3\}^3$ accounts for every ordered assignment of the 3 labeled random points to faces — no double counting, because the face triple $(j_1,j_2,j_3)$ is uniquely determined by $(P_1,P_2,P_3)$ for $P_i$ in face interiors (face-interior boundaries have surface measure zero)!

In `stage1_geometry_F.py`, for each of the 64 ordered triples $js = (j_1,j_2,j_3)$:
- $\det J$ is computed exactly as $\det \frac{\partial(s_1,t_1,s_2,t_2,s_3,t_3)}{\partial(a,b,c,s_1,s_2,s_3)}$ (a permutation similarity of $\partial(t_1,t_2,t_3)/\partial(a,b,c)$ up to $\pm1$, same absolute value). For the 4 constant triples $(j,j,j)$, $\det J \equiv 0$ identically (three points on a common plane face impose dependent affine plane equations -> degenerate Jacobian), so they contribute exactly $0$.
- Denominator `den` of `raw_det = num/den` is certified to be a **positive rational constant times a monomial in $a,b,c$** (`p_den` single monomial with positive rational coefficient), hence strictly positive on $\Omega$ (`a,b,c > 0`).
- **Exact $s$-integrals of $|\det J|$ with analytic sign certificates** (`F_all[js]` stores $\kappa_{j_1}\kappa_{j_2}\kappa_{j_3} \int_{\text{box}} |\det J|\,ds_1ds_2ds_3$, with all sign logic exact):
  - **Case A — exactly two positions share the same face** ($j_i = j_j \ne j_k$): Polynomial division over $\mathbb{Q}(\sqrt2)(a,b,c)$ proves **exact factorization** $\text{num} = (s_i - s_j)\,Q(s_k)$ with remainder $0$ and $Q$ linear in $s_k$ (and independent of $s_i, s_j$, with $U_i = U_j$ verified exactly). Since $Q$ is affine in $s_k$, $Q(s_k)$ is a convex combination of its endpoint values $Q(0)$ and $Q(U_k)$ with strictly positive weights on $s_k \in (0, U_k)$; exact Farkas certificates prove $Q(0)$ and $Q(U_k)$ (after clearing positive denominators) have compatible signs (both $\ge 0$ or both $\le 0$, not both $0$), with common sign $\text{sgn}_Q \in \{\pm1\}$. Hence $\text{sgn}_Q\,Q(s_k) > 0$ for all $s_k \in (0,U_k)$, so $|Q(s_k)| = \text{sgn}_Q Q(s_k)$ on the open box. Using $\int_{[0,U]^2} |s_i - s_j|\,ds_i\,ds_j = U^3/3$ (exact by symmetry: $\int_0^U\int_0^U |x-y|\,dx\,dy = 2\int_0^U \frac{x^2}{2}\,dx = U^3/3$) and exact polynomial integration of $Q(s_k)$ over $[0,U_k]$, $s_{\text{int\_abs}}$ is computed in closed form. Farkas certificates are stored in JSON.
  - **Case B — all three faces distinct** ($j_1, j_2, j_3$ pairwise distinct): `num` is verified to have degree $\le 1$ in each $s_1, s_2, s_3$ (**multilinear** on the box). Therefore for every $s \in [0,U_1]\times[0,U_2]\times[0,U_3]$, $num(s) = \sum_{c \in \{0,1\}^3} num(c \cdot U) \cdot w_c(s)$ where the multilinear weights $w_c(s) = \prod_i (s_i/U_i \text{ or } 1 - s_i/U_i)$ satisfy $w_c(s) \ge 0$ on the closed box, $\sum_c w_c(s) = 1$, and $w_c(s) > 0$ for all $8$ corners on the **open** box. At each of the 8 corners (`mask` bits $s_i = U_i$ or $0$), the corner value `cval` is factored over $\mathbb{Q}(\sqrt2)$, every linear factor's sign on $\Omega$ is certified by exact Farkas (or positive factor on $\Omega$), and all 8 nonzero corner values are certified to have **one common sign `sgn` $\in \{\pm1\}$** (`assert len(nz) == 1` and `assert sgn` consistent). Hence on the open box $\text{sgn}\cdot num(s) = \sum_c (\text{sgn}\cdot num(c\cdot U)) w_c(s) > 0$ (convex combination of nonnegative numbers with at least one strictly positive and all weights strictly positive), so $|num| = \text{sgn}\cdot num$ identically on the open box, and exact monomial box integration gives $s_{\text{int\_abs}}$ in closed form.

**Exact $S_3$ permutation symmetry and summation (`F_abc_Q2.json`):**
Summing over all 64 ordered triples equals summing over the 60 nonconstant ordered triples (the 4 constant ones contribute $0$). Grouping the 60 ordered triples by unordered multiset $ms$ gives **16 nonconstant multisets** (`assert nontriv_ms == 16`), with number of distinct ordered permutations $m(ms) \in \{3, 6\}$ (multiplicity $3$ for type $\{x,x,y\}$, $x\ne y$, and $6$ for type $\{x,y,z\}$ pairwise distinct), satisfying $\sum_{ms} m(ms) = 60$. For every multiset and every permutation $js$ of $ms$, exact rational-function identity $F_{\text{all}}[js] = F_{\text{all}}[jss[0]]$ is proved via FLINT exact polynomial arithmetic (`QX` numerator difference `is0((qxj - qx0).n)` — exact rational function equality in $\mathbb{Q}(\sqrt2)(a,b,c)$, not numerical). Justification: permuting the three positions permutes rows of the $3\times3$ Jacobian $J$ (multiplying $\det J$ by the permutation sign $\pm1$, leaving $|\det J|$ unchanged) and permutes the integration variables $s_1,s_2,s_3$ over a Cartesian product box (Fubini reordering leaves the integral unchanged). Hence **pointwise in $(a,b,c)$**
$$F_{\mathrm{tot}}(a,b,c) = \sum_{(j_1,j_2,j_3)\in\{0,2,4,3\}^3} \text{(density numerator)} = \sum_{16\ \text{multisets } ms} m(ms)\,F_{\text{all}}[ms] \in \mathbb{Q}(\sqrt2)(a,b,c)$$
with $\sqrt3$-decomposition $F_{\mathrm{tot}} = F_0 + \sqrt3 F_1$ where $F_0, F_1 \in \mathbb{Q}(\sqrt2)(a,b,c)$ (verified by exact decomposition into basis $\{1,\sqrt2,\sqrt3,\sqrt6\}$ that $F_{\mathrm{all}}[ms]$ lies in $\mathbb{Q}(\sqrt2)(a,b,c)$ when $ms$ has 0 or 2 triangular faces, and $\sqrt3 \cdot \mathbb{Q}(\sqrt2)(a,b,c)$ when $ms$ has 1 or 3 triangular faces). And by total probability over ordered face triples,
$$P(E_V) = \int_\Omega \rho_H(a,b,c)\,da\,db\,dc = \frac{1}{S^3}\int_\Omega F_{\mathrm{tot}}(a,b,c)\,da\,db\,dc = \frac{I_V}{S^3}, \qquad I_V = \int_\Omega (F_0 + \sqrt3 F_1)\,da\,db\,dc.$$

---

## 5. Exact Integration over $\Omega$ (Order $a \to b \to c$) and Proofs of Convergence

On $\Omega = \{a>1, b>1, c>1, \ell > 1\}$ with $\ell = -\frac{\sqrt2}{2}a + b + \frac{\sqrt2}{2}c$, we integrate in the exact order:
$$a \in [1, A(b,c)], \qquad A(b,c) = c + \sqrt2\,(b-1),$$
followed by $b \in (1, \infty)$, followed by $c \in (1, \infty)$.

**Why this parameterizes $\Omega$ exactly:** For fixed $b > 1, c > 1$, the inequality $\ell > 1$ is
$$-\frac{\sqrt2}{2}a + b + \frac{\sqrt2}{2}c > 1 \iff \frac{\sqrt2}{2}a < b + \frac{\sqrt2}{2}c - 1 \iff a < \sqrt2\,(b-1) + c = A(b,c)$$
(since $\sqrt2/2 > 0$). Together with $a > 1$, $a \in (1, A(b,c))$. Moreover $A(b,c) - 1 = (c-1) + \sqrt2(b-1) > 0$ for all $b>1, c>1$ (exact Farkas identity $A - 1 = (c-1) + \sqrt2(b-1)$ with both summands strictly positive), so the interval $(1, A(b,c))$ is nonempty for every $b>1, c>1$. And the outer domain $(b,c) \in (1,\infty)^2$ is rectangular. Endpoints $a=1$ etc. have Lebesgue measure zero and do not affect the integral. By Tonelli's theorem applied first to the non-negative integrand $F_{\mathrm{tot}}$ (or to $|F|$ — since $F_0 + \sqrt3 F_1$ is non-negative as a sum of pushforward densities, Tonelli applies unconditionally even before knowing finiteness, and finiteness is then established by the finite exact value below), iterated integrals equal the 3D Lebesgue integral over $\Omega$.

### 5.1 Stage 2: Exact $a$-integration by partial fractions (`build_b_terms.py`)
For `tag` $\in \{F_0, F_1\}$, write $F_{\text{tag}}(a,b,c) = n_F/d_F$ in lowest polynomial terms in $Q(\sqrt2)(a,b,c)$. Poles in $a$ are located by exact polynomial division over $\mathbb{Q}(\sqrt2)(b,c)$ (`poly_div_exact_linear_var` — exact synthetic polynomial division with remainder tested `is0`):
- Actual pole at $a = 0$: order **4** for both $F_0$ and $F_1$.
- Actual pole at $a = A_0 := c + \sqrt2 b$ (`A0` in `q2x.py`): order **3** for $F_0$, **4** for $F_1$.
- Candidate `ABAR0` $= c - \sqrt2 b$: actual order **0** (not a pole at all — exact divisibility count $0$).

**Pole-freeness on $a \in [1, A]$:** $0 < 1 \le a$, and $A_0 = c + \sqrt2 b = A + \sqrt2 > A \ge a$, so $A_0 - a \ge \sqrt2 > 0$. Hence all poles in $a$ lie strictly outside $[1, A]$; $F_{\text{tag}}$ is continuous on $[1, A]$, and Fundamental Theorem of Calculus (FTC) applies on $[1, A]$.

**Exact partial fraction decomposition in $a$:** `pf_decompose` extracts exact Laurent principal-part numerators $W_k/Q_0^{k+1}$ in $\mathbb{Q}(\sqrt2)[b,c]$ over unreduced rational denominators, and `verify_pf_exact_ring` verifies the identity
$$\frac{n_F}{d_F} = \sum_{(pid,j)}\frac{c_n}{c_d\,(a - p)^j}$$
by **pure polynomial cross-multiplication in $\mathbb{Q}[\sqrt2][a,b,c]$ modulo $r_2^2 - 2$**: computing prefix/suffix products $\mathrm{pre}[i], \mathrm{suf}[i]$ of denominators $D_t = c_d (a-p)^j$ and asserting `is0(psub(pmul(nF, prodD), pmul(dF, sum N_t prod_{s != t} D_s)))`. No floats and no sampling enter this proof (`verify_pf_numeric` is also run, purely as an additional sanity check). Results: 7 exact `a`-PF terms for $F_0$ and 8 for $F_1$ (only poles $0$ and $A_0$).

**Converting $\int_{a=1}^{A} a^{-j} da$ and $\int_{a=1}^{A} (a - A_0)^{-j} da$ into exact $b$-rational/log forms:**
Using $A = \sqrt2\,(b - BP_3)$ with $BP_3 = 1 - \frac{\sqrt2}{2}c$ (check: $\sqrt2(b - 1 + \frac{\sqrt2}{2}c) = \sqrt2 b - \sqrt2 + c = A$) and $1 - A_0 = -\sqrt2\,(b - BP_4)$ with $BP_4 = -\frac{\sqrt2}{2}(c-1)$ (check: $-\sqrt2(b + \frac{\sqrt2}{2}(c-1)) = -\sqrt2 b - c + 1 = 1 - A_0$), on $b > 1, c > 1$ we have $b - BP_3 > 0$ and $b - BP_4 > 0$ (proved for all $BP_i$ below), so:
- $j = 1$ gives logarithmic terms with strictly positive arguments `b - BP_3` and `b - BP_4` plus a constant multiple of $\log\sqrt2 = \frac12 \log 2$ (recorded via `lkind` tags `'logb'`, `'logR2'`, `'none'`; SymPy evaluates `log(sqrt(2))` exactly to `log(2)/2`);
- $j \ge 2$ gives pure rational differences in `(b - BP_i)` after exact `QX` rationalization in $\mathbb{Q}(\sqrt2)(a,b,c)$.

**Exact partial fractions in $b$:** For each piece, `b_poles` at
$$BP_1 = 0,\quad BP_2 = -\frac{\sqrt2}{2}c,\quad BP_3 = 1 - \frac{\sqrt2}{2}c,\quad BP_4 = -\frac{\sqrt2}{2}(c-1)$$
are divided out of the denominator by exact polynomial division in $b$ over $\mathbb{Q}(\sqrt2)(c)$ (loop stops exactly when no longer divisible, so `cnt` is the **true exact pole multiplicity**, never overestimated). Properness `deg_b(num) < deg_b(den)` is asserted after exact `QX` reduction. `pf_decompose` computes the $b$-partial fractions and `verify_pf_exact_ring` verifies **every one** by exact polynomial-ring cross-multiplication over $\mathbb{Q}[\sqrt2][a,b,c]$ reduced mod $r_2^2-2$ (in the clean run, 17 `b`-PF decompositions verified with 0 failures, recorded in `certificates/pf_exact_ring_cert.json`).

### 5.2 Stage 3: Exact $b$-integration on $(1,\infty)$, real branch-free primitives, and $b \to \infty$ convergence certificates
**All $b$-poles lie strictly below $1$ on $c > 1$ (`verify_b_limits_exact.py`, `b_limits_exact_cert.json`):** Each $1 - BP_i$ is written exactly as a nonnegative rational combination of the strictly positive quantities $c-1$, $\sqrt2(c-1)$, $\sqrt2 - 1$, and $1$:
- $1 - BP_1 = 1$;
- $1 - BP_2 = (c-1) + \sqrt2(c-1) + (\sqrt2-1)\cdot\ldots$ — exact rational coefficients $A_1, A_4, A_2, A_0$ are computed and asserted $\ge 0$ with positive sum, and substituted identity `1 - bpi` checked symbolically (certificates list the explicit linear combinations).
Hence $BP_i < 1 \le b$ on the entire integration interval $b \in [1, \infty)$ for every $c > 1$.

**Strictly positive real log arguments and real $\operatorname{Li}_2$ arguments on $b \in [1,\infty)$:**
For $p, q \in \{BP_1, BP_2, BP_3, BP_4\}$ (each $< 1$ on $c > 1$):
- $b - p \ge 1 - p > 0$ and $b - q \ge 1 - q > 0$: all logarithms $\log(b-p), \log(b-q)$ have **strictly positive real arguments**.
- For $\operatorname{Li}_2$ argument $z = \frac{p-q}{b-q}$, we have $1 - z = \frac{b-p}{b-q} > 0$ (ratio of two positive numbers), hence $z < 1$ **strictly**. For real $z < 1$, $\operatorname{Li}_2(z)$ is a real analytic function satisfying $\frac{d}{dz}\operatorname{Li}_2(z) = -\frac{\log(1-z)}{z}$ with real $\log(1-z)$.

**Exact antiderivative primitives `Gs_rat[j]` and `Gs_log[j]` ($j = 1,2,3,4$):**
- `Gs_rat[1] = log(b - p)`, `Gs_rat[j] = (b-p)^{1-j}/(1-j)` for $j = 2,3,4$.
- `Gs_log[1] = -Li_2((p-q)/(b-q)) + log(b-p)log(b-q) - (1/2)log(b-q)^2`.
- `Gs_log[j]` ($j = 2,3,4$): from exact partial fraction identity $1/((b-q)(b-p)^{m}) = \frac{(-1)^m}{(p-q)^m}\frac{1}{b-q} + \sum_{k=1}^{m} \frac{(-1)^{m-k}}{(p-q)^{m-k+1}}(b-p)^{-k}$ ($m = j-1$, identity asserted symbolically), integrating each term gives `Gs_log[j]` in terms of $\log(b-q)$, $\log(b-p)$, and negative powers $(b-p)^{1-k}$ — all real on $b \ge 1$.
- **Proof:** `verify_b_limits_exact.py` proves all **8** identities $\frac{d}{db}\mathrm{Gs\_rat}[j] = (b-p)^{-j}$ and $\frac{d}{db}\mathrm{Gs\_log}[j] = \frac{\log(b-q)}{(b-p)^j}$ by **exact symbolic differentiation** (custom exact differentiator using only `u'/u` and `-z'/z log(1-z)` rules, never SymPy branch rewrites) and expanding differences over formal log monomials with each $\mathbb{Q}(b,p,q)$-rational coefficient proved identically `0` by `sp.cancel(sp.together(...)) == 0`. All 8 pass (`Gs_symbolic_derivative_proofs_passed: 8`).

**Taking $B \to \infty$ without silent cancellation assumptions:**
For every finite $B > 1$, FTC on the pole-free interval $[1, B]$ gives $\int_1^B \phi(b)\,db = \mathrm{Gs}(B) - \mathrm{Gs}(1)$ exactly, where each bucket uses one of `Gs_rat[j]` or `Gs_log[j]` (or `logR2` factor $\log\sqrt2$ times `Gs_rat[j]`). We then expand in $x = 1/b$ (with $L_x = \log x = -\log b$) as $x \to 0^+$:
- `verify_b_limits_exact.py` computes the full Laurent expansion in $(x, L_x)$ down to $x^{-12}$ (`KLOW = -12`, raising on any deeper pole) and **proves every coefficient of $x^k$ with $k < 0$ is identically zero** as an exact rational/log/ polylog function of $(p,q)$ (`all_k_lt_0_coefficients_identically_zero: True` for all 8 primitives). So there are **no power divergences $b^{|k|}$** at $b \to \infty$; individual `Gs_log` primitives can only have logarithmic `Lx` terms at $x^0$ (for `Gs_log[1]`, `Lx` and `Lx^2`, i.e. $L_x$ powers $m = 1,2$ at $k=0$; for $j \ge 2$ only `m=1` at $k \ge j-1$ which vanish as $x \to 0^+$).
- Terms with $x^k$, $k \ge 1$ (even multiplied by $L_x^m$) satisfy $\lim_{x \to 0^+} x^k (\log x)^m = 0$ **individually** for every integer $k \ge 1, m \ge 0$ (standard limit $\lim_{x\to0^+} x^\alpha |\log x|^m = 0$ for $\alpha > 0$). Dropping them before summing is therefore exact and requires no cross-term cancellation.
- All remaining terms with `x^0 Lx^m` ($m \ge 1$, i.e. `LB` powers in `apply_b_int_real.py` where `LB = -Lx = log b`) are **retained and summed across all buckets** in exact $\mathbb{Q}(\sqrt2)(c)$ arithmetic via `QX`, grouped by canonical transcendental basis monomials. `apply_b_int_real.py` asserts `is0(v.n)` (exact zero numerator polynomial) for **every `LB`-containing aggregated basis coefficient** — `LB_leftovers = 0` for both $F_0$ and $F_1$ (asserted, `b_convergence_cert.json`). Thus all logarithmic divergences cancel identically across partial-fraction buckets, proving $\lim_{B\to\infty}[\text{sum of }b\text{-antiderivatives}](B)$ exists finitely and equals the finite aggregated expression. By linearity of finite sums and limits, the $b$-integral of the sum equals the sum of the bucket limits — no interchange of divergent integrals is ever made (all $b$-integrals are first truncated at finite $B$, combined as finite real numbers, and only then is $B \to \infty$ taken!). Since $\int_1^\infty F_{\text{tag}}(a(b),b,c)\,db$ is therefore **finite** for every $c > 1$ (as sum of finite limits minus finite $b=1$ values), Tonelli/Fubini over the nonnegative section density justifies the iterated order cleanly.

**Exact $b$-integrated result $G_{\text{tag}}(c)$ (`after_b_int_real_reduced.json`):**
For each `tag` $\in \{F_0, F_1\}$, $G_{\text{tag}}(c) = \int_1^\infty F_{\text{tag}}(a,b,c)\,da\,db$ (where inner $a$ already integrated over $[1,A]$) is an exact linear combination $\sum_{k} R_k(c)\,B_k(c)$ with $R_k(c) \in \mathbb{Q}(\sqrt2)(c)$ and **10 basis functions $B_k(c)$**:
1. `1`
2. `log(c)` ($c > 1 > 0$)
3. `log(2)` ($2 > 0$)
4. `polylog(2, (c - sqrt(2))/c)` — arg $z_1 = 1 - \sqrt2/c$, satisfies $z_1 < 1$ for all $c > 1$ since $\sqrt2/c > 0$;
5. `log(c)*log((sqrt(2)*c + 2)/2)` — log args $c > 0$ and $U_2 = (\sqrt2 c + 2)/2 > 0$;
6. `polylog(2, -sqrt(2)/c)` — arg $z_2 = -\sqrt2/c < 0 < 1$;
7. `log((sqrt(2)*c - sqrt(2) + 2)/2)` — arg $U_3 = (\sqrt2(c-1) + 2)/2 > 1 > 0$ for $c > 1$;
8. `polylog(2, sqrt(2)*(c - 1)/(sqrt(2)*c - sqrt(2) + 2))` — arg $z_3$: $1 - z_3 = \frac{(\sqrt2 c - \sqrt2 + 2) - (\sqrt2 c - \sqrt2)}{\sqrt2 c - \sqrt2 + 2} = \frac{2}{\sqrt2 c - \sqrt2 + 2} > 0$ for $c > 1$, so $z_3 < 1$;
9. `log((sqrt(2)*c + 2)/2)*log((sqrt(2)*c - sqrt(2) + 2)/2)` — both log args $U_2, U_3 > 0$;
10. `polylog(2, -sqrt(2)/(sqrt(2)*c - sqrt(2) + 2))` — arg $z_4 = -\sqrt2/(\sqrt2 c - \sqrt2 + 2) < 0 < 1$ (denominator $> 0$ on $c > 1$).

Hence all $R_k$ denominators have no root in the open intervals $(1, \sqrt2)$ or $(\sqrt2, \infty)$ (verified exactly by `poles_sign_on_interval` / partial fraction factoring over $\mathbb{Q}(\sqrt2)$ in `integrate_c_exact.py`, which raises if any pole lies strictly inside the interval), so $G_{F_0}$ and $G_{F_1}$ are **continuous real functions on $(1,\sqrt2)$ and on $(\sqrt2,\infty)$**.

### 5.3 Stage 4: Exact $c$-antiderivatives $H$ on $(1,\sqrt2)$ and $(\sqrt2,\infty)$ and symbolic proof $H' = G$
(`integrate_c_exact.py` builds $H$; `verify_H_deriv_exact.py` proves $H' = G$ symbolically and writes `certificates/c_antiderivative_exact_cert.json`.)

On each interval $I_{\text{left}} = (1, \sqrt2)$ and $I_{\text{right}} = (\sqrt2, \infty)$ separately, `build_antiderivative` constructs a real antiderivative $H_{\text{tag}}^{I}(c)$ for $G_{\text{tag}}(c)$ using exact algebraic identities only (no `sp.integrate` on transcendental functions, no `force=True` log expansion):
- **Pure rational terms and $L_2 = \log 2$ multiples** ($L_2$ kept as a formal symbol `L2s` throughout rational/polynomial algebra and substituted by $\log 2$ at the end — valid because $\log 2$ is a constant independent of $c$): exact polynomial long division in $c$ and exact partial fractions over $\mathbb{Q}(\sqrt2)$ (`rat_apart_terms` using `sp.apart(..., extension=[sqrt(2)])` and exact linear-factor power extraction), integrated by exact rational power formulas and `log` of positive linear arguments on the interval (`poles_sign_on_interval` chooses `log(c - r)` if $c - r > 0$ on $I$ and `log(r - c)` if $c - r < 0$ on $I$, so every log argument is **strictly positive** on $I$ and real!).
- **Single-log over rational terms** $\log(c - q)/\prod (c - r_i)^{m_i}$: partial fractions plus the standard exact reduction formula
  $$\int \frac{\log(c-q)}{(c-r)^m}\,dc = -\frac{\log(c-q)}{(m-1)(c-r)^{m-1}} + \frac{1}{m-1}\int \frac{1}{(c-q)(c-r)^{m-1}}\,dc$$
  for $m \ge 2$, and for $m=1$ either `-Li_2((r-q)/(c-q)) + log(c-r)log(c-q) - ½log²(c-q)` (when $c - r > 0$ and $1 - (r-q)/(c-q) = (c - ... )$ — verified by symbolic differentiation below!) or the positive-argument left-interval form `log(r-q)log((r-c)/(r-q)) - Li_2((r-c)/(r-q))` (when $c < r$ on $I$). No branch assumption is needed because `verify_H_deriv_exact.py` differentiates the final $H$ from scratch and proves $H' = G$ by pure algebra.
- **Double-log over powers** $\log(c-q_1)\log(c-q_2)/(c-r)^m$ ($m = 7$ here, all $r$ at positive distance from $I$): exact integration-by-parts formula `anti_double_log_over_pow` (boundary term `-log(c-q1)log(c-q2)/((m-1)(c-r)^{m-1})` plus single-log rational integrals with positive arguments on $I$ — note $q_1, q_2$ in `dlog_terms` are $0, -\sqrt2, 1-\sqrt2$, all $< 1$, so `log(c - q)` args are positive on both intervals!).
- **`Li_2` basis terms:** $-\frac{\alpha}{6c^6}\operatorname{Li}_2(z)$ plus compensating rational and single-log terms derived from $1 - z = C\prod (c - q_l)^{s_l}$ with positive factors (`LI_SPECS`).

**Exact symbolic proof $H' = G$ (`verify_H_deriv_exact.py`) — zero floating point in the proof:**
For each of the 4 pairs `(tag, side)` with `side` $\in \{\text{left}, \text{right}\}$ (`left` $= (1,\sqrt2)$, `right` $= (\sqrt2,\infty)$):
1. `H` has `log(2)` replaced by formal constant symbol `L2s`, and is differentiated by a custom exact recursive differentiator: $d(\log u) = u'/u$, $d(\operatorname{Li}_2(z)) = -\frac{z'}{z}\log(1-z)$, product rule, power rule. For `polylog` terms, `1 - z` is verified positive at rational test points inside the interval (sanity) and decomposed by exact `factor_list` over $\mathbb{Q}(\sqrt2)$ into `C * prod (c - q_i)^{m_i}` where **every linear factor root $q_i$ is certified outside the interval on the positive side** (`q_i ≤ 1` for `left` so `c - q_i ≥ c - 1 > 0`; `q_i ≤ sqrt(2)` with equality allowed as strict `c - √2 > 0` on `(√2,∞)` for `right`) and the constant `C` is proved to be a positive power of $2$ (`pow2_exponent` finds exact rational $r$ with `sp.simplify(C - 2**r) == 0`) or another positive exact constant (verified real and positive, exact `radsimp` algebraic value). Thus $\log(1-z) = r\,\mathrm{L2s} + \sum m_i \log(\text{linear form})$ is an **exact real identity on the interval** with every logarithm argument strictly positive (using $c + \sqrt2 = \sqrt2 U_2$ and $c - 1 + \sqrt2 = \sqrt2 U_3$ to express all factors in terms of `c`, `c - 1`, `U2`, `U3`).
2. Every `log` subexpression in `dH - G` is normalized by the same `canon_log_arg` positive-factor decomposition on that interval, and `polylog` arguments canonicalized by `sp.together`.
3. Substituting every log atom, polylog atom, and `L2s` by fresh formal symbols $Y_i$, `dH - G` becomes a polynomial in $Y_i$ whose coefficients are rational functions of $c$ over $\mathbb{Q}(\sqrt2)$. Grouping by exact monomials in $Y_i$, **every group's coefficient is proved identically zero** by `is_exact_zero_q2rat` (`sp.together` -> numerator `sp.Poly` in $c$ -> for every coefficient $c_j$ in $\mathbb{Q}(\sqrt2)$, exact polynomial remainder modulo $r_2^2 - 2$ over $\mathbb{Q}$ is asserted identically `0`).

Because `dH - G` is literally the finite sum of these monomials times their coefficients, and every coefficient is proved identically `0` in $\mathbb{Q}(\sqrt2)(c)$ (and log expansions used only exact identities with verified positive arguments on the interval), this proves **`H'(c) = G(c)` identically for all $c$ in the respective interval** — with **no numerical fitting, no floating-point equality tests, and no appeal to linear independence of logarithms or polylogarithms** (a sum of zero terms is zero regardless of independence!). All 4 branches pass (`F0 left`, `F0 right`, `F1 left`, `F1 right`, each with 6 monomial groups and 5 generators including $\log 2$, `all_group_coefficients_exactly_zero: true`).
*(Note: `integrate_c_exact.py` also prints `max rel H'-G err ~ 1e-35..1e-46` from `lambdify`+`mpmath`. That is explicitly a **numerical sanity check only**, never used in the proof; the proof is `verify_H_deriv_exact.py`.)*

### 5.4 Stage 5: Exact endpoint limits at $c = 1, \sqrt2, \infty$, convergence, and assembly
By FTC on closed subintervals $[1+\varepsilon, \sqrt2 - \delta] \subset (1,\sqrt2)$ and $[\sqrt2 + \delta', R] \subset (\sqrt2, \infty)$ (where $G_{\text{tag}}$ is continuous because $H' = G$ on the open intervals),
$$\int_{1+\varepsilon}^{\sqrt2-\delta} G_{\text{tag}}\,dc = H_{\text{tag}}^{\text{left}}(\sqrt2-\delta) - H_{\text{tag}}^{\text{left}}(1+\varepsilon),$$
$$\int_{\sqrt2+\delta'}^{R} G_{\text{tag}}\,dc = H_{\text{tag}}^{\text{right}}(R) - H_{\text{tag}}^{\text{right}}(\sqrt2+\delta').$$
Taking $\varepsilon,\delta,\delta' \to 0^+$ and $R \to \infty$ gives
$$I_{F_{\text{tag}}} = \big(Ls_l - L_1\big) + \big(L_\infty - Ls_r\big),$$
where $L_1 = \lim_{c\to1^+} H^{\text{left}}$, $Ls_l = \lim_{c\to\sqrt2^-} H^{\text{left}}$, $Ls_r = \lim_{c\to\sqrt2^+} H^{\text{right}}$, $L_\infty = \lim_{c\to\infty} H^{\text{right}}$ — **provided these four limits exist finitely**. Note $H^{\text{left}}$ and $H^{\text{right}}$ are two different antiderivatives on disjoint intervals; we never equate $Ls_l$ with $Ls_r$ (indeed numerically $Ls_r - Ls_l \approx -0.797$ for $F_0$, purely informational).

`compute_exact_limits2.py` computes all 8 limits exactly using formal Laurent series in $t = c - c_0$ (for `c0` $= 1, \sqrt2$) and $x = 1/c$ (at infinity, stored in variable `t` with `c_sub = 1/t`), tracked in exact key pairs $(k, m)$ representing $t^k L_{\mathrm{sym}}^m$ (`Lsym` formal for $\log t$, `NMAX = 8`, `KLOW = -12`):
- **Rational terms** (`not e.has(log, polylog)`): `sp.series` computes the exact Laurent polynomial of the rational function at $t = 0$ up to $t^8$; if any term has $k < \mathrm{KLOW}$ the script raises `RuntimeError` rather than truncating silently. Every Laurent coefficient with $k \le 0$ computed by SymPy for a rational function is exact.
- **Log terms** $\log(\text{num}/\text{den})$: factor out $t^{v_n}$ and $t^{v_d}$ (exact valuations $v_n, v_d$ of polynomials in $t$). Then
  $$\log\frac{\text{num}}{\text{den}} = \log\left|\frac{n_0}{d_0}\right| + (v_n - v_d)\log t + \log(1+u_1) - \log(1+u_2),$$
  where $u_1 = \frac{\text{num}/t^{v_n}}{n_0} - 1$ and $u_2 = \frac{\text{den}/t^{v_d}}{d_0} - 1$ are polynomials in $t$ with **only strictly positive powers $t^{\ge 1}$ and zero constant term**. Because $u_1, u_2$ have no negative or zero powers, the finite Taylor expansion $\log(1+u) = \sum_{j=1}^{N} (-1)^{j+1} u^j / j$ with multiplication truncated at $t^{N}$ is **exact for every coefficient of $t^k$ ($k \le N$)** — cross-terms from higher powers $t^{q > N}$ can never reduce the power $k$ (no negative exponents exist in $u_1, u_2$ to multiply them back down to $k \le N$). Constant ratios use `log(larg)` with `larg = |n0/d0|` (positive argument; on our intervals $H$'s log arguments are strictly positive as proved in 5.3, and all $m \ge 1$ `Lsym` coefficients cancel identically below, so the limit value is independent of the side $t\to0^+$ vs $t\to0^-$ and equal to `log(n0/d0)` with positive ratio on that side).
- **`Li_2` terms** $\operatorname{Li}_2(u(t))$: valuation $v_u \ge 0$ (raises on divergent polylog arg $v_u < 0$). If $v_u > 0$ then $u \to 0$, and the power series $\operatorname{Li}_2(u) = \sum_{n=1}^{N} u^n/n^2$ truncated at $u^N$ is exact for all coefficients $t^k$ ($k \le N$) since $u$ has only powers $\ge 1$. If $v_u = 0$ then $u(0) = u_0 \ne 0$ finite and $u = u_0 + \delta(t)$ with $\delta$ having **only strictly positive powers $t^{\ge 1}$** (and zero constant term). We expand $\operatorname{Li}_2(u_0 + \delta) = \sum_{n=0}^{N} \frac{1}{n!}\big(\frac{d^n}{du^n}\operatorname{Li}_2\big)(u_0)\,\delta^n$ using the **exact derivative formula** implemented by `taylor_coeff_li2(n, u0)`:
  $$\frac{d^n}{du^n}\operatorname{Li}_2(u) = \frac{1}{u^n}\sum_{k=1}^{n} s(n,k)\,\operatorname{Li}_{2-k}(u),$$
  where $s(n,k)$ are **signed Stirling numbers of the first kind** (`stirling(n, k, kind=1, signed=True)`) and $\operatorname{Li}_{2-k}(u) = \big(u\frac{d}{du}\big)^k \operatorname{Li}_2(u)$ is computed exactly by `pl_order(2-k, u0)` via repeated exact $z\frac{d}{dz}$ differentiation starting from $-\log(1-z)$. This identity follows from the inversion of $(u\frac{d}{du})^n = \sum_k S(n,k) u^k \frac{d^k}{du^k}$ (Stirling numbers of the second kind $S(n,k)$, inverse matrix = signed first kind $s(n,k)$). `verify_li2_taylor_formula_exact()` runs at startup and proves the resulting Taylor polynomial matches true derivatives $\frac{d^n}{du^n}\operatorname{Li}_2(u)$ (`sp.diff` with exact $\operatorname{Li}_1(z) = -\log(1-z)$ reduction) **symbolically** up to order 6 at three exact rational $u_0$ (`sp.expand(exact_poly - our_poly) == 0`). Crucially, for $n \ge 1$ every term $\delta^n$ has $t$-degree $\ge n \ge 1$, so only $n = 0$ contributes to $k \le 0$ coefficients — and re-running the entire limit computation with the exact corrected formula gave **`sp.expand(new - old) == 0` identically** for $I_{F_0}, I_{F_1}, I_V, P(K=4)$ (`logs/answer_comparison.log`), confirming no $k \le 0$ coefficient was affected. Again $\delta$ has only $t^{\ge 1}$ powers, so truncation at $t^N$ ($N = 8$) affects only $k > N$, never any $k \le 0$ coefficient.
- **Exact divergence-cancellation assertion:** Within `eval_limit_H`, terms from all ~135–150 terms of $H$ are summed by `d_add` into `total` for keys with $k \le 0$. `d_add` adds exact SymPy expressions with `sp.expand` and **deletes a key only when its summed coefficient is symbolically `0`** (`if s != 0: out[k] = s elif k in out: del out[k]`). Then `bads` collects all remaining keys `(k, m)` with **`k < 0` or `m >= 1`**, and the script executes **`assert len(bads) == 0`**.
  - $k < 0$: divergent negative powers $t^k$ (or $x^k$) — all proved identically zero!
  - $m \ge 1$: logarithmic divergence powers $L_{\mathrm{sym}}^m = (\log t)^m$ (or $(\log x)^m$) — all proved identically zero!
  This passed with `0 raw bad terms` for **all 8** endpoint limits (`F0` and `F1` at $c=1^+$, $c=\sqrt2^-$, $c=\sqrt2^+$, $c=\infty$, recorded in `certificates/c_limits_exact_cert.json` and `logs/compute_exact_limits2.log`).
  Consequently, near each endpoint the antiderivative has exact expansion
  $$H(c) = L_{\text{endpoint}} + \sum_{\substack{k \ge 1,\ m \ge 0\\ (k,m)\ \text{finite set retained}}}\text{(exact coeff)}\, t^k (\log t)^m + O(t^{9}),$$
  and since $t^k (\log t)^m \to 0$ as $t \to 0$ along **either** side for all integers $k \ge 1, m \ge 0$ (standard limit $|t|^k |\log t|^m \to 0$ for real $t \to 0$, $k \ge 1$), $H(c)$ **converges to the finite exact constant $L_{\text{endpoint}} = \text{total}[(0,0)]$** as $c$ approaches the endpoint from the relevant interval side!

This proves each of the 8 limits exists finitely and equals its exact symbolic constant term. By linearity of these finite limits, $I_{F_0}$ and $I_{F_1}$ are exact closed forms in $\mathbb{Q}(\sqrt2,\sqrt3)$ over $\{1,\pi^2,\log 2,\log^2 2,\operatorname{Li}_2(\text{algebraic args})\}$. Multiplying $I_{F_1}$ by $\sqrt3$ and summing gives $I_V = I_{F_0} + \sqrt3 I_{F_1}$ exactly, and
$$P(K=4) = \frac{8 I_V + 2}{(2+2\sqrt3)^3}.$$

`clean_answer.py` reduces algebraic coefficients exactly in the $\mathbb{Q}$-basis $\{1,\sqrt2,\sqrt3,\sqrt6\}$ (`q_basis_reduce` via exact recursive multiplication in that basis), verifies symbolically that reconstructed algebraic basis polynomials equal the original sum (`diff_poly == 0` asserted), and proves by **exact $\mathbb{Q}(\sqrt2,\sqrt3)$ basis-coefficient comparison** (`exact_group_q_basis`, checking all `g[key]` rational quadruples equal and checking `p_recon - e_exp == 0`) that:
- `clean_IV == clean_I0 + sqrt(3)*clean_I1` exactly;
- `clean_PK4 == (8*clean_IV + 2)/(2+2*sqrt(3))**3` exactly.

All certificates, intermediate rational functions, antiderivatives, and exact answers are saved in `data/` and `certificates/` so every identity above can be independently re-checked without trusting prose.

---

## 6. Separation of Evidence Types (Exact Proof vs. Certificates vs. Quadrature vs. Monte Carlo)

| Category | What it establishes | Where in deliverables | Role in proof |
|---|---|---|---|
| **A. Exact mathematical proof (human-readable derivation)** | Reductions $P(K=4) = (8I_V+2)/S^3$, domain $\Omega$, box bijection, pushforward Jacobian formula, convergence & FTC logic | Sections 2–5 of this report | Foundational mathematical proof |
| **B. Exact finite algebraic / symbolic certificates (machine-checked, zero floats in identity assertions)** | Facets/halfspace intersection = conv hull in exact $\mathbb{Q}(2^{1/4})$; isometry group order 16 transitive; 127 bipartition $K_{\text{faces}}$ table; Farkas certificates for $\Omega$, `det J` numerator signs, box membership, pole locations; exact PF ring cross-multiplication; exact symbolic derivative proofs of `Gs` and of all 4 branches $H' = G$; exact Laurent series coefficients with `len(bads) == 0`; exact $\mathbb{Q}(\sqrt2,\sqrt3)$ coefficient identities for assembly | `scripts/stage1_geometry_F.py`, `build_b_terms.py`, `verify_b_limits_exact.py`, `apply_b_int_real.py`, `verify_H_deriv_exact.py`, `compute_exact_limits2.py`, `clean_answer.py`; outputs in `certificates/` and `data/` | **Part of the exact proof.** Every identity assertion uses exact rational / $\mathbb{Q}(\sqrt2)$ / $\mathbb{Q}(2^{1/4})$ / polynomial-ring operations and `assert` |
| **C. Deterministic numerical quadrature (floating-point)** | 2D Gauss–Legendre quadrature of $F_{\mathrm{tot}}$ over $a\in[1,A], b\in(1,\infty)$ at $c = 1.2, 1.35, 1.62, 2.3$ (away from $\sqrt2$) compared against exact $b$-integrated $G_{\text{tag}}(c)$ (agreement to relative error $< 2\times10^{-4}$ (exact achieved relative errors recorded in JSON; residual differences reflect finite-panel quadrature resolution/tail truncation)); `integrate_c_exact.py` also prints `H'-G` numeric residuals | `scripts/verify_numeric_independent.py`, `certificates/numeric_independent_results.json`, `logs/numeric_independent.log` | **Independent corroboration only.** Never used to prove an exact equality |
| **D. Monte Carlo statistical evidence** | Direct surface-area sampling of 3 i.i.d. uniform points on $\partial A$: $N = 10^7$ (seed 20261222) and $N = 3\times 10^7$ (seed 987654321), giving empirical $P(K=4)$, 95% CIs, common-square frequency vs $2/S^3$, non-common $K$ histogram on $\{4,6,8\}$, and exact count equality between non-common $K=4$ and singleton isolation | `scripts/verify_numeric_independent.py`, `certificates/numeric_independent_results.json`, `logs/numeric_independent.log` | **Statistical corroboration only.** Never used to prove an exact equality |

Values from C and D (all decimals approximate):
- **Deterministic 2D quadrature cross-check:** See exact recorded numbers in `certificates/numeric_independent_results.json` (relative discrepancies $< 2\times10^{-4}$ at all four test $c$-values (exact values recorded in JSON), independently corroborating the $a$- and $b$-integrations to >3–4 significant digits without using any partial fractions or antiderivatives of the exact pipeline).
Under the common-face convention, the total probability splits exactly into non-common face triples plus common-square triples:
$$P(K=4) = \underbrace{\frac{8 I_V}{S^3}}_{\approx\,0.06292258895539985\text{ (approx)}} + \underbrace{\frac{2}{S^3}}_{\approx\,0.012259526419164493\text{ (approx)}} \approx 0.0751821153745643425\text{ (approx)}.$$
- **Surface Monte Carlo run 2 (`surface_MC_run2_N30M`, $N = 30{,}000{,}000$, seed `987654321`):**
  - Empirical total $P(K=4)$ (`P_K4_total_with_convention`) $\approx 0.0752546333$ with 95% CI $\approx [0.0751602331,\, 0.0753490336]$ — contains exact $P(K=4) \approx 0.0751821153745643425$ (difference from exact value is $\approx 0.75$ standard errors).
  - Non-common unconditional $K=4$ frequency $\approx 0.06297217$ (compare exact $8I_V/S^3 \approx 0.06292259$); common-square triple frequency `P_common_square_MC` $\approx 0.01228247$ vs exact $2/S^3 \approx 0.01225953$; common-triangle triple frequency `P_common_triangle_MC` $\approx 0.00397447$ vs exact $8(\sqrt3/(4S))^3 \approx 0.00398140$.
  - Non-common-face $K$ histogram has mass **only** at $K \in \{4, 6, 8\}$ (`{4: 1889165, 6: 20497368, 8: 7125759}`); non-common $K=4$ count equals non-common singleton-isolation count **exactly** (0 exceptions in 30,000,000 trials).
- **Independent surface Monte Carlo run 1 (`surface_MC_run1`, $N = 10{,}000{,}000$, seed `20261222`):** total $P(K=4)$ MC $= 0.0751812$ with 95% CI $[0.0750177673,\, 0.0753446327]$ (contains exact value), common-square MC $= 0.0122364$, common-triangle MC $= 0.0039864$, non-common histogram `{4: 629448, 6: 6833793, 8: 2374531}`, and 0 exceptions for non-common $K=4 \iff$ singleton isolation (all asserted by script).

---

## 7. Deliverables, Reproduction Instructions, Versions, and Hashes

### Directory layout (all paths relative to package root)
- `PUBLIC_STATEMENT.txt` — verbatim public problem statement.
- `REPORT.md` — this report.
- `README.md` — quick-start reproduction and manifest guide.
- `versions.txt` — Python, SymPy, mpmath, python-flint, NumPy, SciPy versions recorded by `scripts/run_all.sh`.
- `SHA256SUMS.txt` — SHA-256 hashes of all files inside the package (excluding `SHA256SUMS.txt` itself). The external zip SHA-256 is in the sibling sidecar file `MB13-OWN-P043-rerun-20261222.zip.sha256`.
- `scripts/` — self-contained Python and shell scripts; **all file I/O paths are computed relative to each script's own location (`__file__`)**, so the package runs identically from any directory after extraction.
  - `run_all.sh` — master exact pipeline (stages 1–5 + exact certificates + `clean_answer.py`). Writes `data/`, `certificates/`, and `logs/`.
  - `stage1_geometry_F.py`, `q2x.py` — Stage 1 geometry, isometries, bipartitions, Farkas, `det J` sign certificates, exact $s$-integrals, exact $F_0, F_1$ in FLINT `fmpq_mpoly` arithmetic (`q2x.QX`).
  - `verify_b_limits_exact.py` — exact symbolic derivative proofs of `Gs`, exact $k<0$ Laurent vanishing checks, and Farkas pole-location certificates for $a$ and $b$ domains.
  - `build_b_terms.py`, `pf_exact.py`, `b_limit_real.py`, `apply_b_int_real.py`, `polyq2_gcd.py` — exact $a$- and $b$-partial fractions (with exact ring verification) and exact real $b$-antiderivatives/limits.
  - `integrate_c_exact.py`, `real_antider_c.py`, `verify_H_deriv_exact.py` — exact $c$-antiderivative construction and exact symbolic proof $H' = G$.
  - `compute_exact_limits2.py`, `clean_answer.py`, `mp_eval.py` — exact Laurent endpoint limits (`assert len(bads)==0`) and exact closed-form reduction/assembly with exact algebraic cross-checks.
  - `verify_numeric_independent.py` — deterministic 2D quadrature cross-check and fresh surface Monte Carlo runs (Section 6 C and D).
- `data/` — exact machine-readable intermediates (`F_abc_Q2.json`, `F_abc_sympy.json`, `all_b_pf_terms.json`, `L_limits_real.pkl`, `after_b_int_real_reduced.json`, `H_F0_F1_iv.pkl`, `I_limits_exact.pkl`, `answer_exact_raw.pkl`, `answer_clean.pkl`, `answer_clean_str.txt`).
- `certificates/` — exact certificate JSON files (`stage1_geometry_jacobian_certificates.json`, `b_limits_exact_cert.json`, `pf_exact_ring_cert.json`, `b_convergence_cert.json`, `c_antiderivative_exact_cert.json`, `c_limits_exact_cert.json`, `answer_exact.json`, plus `numeric_independent_results.json` for the numerical corroborations).
- `logs/` — full logs of clean runs (`full_pipeline.log`, per-stage logs, `numeric_independent.log`, clean-extraction verification log).

### Environment and versions
Recorded in `versions.txt` from the reproduction environment:
```
python: 3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]
platform: Linux-6.12.120-x86_64-with-glibc2.36
sympy: 1.14.0
mpmath: 1.3.0
flint: 0.9.0
numpy: 2.4.6
scipy: 1.17.1
```
Key dependencies: Python 3.11, SymPy 1.14, mpmath 1.3, `python-flint` (FLINT `fmpq_mpoly` exact polynomial arithmetic), NumPy, SciPy (SciPy used only for optional numeric checks in corroboration; exact pipeline core uses SymPy + python-flint).

### Commands to reproduce exactly
From an extracted copy of the package directory (`MB13-OWN-P043-rerun-20261222/`):
```bash
# 1. Run the complete exact symbolic/algebraic pipeline (stages 1-5) from scratch:
bash scripts/run_all.sh

# 2. (Optional, corroboration only) Run deterministic quadrature and surface Monte Carlo checks:
python3 -u scripts/verify_numeric_independent.py > logs/numeric_independent.log 2>&1
```
All commands are run from the package root (though scripts resolve their own directories via `__file__` so paths work from anywhere). No internet access is used.

### Expected outputs and deterministic reproducibility
- `scripts/run_all.sh` exits with code `0` and prints `ALL EXACT STAGES PASSED` at the end of `logs/full_pipeline.log`.
- Individual exact milestone lines include:
  - Stage 1: `S3 pure-permutation sum verified: 16 nonconstant multisets, permutation counts sum to 60`, `ALL PASSED`.
  - `verify_b_limits_exact.py`: `Gs_symbolic_derivative_proofs_passed` = 8, `b-limits and pole/domain certificates ALL PASSED`.
  - `build_b_terms.py`: `pf_exact_ring_cert.json` written, all `a`-PF and `b`-PF exact-ring checks pass.
  - `apply_b_int_real.py`: `F0: 10 nonzero basis keys ... LB leftovers: 0` and `F1: 10 nonzero basis keys ... LB leftovers: 0`.
  - `verify_H_deriv_exact.py`: `ALL 4 BRANCHES H' == G EXACT SYMBOLIC PROOFS PASSED`.
  - `compute_exact_limits2.py`: `0 raw bad terms` for all 8 limits; final `I_V numeric` and `P(K=4) numeric` matching Section 1 decimals to the displayed 50 digits (note: numeric printed values are `eval_mp` approximations for convenience; exact values are the closed forms).
  - `clean_answer.py`: `terms I0=8, I1=8, IV=8, PK4=8`, exact algebraic assembly proofs verified, `mpmath and SymPy 90-digit cross-check AGREED`.
- **Bit-for-bit determinism of mathematical outputs:** All `data/` and mathematical `certificates/*.json` files are generated without timestamps or random seeds and are **bit-for-bit identical** across clean runs in the same Python/SymPy/python-flint environment. (`logs/` files contain wall-clock timestamps and timings and naturally differ in those fields; `numeric_independent_results.json` contains Monte Carlo wall-time fields and fixed-seed sample counts.)

### Clean-extraction verification results
`Full end-to-end clean-extraction reproduction of `scripts/run_all.sh` was executed in a fresh directory containing ONLY `PUBLIC_STATEMENT.txt`, `scripts/`, and empty `data/`, `certificates/`, `logs/` subdirectories (all code and data generated from scratch; script exit code = **0**, log ending `ALL EXACT STAGES PASSED`).

- **Files compared bit-for-bit:** all `10` files in `data/` and all `7` deterministic mathematical certificate JSON files in `certificates/` (excluding `numeric_independent_results.json`, which belongs to the separate optional numerical-corroboration script and includes Monte Carlo wall-time fields).
- **Bit-for-bit SHA-256 identical across the two independent clean runs:** **True** (17 of 17 files identical).
- **Clean-run exact milestones:**
  - `logs/full_pipeline.log` last lines:
```
=== STEP clean_answer START 2026-12-22T15:58:16+00:00 ===
terms I0=8, I1=8, IV=8, PK4=8
diff clean IV - raw IV = 2.401e-119
diff clean PK4 - raw PK4 = 8.4108e-120
I_V = 1.28313661564114747501010801247127852425890628345587732424628
P(K=4) = 0.0751821153745643424956409719890499542062809589500173156591451
EXACT ALGEBRAIC PROOF VERIFIED: clean_PK4 == (8*clean_IV + 2)/(2+2*sqrt(3))^3 via exact Q(sqrt(2),sqrt(3)) coefficient comparison!
EXACT ALGEBRAIC PROOF VERIFIED: clean_IV == clean_I0 + sqrt(3)*clean_I1!
mpmath (dps=120) and SymPy (.evalf(100)) 90-digit decimal cross-check AGREED.
Wrote certificates/answer_exact.json
=== STEP clean_answer OK 2026-12-22T15:58:19+00:00 ===
=== ALL EXACT STAGES PASSED 2026-12-22T15:58:19+00:00 ===
```
- The complete per-file comparison table is recorded in `logs/clean_extraction_verification.txt`. (`logs/` files themselves contain wall-clock timestamps and elapsed times and therefore are not expected to be byte-identical.)
`

### Canonical hashes
Inside this directory, `SHA256SUMS.txt` lists SHA-256 for every packaged file (excluding `SHA256SUMS.txt` itself). The canonical archive `MB13-OWN-P043-rerun-20261222.zip` and its external SHA-256 sidecar `MB13-OWN-P043-rerun-20261222.zip.sha256` are distributed with the canonical delivery package `MB13-OWN-P043-rerun-20261222/`. Because a zip file's own hash cannot be embedded inside itself without circularity, canonical zip and sidecar hashes are published in the external `.sha256` sidecar and in the external delivery record and repository manifest.
