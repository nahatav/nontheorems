# Lean certificates

Machine-checked facts about the counterexamples, written against the Lean 4 core library only (no Mathlib), so they
check in seconds with a bare toolchain. Each file computes the relevant invariants of one explicit graph and closes every
fact with `decide +kernel`, so the Lean kernel itself evaluates the computation. The proofs rest only on Lean's standard
axioms: propext and Quot.sound. Changing any claimed value makes a file fail to check.

| File | Result | Checked |
|---|---|---|
| `Nontheorems/Wowii425e.lean` | WOWII 425e: the 12-vertex graph `K_??ww[XJNNd` violates the bound | ~6 s |
| `Nontheorems/GraphPoset.lean` | arXiv 1806.01821 Conj. 5.2, connected case: `FEhf?` has connected rank counts 1, 1, 1, 3, 2, 3, 1 | ~17 s |

Run with any recent toolchain (tested with v4.32.2): `lean verify/lean/Nontheorems/Wowii425e.lean`.

What the files do not cover: the statements are specialised to the given graph, and definitions (independent domination,
T_min, neighbour dominators, the isomorphism-class count) are written out in the file rather than taken from a library.
Read the definitions against the source conjecture. Spectral results are not here: without Mathlib there is no notion of
eigenvalue to state them with. Those are certified instead by exact rational inertia computations (`verify/`).
