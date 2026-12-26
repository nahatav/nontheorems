# The four open TxGraffiti conjectures of arXiv 2507.17780 (all settled by others)

## Statement

### Source

R. Davila, B. Brimkov and R. Pepper, *In Reverie Together: Ten Years of Mathematical Discovery with a Machine
Collaborator*, [arXiv 2507.17780](https://arxiv.org/abs/2507.17780) (2025), presents four conjectures of TxGraffiti
as open, "empirically validated across hundreds of graphs".

| | Statement | Status found (25 December 2026) | Check here (`src/txgraffiti/txg.c`) |
|---|---|---|---|
| 1 | α ≥ (a + R)/Δ for connected G (a annihilation number, R residue) | proved for Δ ≥ 2, [arXiv 2606.29553](https://arxiv.org/abs/2606.29553) | holds to 9 vertices except K₂, where (a + R)/Δ = 2 > α = 1; the proof adds Δ ≥ 2 |
| 2 | Z ≤ α + 1 for connected G ≠ K₄ with Δ ≤ 3 | refuted, 24 vertices, [arXiv 2607.23664](https://arxiv.org/abs/2607.23664) | not run |
| 3 | i ≤ μ* for r-regular G (i independent domination, μ* smallest maximal matching) | refuted, a cubic graph on 48 vertices (google-deepmind/formal-conjectures PR 7661) | holds for all connected 3-, 4- and 5-regular graphs on 10 and 12 vertices |
| 4 | μ* ≤ H for connected G (H harmonic index) | refuted, Bıyıkoğlu (MATCH 96); bounds in [arXiv 2606.15761](https://arxiv.org/abs/2606.15761) | fails first at 9 vertices, in 8 graphs |

### Conjecture 4

The exhaustive run finds no counterexample up to 8 vertices and 8 at 9 vertices, each rechecked with
exact fractions and brute-force matchings. The simplest is the friendship graph F₄ (four triangles sharing a vertex):
μ* = 4, since every outer edge needs a matched end, while H = 8·(2/10) + 4·(2/4) = 18/5. For F_k, μ* = k and
H = 2k/(k + 1) + k/2, so equality holds at k = 3 and the difference grows without bound. All of this was found first by others;
recorded here as an independent rediscovery. `verify/check_friendship_harmonic.py` checks F₃ to F₇.
