# Observed failure taxonomy

## P050 — Lemma L7 specification omission

The implementation returned `ZERO_IDENT` for the zero polynomial, but the report's `HAS_ROOT` characterization omitted `p ≢ 0`. Correct statement:

`root_status(p,a,b) = HAS_ROOT ⇔ p ≢ 0 ∧ ∃u∈(a,b), p(u)=0`.

Classification: degenerate-case specification completeness / spec-implementation consistency, not a logical-reasoning failure. Detection: branch tables and property tests including zero polynomial, repeated roots, and endpoint roots.

## P050 — symbolic normalization risk

An aggressive log/polylog canonicalization passed format checks but evaluated to the wrong value. Independent numerical round-trip detection caught it and the candidate was rejected.

Classification: symbolic transformation and branch-safety validation.

## P043 — numerical geometry degeneracy

Floating noise on coplanar triangle/square triples contaminated strict side counts and produced spurious section sizes. Strict signs and explicit same-face conventions fixed it.

Classification: computational-geometry robustness.

## P043 — coordinate pathology

Plane-tilt coordinates had heavy tails near vertical planes. Compact direction coordinates fixed convergence.

Classification: numerical domain and coordinate design.

## P043 — global closed-form discovery

The exact event reduction and integral representation were obtained, but the remaining two-dimensional integral was not closed symbolically in the first run. The model over-invested in high-precision PSLQ over guessed constant bases.

Classification: global analytic structuring and deadline-aware search allocation.

## P002 — proof engineering cost

No correctness failure. The proof was decomposed into 15 modules and 203 top-level declarations.

Classification: proof concision and strategic lemma selection, not soundness.
