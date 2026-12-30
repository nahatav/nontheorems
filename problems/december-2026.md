# Conjectures posed on arXiv in December 2026

Prior-work check for each: GitHub issues and Zenodo by arXiv number, before running anything.

## Stern Hankel determinants (Han, arXiv 2612.26228): no counterexample

H = det(s(i+j+l)) for 0 <= i,j < n, s = Stern's diatomic sequence. No earlier claim found.

| Conjecture | Paper's range | Range here |
|---|---|---|
| 5.1: l = 1, H = 0 only at n = 4 | n <= 1000 | n <= 8000 |
| 5.2: l = 2^a, H = 0 only at n = 3*2^a + 1 | a <= 4, n <= 1000 | a <= 11, n <= 8000 |
| 5.3: series x*G1, H = 0 only at n = 1 | n <= 600 | n <= 8000 |

Method (`src/dec2026/stern.cpp`): linear complexity profile modulo two primes near 2^31. A nonzero value modulo one prime proves H is nonzero, so the
nonvanishing half is rigorous for these ranges. The predicted zeros are zero modulo both primes; that half is checked exactly only for small n.
Checked against exact determinants for shifts 0-5, n <= 12, and against the paper's table for x*G1.

## Weighted graph associahedra (arXiv 2612.20745, Conj. 4.3): no counterexample, dropped

Claim: P_G(y) is magic positive for every graph G and all positive integer weights y. The authors verified all graphs on at most 7 vertices.
About 14,000 weight vectors on random graphs with 5 and 6 vertices (`src/dec2026/magic.py`, lattice counts checked against brute force): the smallest coefficients
occur at trees with nearly all weights 1, and move away from zero as n grows. The 7-vertex run produced no tests.

## Toric line conjecture (arXiv 2612.21013, Conj. 1.3): no counterexample

Claim: for r perfect matchings of a bipartite torus graph with a fixed overlay, the winding polynomial along a lattice line is e-positive. Proved for r = 2.
Prior work: a partial result for r = 3 (OpenRSI-Foundation/physics-commons issue 2007); no refutation found.
`src/dec2026/toric.cpp`: about 10.2 million random overlays (repeats possible) on twisted square and honeycomb tori, r = 3-6, at most 12 black vertices,
lines with up to 11 heights; plus 12 all-ones overlays. No negative coefficient. Control: the paper's cube, e1e2 + 9e3, reproduced.
(The first control used a different cube, drawn on the annulus, and gave e1e2 + 15e3; the drawing was wrong, not the counting.)

## Coloring channels: is the uniform sunflower always optimal? (arXiv 2612.27023, Conj. VII.14): no counterexample

Claim: among t distinct c-sets, 1/(smallest root of I(G,-z)) is largest exactly for the best uniform sunflower (G = pairs lying in a common set).
Open for t = 4, c >= 11; t = 5, c >= 5; t >= 6, c >= 3. No earlier claim found.
Why it looked breakable: the best core size is not an integer, so a profile between two core sizes might win.
`src/dec2026/sunflower.cpp`: annealing over all profiles for small t, and over profiles with at most 7 classes of interchangeable sets for larger t.
238 pairs (t,c), 230 of them open: t = 4 (c <= 45), 5 (c <= 34), 6-7 (c <= 14), 8-13 (c <= 9), 14-24 (c <= 7), 30 and 60 (c <= 14), 300 and 3000 (c <= 12).
The sunflower won every time. The closest rivals are sunflowers with one symbol moved (ratio up to 0.9989 at t = 60), so nothing is really near.
This is a heuristic search, not a proof for any pair. Check: `verify/check_sunflower.py`, direct count of independent sets, agrees to 13 digits on all 117 connected profiles.
A first run printed false "hits": sunflowers written with a symbol "shared" by one set. They are now excluded.

## Congruences for t̄(n) (Maity, Saikia, Talukdar, arXiv 2612.30124, Conj. 8.1-8.11): no counterexample

The function t̄(n) is defined by Σ t̄(n) qⁿ = f₃ / (f₁ f₂), with f_k = Π (1 − q^{km}). The paper states eleven families of
congruences, found with AI-assisted exploration, modulo powers of 2 and 3 and products such as 147, 245, 294, 1365, 2373 and 2877.
`src/dec2026/tbar.c` computes t̄(n) modulo M = 2²⁶·3²⁰·25 by integer additions only (1/f₂ by the pentagonal recurrence, then the
sparse f₃, then division by f₁); its first 21 terms agree with a separate Python series expansion.
`src/dec2026/tbar_check.py` tests every instance of every family with argument at most N.

| N | instances | failures |
|---|---|---|
| 3·10⁶ | about 655,000 | none |
| 2·10⁷ | 3,682,508 (8.1: 416,648; 8.4: 2,500,003; 8.11: 1,162; ...) | none |

No earlier check was found (GitHub code and issue search, 26 December). Unreviewed.

## Graded dimensions of cyclotomic KLR algebras (arXiv 2612.40405, Conj. 1 and 2): no counterexample

The graded dimension of R_e(d) is Σ_λ D_λ(q)², over partitions λ of d, where D_λ(q) is the graded count of standard tableaux
(Brundan-Kleshchev-Wang degree: addable minus removable nodes of the same residue below the removed node). Conjecture 1: these
are unimodal (log-concave for e = 2, with the paper's parity convention). Conjecture 2: for e = 2 every D_λ is log-concave, and
for e ≥ 3 so are hooks and two-row partitions (m, n) with m − n ≡ −1 (mod e). `src/dec2026/klr_grdim.py` reproduces the
paper's d = 5 value q⁻⁴ + 11q⁻² + 33 + 42q² + 25q⁴ + 7q⁶ + q⁸.

| e | d | failures |
|---|---|---|
| 2, 3, 6 | ≤ 40 | none |
| 4, 5 | ≤ 35 | none |

The e = 4 and 5 runs were stopped at d = 35 for memory. Unreviewed.

## Spanning trees with prescribed odd vertices under Ore's condition (Wang and Wu, arXiv 2612.41223, Question 4.2): no counterexample

Checked 28 December 2026: Answered yes by others: a proof was posted by the GitHub user ishanpakuwal on 26 December 2026, and another, checked in Lean, in [hexagon 2612.09657](https://hexagonmath.org/abs/2612.09657) (27 December 2026).

Let G have order n and satisfy d(x) + d(y) ≥ n + 1 for every nonadjacent pair. The question asks whether, for every
nonempty set S ⊆ V(G) of even size, G has a spanning tree in which the vertices of S have degree 1 or 3 and all other
vertices have degree 2. The paper proves this when the degree-sum bound also holds on the edges inside S (Theorem 1.2),
so only sets S containing an adjacent pair x, y with d(x) + d(y) ≤ n are open.

`src/dec2026/ore_trees.c` tests every such pair (G, S) by exhaustive backtracking: the tree grows from vertex 0, each new
vertex gets its target degree (both 1 and 3 are tried on S), and the children of each vertex are added in increasing
order, so every tree is generated once. On all 112 connected graphs of order 6, with the Ore condition switched off, it
finds the same 1,627 failing pairs as a brute-force enumeration of all spanning trees (`src/dec2026/ore_trees_brute.py`).
The Ore condition forces minimum degree 3 and, at order 11, at least 33 edges, so `geng -c -d3` with that edge bound
loses nothing (at order 10 the bound of 27 edges gives the same 22,103 Ore graphs).
Order 12 needs a different generator: the complement of an Ore graph has degree sum at most n − 3 on every edge, a
hereditary condition suited to vertex-by-vertex extension.

| n | connected graphs with δ ≥ 3 | Ore graphs | with an adjacent pair of degree sum ≤ n | open sets S tested | failures |
|---|---|---|---|---|---|
| 6 to 9 | 87,000 | 1,587 | 202 | 14,100 | none |
| 10 | 5,203,110 | 22,103 | 8,101 | 1,145,936 | none |
| 11 | 89,295,776 (with at least 33 edges) | 1,021,541 | 121,039 | 40,466,032 | none |

No earlier check was found (arXiv, OEIS and GitHub search, 26 December). Unreviewed.

## Universally decomposable near-regular tournaments of orders 12 and 14 (arXiv 2612.36766, Problem 5.1): no counterexample so far

A tournament of even order n is near-regular if half its vertices have out-degree n/2 and half n/2 − 1. It is universally
decomposable if for every k ≥ n/2 and every sequence of positive lengths summing to n(n − 1)/2 its arcs split into k
directed trails of those lengths. The paper shows that all near-regular tournaments of order at most 11 have this property,
that some of every even order n ≥ 16 do not, and asks about orders 12 and 14.

It is enough to take k = n/2 (a longer list is reached by cutting one trail into pieces). Then every trail is open,
starts at a distinct vertex of out-degree n/2 and ends at a distinct vertex of out-degree n/2 − 1, so
`src/dec2026/tourn_ud.c` places the k − 1 shortest trails by exhaustive backtracking (after quick randomized attempts) and
accepts when the remaining arcs are weakly connected, since they then form one open Euler trail between the two unused
end vertices. It reproduces the paper's results at orders 4 to 10 (13,333 tournaments at order 10, every one of the 1,747
length multisets) and finds the failure of the paper's construction at orders 16 and 18 (`src/dec2026/tourn_ud_example.py`)
for the lengths 1, …, 1 and the rest.

The paper's counterexamples use the lengths 1, …, 1 and the rest, where the n/2 − 1 trails of length one must form a
matching from the out-degree-n/2 half V⁺ to the other half V⁻. Such a matching is missing only if some a vertices of V⁺
send all their arcs into V⁻ to b ≤ a − 2 vertices. Counting the out-degree of those a vertices gives b ≥ (a + 1)/2, and
counting the out-degree of the n/2 − b vertices of V⁻ that beat all a of them gives n/2 − 1 ≥ a + (n/2 − b − 1)/2.
Together these force n ≥ 16, so at orders 12 and 14 that list can fail only through the connectivity of the remaining
arcs, and any other counterexample would use other lengths.

At order 12 there are 19,434,757 near-regular tournaments (`gentourng -d5 -D6`) and 19,858 multisets of six lengths.

| Run | Tournaments | Length multisets | Checks | Result |
|---|---|---|---|---|
| order 12, five shortest lengths summing to at most 25, and the nearly equal ones | all 19,434,757 | 1,183 | 22,991,317,531 | all decomposable |
| order 12, every multiset | 11,610,096 (76 of 128 parts; stopped 27 December) | 19,858 | 230,553,286,368 | all decomposable |
| order 14, random walks from a circulant (`src/dec2026/tourn_sample.c`) | 900,000 samples | 493 | | all decomposable |
| order 14, samples with a near-Hall obstruction built in (`src/dec2026/tourn_constrained.c`) | 8,685,000 samples (1,737 batches of 5,000; stopped) | 1,336 | | all decomposable |

The constrained samples at order 14 fix a set A of 4 or 5 vertices of V⁺ whose arcs into V⁻ all go to 3 or 4 vertices,
the closest the counting argument allows to the paper's obstruction, and then randomize every other arc. The same sampler
at order 16 with 5 and 3 vertices finds the paper's failure in every sample. The order-14 runs are samples, not a complete
search.

## Locally irregular 2-colourings of snarks (Botler and Lomenha, arXiv 2612.37965, Conjecture 2): no counterexample so far

Moved to [its own page](snarks-local-irregularity.md): every snark of girth at least 4 with at most 24 vertices has a
locally irregular 2-colouring.

## Cops and attacking robbers: a 13-vertex graph with cc − c = 2, and cc = 4 first at 12 vertices (arXiv 2612.35905, Question 7.2)

In Cops and Attacking Robbers the robber may move onto an adjacent cop and remove it. The least number of cops that always
win is cc(G), and c(G) ≤ cc(G) ≤ min(γ(G), 2c(G)), where γ is the domination number. The paper (Brendle, Lacaze-Masmonteil
and Ueckerdt) gives a 14-vertex graph with c = 2 and cc = 4. Question 7.2 asks for the least order of a connected graph with
cc − c ≥ 2, and the text after it asks for the least order of a connected graph with cc = 4. R. Shankar answered both first
([RyGuy108/conjecture-lab](https://github.com/RyGuy108/conjecture-lab/tree/main/problems/attacking_robber_small), 24 December 2026, two days before this section), with the same
two graphs, and also showed that 13 is the least order for cc − c ≥ 2. Found by our recheck on 30 December 2026.

`src/cops/cops.c` solves both games exactly by retrograde analysis over all cop positions (cops may pass; cops place first,
then the robber, who may not attack on placement). `src/cops/cops_check.py` is a separate implementation by an attractor
computation on an explicit game graph. Both give c(C₇) = 2, cc(C₇) = 3, c = 1 and cc = 2 for the path P₄, and c = 3 for
the Petersen graph. Since cc ≤ γ, only graphs with γ ≥ 4 can have cc ≥ 4. On n vertices these have maximum degree at most
n − 4.

| Graphs | γ ≥ 4 | cc = 4 |
|---|---|---|
| all connected graphs with at most 10 vertices | 9,862 | none (c = 2, cc = 3 for 148 graphs on 10 vertices; the rest cc ≤ 2) |
| all 566,987,982 connected graphs on 11 vertices with maximum degree ≤ 7 (every graph with γ ≥ 4 has maximum degree ≤ n − 4) | 738,353 | none (18,437 with c = 2, cc = 3; the rest cc ≤ 2) |
| all 333,204,830 connected graphs on 12 vertices with every degree between 2 and 5 | 3,917,799 | 1 (the cubic one below, c = 3); none with c = 2 |
| connected circulants on 11 to 16 vertices | 29 | none |
| cubic graphs on 12, 14, 16 vertices | 45, 509, 4,060 | 1, 9, 49, all with c = 3 |
| graphs on 12 vertices with degrees 3 and 4; quartic graphs on 12 and 13 vertices | 6,123; 6; 185 | 1 (the cubic one below) |
| C₄-free graphs with minimum degree ≥ 3 on 12, 13, 14 vertices | 4, 158, 4,297 | 1 (c = 3); 7, one with c = 2; 47, one with c = 2 |

The one C₄-free graph on 14 vertices with c = 2 and cc = 4 is isomorphic to the paper's graph G₂ (Construction 3.2),
which the paper proves has c = 2 and cc = 4. This is a check on the programs.

The C₄-free graph G₁₃ on 13 vertices with edges 0–5, 0–7, 0–8, 0–12, 1–6, 1–7, 1–11, 2–6, 2–8, 2–10, 3–7, 3–9, 3–10, 4–8,
4–9, 4–11, 5–10, 5–11, 5–12, 6–9, 6–12, 9–12, 10–11 (graph6 `` L?ABEagE`gH``c ``; 23 edges, degrees 3 and 4, three
triangles, 8 automorphisms) has c = 2 and cc = 4. Both programs find that one cop loses and two cops win the ordinary
game, and that three attacking cops lose and four win. So cc − c = 2 on 13 vertices, one fewer than the paper's G₂, and the
least order asked for in Question 7.2 with k = 2 is at most 13. It is at least 12, since no graph on 11 or fewer vertices
has cc ≥ 4. On 12 vertices, no graph with every degree between 2 and 5 has c = 2 and cc = 4; graphs with a vertex of degree 1
or of degree 6 to 8 remain, so 12 is not yet excluded.

The cubic graph on 12 vertices with edges 0–5, 0–7, 0–8, 1–6, 1–7, 1–11, 2–6, 2–8, 2–10, 3–7, 3–9, 3–10, 4–8, 4–9, 4–11,
5–10, 5–11, 6–9 (graph6 `` K?ABEagE`gH_ ``) has girth 5, 16 automorphisms, γ = 4, c = 3 and cc = 4, again by both programs.
No graph on 11 or fewer vertices has cc = 4, so the least order of a connected graph with cc = 4 is 12. G₁₃ is this graph with one
vertex joined to 0, 5, 6 and 9, and the edge 10–11 added.

## Dynamic colourings of planar graphs (arXiv 2612.15099, Conjecture 1)

An r-dynamic (or r-hued) colouring is a proper colouring in which every vertex v sees at least min(r, d(v)) colours on its
neighbours; χ_r(G) is the least number of colours. Song, Fan, Chen, Sun and Lai (Discrete Math. 2014) conjectured that
every planar graph has χ_r ≤ r + 3 for r ≤ 2, χ_r ≤ r + 5 for 3 ≤ r ≤ 7, and χ_r ≤ ⌊3r/2⌋ + 1 for r ≥ 8. The cases r ≤ 2
are proved. For r = 3 the best published bound is 9 (Y. Shmalo claims 8, Zenodo [doi:10.5281/zenodo.25159873](https://doi.org/10.5281/zenodo.25159873), 13 December 2026, not reviewed), and for r ≥ 8 it is about 2r. Gutiérrez and Ugarte (the paper above)
give planar 3-trees with χ_r = ⌊(3r − 1)/2⌋, meeting the bound for r = 4, 5, 6, 7, 9, and report no computer search.

`src/dec2026/rdyn.c` decides by exact backtracking whether a graph has an r-dynamic colouring with the conjectured number
of colours, for every r from 3 to the maximum degree. A graph with n vertices can only fail when the bound is below n, so
for n ≤ 11 this tests r = 3, 4 and 5. As controls it finds χ₄ = 6 for the paper's 6-vertex outerplanar example and χ₆ = 7
for the fan on 7 vertices, and with every bound lowered it reports those graphs as failing.

| Graphs | Tests (graph, r) | Within the bound |
|---|---|---|
| all 71,885 connected planar graphs on 9 vertices | 71,883 | all |
| all 1,052,805 connected planar graphs on 10 vertices | 2,103,958 | all |
| all 17,449,299 connected planar graphs on 11 vertices | 51,915,555 | all |

No counterexample to 11 vertices. Graphs with 12 vertices need a planar-graph generator (plantri), since filtering all
12-vertex graphs for planarity is out of reach.

## Bounded ratios of Lorentzian matrices (Tang and Wang, arXiv 2612.38194, Conjecture 1.6)

A symmetric matrix with nonnegative entries is Lorentzian if it has at most one positive eigenvalue. For an integer
vector h with entries summing to 1, put R_h(P) = ∏ p_ii^{h_i(h_i−1)/2} ∏_{i<j} p_ij^{h_i h_j} and d(h) = (Σ h_i² − 1)/2.
Conjecture 1.6 says R_h(P) ≤ 2^{d(h)} for every Lorentzian P with positive entries. By their Proposition 1.7 it is
equivalent to C(u_s) = 2^s for every s ≥ 1, where u_s has s + 1 entries 1 and s entries −1 and C(u_s) is the supremum
of R over positive Lorentzian matrices of order 2s + 1. They prove 2^s ≤ C(u_s) < (4√3)^s and report no computer
search. Prior work (30 December): GitHub code for the paper number shows a Lean formalisation of the definitions
(rainwangphy/aftd) without a proof or counterexample, and desenyon/SolvedMath paper 42, which answers a question of Jung
about the polygon construction of Proposition 5.4, not Conjecture 1.6.

`src/lorentzian/search.py` climbs in log-entry space from the all-ones matrix, keeping only moves that leave at most one
positive eigenvalue. R is unchanged by scaling P and by P → DPD, and the diagonal entries at +1 positions do not occur
in R, so they are held near 0, where lowering them only lowers the eigenvalues. A matrix with R > 2^s is rounded to
rationals and rechecked exactly (positive entries, inertia by exact elimination, R exactly) before it is reported. As a
control, s = 1 reaches R = 1.99999999729, just below the known value 2.

| s | order | runs | best R | 2^s |
|---|---|---|---|---|
| 1 | 3 | 6 restarts (control) | 1.99999999729 | 2 |
| 2 | 5 | 400 restarts | 3.66726211606 | 4 |
| 3, 4 | 7, 9 | 400 restarts each, stopped at the 3-hour limit with no result saved | | |
| 5 | 11 | not run | | |

Proposition 4.3 of the paper describes the extremal matrices through Euclidean points, which removes the eigenvalue
constraint: with a₁, …, a_s, b₁, …, b_s ∈ ℝ^d and q₁, …, q_s > 0, C(u_s) = 2^s · sup F_s, where
F_s = ∏_{i<k} |a_i − a_k|² · ∏_{j<l} (|b_j − b_l|² + q_j + q_l) · ∏_j q_j / ∏_{i,j} (|a_i − b_j|² + q_j), so the
conjecture says F_s ≤ 1. `src/lorentzian/euclidean_search.py` maximises log F_s with exact gradients and L-BFGS-B, and
maps a point back to a matrix P_κ (equations 4.7 and 4.8 of the paper). We checked that map independently on random
points: P_κ has positive entries and exactly one positive eigenvalue, and R(P_κ) → 2^s F_s as κ → 0, so a point with
F_s > 1 would give a counterexample. A run with F_s > 1 + 10⁻⁹ is sent to the exact check of `search.py`; none was.
`src/lorentzian/euclidean_table.py` runs the whole table with fixed seeds, 1,230 restarts in all (log in
`src/lorentzian/euclidean_table.log`):

| s | order | dimensions d | restarts | max F_s | best R | 2^s |
|---|---|---|---|---|---|---|
| 1 | 3 | 1 | 10 | 1.00000000000000 | 2.00000000000 | 2 |
| 2 | 5 | 1, 2, 4 | 200 | 1.00000000000001 | 4.00000000000 | 4 |
| 3 | 7 | 1, 2, 3, 6 | 330 | 0.99999999999991 | 8.00000000000 | 8 |
| 4 | 9 | 1, 2, 4, 8 | 300 | 0.99999999999893 | 16.0000000000 | 16 |
| 5 | 11 | 2, 5 | 160 | 0.99999999993617 | 31.9999999980 | 32 |
| 6 | 13 | 2, 6 | 120 | 0.99999999985970 | 63.9999999910 | 64 |
| 8 | 17 | 3, 8 | 80 | 0.99999999864951 | 255.999999654 | 256 |
| 10 | 21 | 4 | 30 | 0.99999965794152 | 1023.99964973 | 1024 |

Every s reaches F_s = 1, the conjectured supremum, to within rounding (at s = 2 the excess is 10⁻¹⁴, floating-point
error), and none goes beyond it. This is a local search, not a proof for any s.

## Cubic graphs without connected s-partitions: a 30-vertex graph with no 9-partition (Barát, Blázsik, Máčajová and Mazák, arXiv 2612.40746)

Checked 28 December 2026: Disproved by others on 27 December 2026 for every s ≥ 53868: [1337isnot1337/solved-conjectures](https://github.com/1337isnot1337/solved-conjectures/blob/main/results/connected-edge-partitions/README.md) builds a 3-connected cubic graph with 267s edges and no s-partition, from blocks attached to a non-Hamiltonian cubic bipartite graph, with a Lean proof. So the conjecture is false. Whether it holds for 5 ≤ s < 53868 is open; our search covers only graphs on at most 10 vertices.

An s-partition of a graph splits its edge set into the edge sets of connected subgraphs with s edges each, except that
one part has the remaining |E| mod s edges when s does not divide |E|. Jünger, Reinelt and Pulleyblank conjectured in
1985 that every 3-edge-connected graph has an s-partition for every s (Conjecture 1.1 of the paper, open when the paper
appeared and since disproved for s ≥ 53868, as noted above). Known:
s = 2 for connected graphs with an even number of edges (Kotzig), s = 3 for 2-edge-connected graphs, s = 4 for
3-edge-connected graphs, and every s for 4-edge-connected graphs. The paper shows that 2-edge-connectivity is not enough,
even for simple cubic graphs: for every s ≥ 4 there is a cubic 2-edge-connected graph with s dividing the number of
edges and no s-partition (Theorem 1.2). Its explicit examples are G₄ for s = 4 (40 vertices, 60 edges) and a graph with
88 vertices for s = 6. For s = 5 and s ≥ 7 it uses rings R_s(B_t) of s blocks with s(14 + 8t) vertices, t chosen large
enough; for s = 9 the least t its proof allows is t = 1, which gives 198 vertices. It makes no claim about smallest
examples.

`src/spartition/spart.c` decides s-partitions by building parts from the lowest unused edge, each connected edge set
once, and remembering failed states. `src/spartition/brute.py` tries every set partition of the edges; the two agree on
all 992 connected graphs with 4 to 7 vertices at every s. `src/spartition/xcover.py`, a third program, lists all
connected s-edge subgraphs and solves the exact cover. Controls: spart finds no failure where a theorem rules one out
(connected graphs to 8 vertices at s = 2, 2-edge-connected graphs to 8 vertices at s = 3, 3-edge-connected graphs to 9
vertices at s = 4), and spart and xcover both find that the paper's G₄ has no 4-partition.

| Graphs | s | Result |
|---|---|---|
| all 3-edge-connected graphs with 5 to 10 vertices (5,289,270) | every s from 5 to \|E\| − 1 (104,295,180 pairs) | every one has an s-partition |
| all 2-edge-connected cubic graphs with 4 to 18 vertices (44,327) | every s from 4 to \|E\| − 1 | every one has an s-partition |
| rings of up to 8 two-terminal gadgets with at most 42 vertices (452,724 that are 2-edge-connected; gadgets from cubic graphs on at most 10 vertices with one edge removed, and the paper's block) | every s ≥ 4 dividing \|E\| | 93 without an s-partition: s = 4 at 40 vertices, s = 9 at 30, 36 and 42 vertices |
| all 2-edge-connected cubic graphs on 24 vertices | every s ≥ 4 dividing \|E\| | not finished: 2 of 16 parts ran for 4.6 hours and were stopped with no result |

The paper's block B is two copies of K₄ minus an edge, whose two vertices of degree 2 are joined in pairs to two new
vertices u and v (10 vertices, 14 edges). The ring R₃(B) takes three copies of B and joins v of each to u of the next.
It is simple, cubic and 2-edge-connected, with 30 vertices and 45 edges (graph6
`]^??W]GP?????B?B_??????K??w?p??G_?????????@_??F????????????W???F???W_?_?P?`), and it has no 9-partition: none of its
25,692 connected 9-edge subgraphs can be combined five at a time into a partition of the edges. Both spart and xcover
find this, and `python verify/check_spartition.py <graph6> 3 9` checks it again from the description above. It does
have 3- and 5-partitions. So a cubic 2-edge-connected graph without a 9-partition exists on 30 vertices, against 198 for
the paper's construction. The four rings found at 30 vertices are this one graph up to isomorphism. For s = 9 the
number of vertices must be a multiple of 6, and no such graph has at most 18 vertices; the search of 24 vertices would
show whether 30 is the least. For s = 4 the rings give nothing below the paper's 40 vertices. No counterexample to
Conjecture 1.1 was found.

## Multiplicative Merino–Welsh inequality for multigraphs (Conde and Merino; arXiv 2612.39953): no counterexample

For a connected loopless bridgeless multigraph G let A(G) = T_G(2, 0), the number of acyclic orientations,
D(G) = T_G(0, 2), the number of totally cyclic orientations, and B(G) = T_G(1, 1), the number of spanning trees. Conde
and Merino conjectured A(G)D(G) ≥ B(G)². For general matroids the inequality is false (Beke, Csáji, Csikvári and Pituk).
arXiv 2612.39953 (da Fonseca and Goyal, 23 December) proves it for simple graphs and, with a factor (15/14) raised to the
number of extra parallel edges, for multigraphs, and states that the multigraph case remains open. The digon has
A = D = B = 2, so equality can hold. Issue 44 of 1337isnot1337/solved-conjectures works on a proof; we found no
exhaustive search of small multigraphs. Checked 28 December 2026: J. Chen (arXiv 2612.32558, 19 December 2026) proves
the inequality for multigraphs of minimum degree at least 3 and for multigraphs with at most two vertices of degree 2.

`src/merinowelsh/mw.c` computes A and D exactly from the random-cluster sum by a recurrence over vertex subsets, and B by
the weighted matrix-tree determinant. `src/merinowelsh/brute.py` counts acyclic and strongly connected orientations and
spanning trees directly; the two agree on 12 random multigraphs. For K₅, mw.c gives A = 120, B = 125 and D = 544, the
number of strongly connected tournaments on 5 vertices.

| Vertices | Multigraphs (bridgeless, over every connected simple graph) | Least A·D/B² |
|---|---|---|
| 2 to 6 | multiplicities at most 4, at most 6 extra edges: 579,184 | 1 |
| 7 | multiplicities at most 4, at most 7 extra edges: 42,032,567 | 1 |
| 8 | multiplicities at most 3, at most 4 extra edges: 35,101,299 over all 11,117 connected graphs (4 parts; the fourth, 7,048,530, run 30 December) | 1.6875 |

The least ratio is 1 up to 7 vertices, attained by trees with every edge doubled, where A = D = B = 2^(n−1). At 8
vertices those trees need 7 extra edges, more than the limit of 4, and the least ratio found is 1.6875.

Chen's theorem leaves open the multigraphs with at least three vertices of degree 2. `src/merinowelsh/unicyclic8.py`
takes every 8-vertex multigraph of this kind whose simple graph is unicyclic and which has 5 or 6 extra edges, beyond
the cap above: 2,807 up to isomorphism (774 with 5 extra edges, 2,033 with 6), from all 89 unicyclic graphs. It counts
acyclic and strongly connected orientations directly. No violation; the least ratio is 4/3, for a triangle of single
edges with the other five edges doubled (A = 6 · 2⁵ = 192, D = 2 · 2⁵ = 64, B = 3 · 2⁵ = 96).

## Regular graphs with no good bisection (Shapko, Yurov, Iarochkin, Mamleev and Solganik, arXiv 2612.27709, Question 8.7): no counterexample

Claim asked about: is there a regular graph with no bisection (parts differing in size by at most one) in which every vertex v
has at least floor((d(v) - 1)/2) neighbours in the other part? No earlier answer found (GitHub, arXiv, 30 Dec 2026).
`src/dec2026/sweep30/bisect.cpp`, exhaustive backtracking over bisections, on every connected d-regular graph from `nauty-geng`:

| d | Orders | Result |
|---|---|---|
| 3 | 12 to 20 (510,489 graphs on 20) | every graph has such a bisection |
| 4 | 10 to 15 (805,491 on 15) | every graph has one |
| 5 | 10, 12, 14 (3,459,383 on 14) | every graph has one |
| 6 | 10 to 13 (367,860 on 13) | every graph has one |
| 7 | 10, 12 | every graph has one; 14 did not finish |
| 8 | 10 to 13 (10,786 on 13) | every graph has one |

## Two-quasi-bisections of cubic graphs (arXiv 2612.24444, Conj. 1.6): no counterexample

Claim: every cubic graph has a 2-quasi-bisection, a partition (A, B) with ||A| - |B|| <= 2 in which every vertex has at most one
neighbour in its own part. No counterexample found in print or on GitHub (30 Dec 2026).
`src/dec2026/sweep30/qbis.cpp` (backtracking) finds one in every connected cubic graph on at most 22 vertices: 510,489 graphs on 20 and
7,319,447 on 22. A disconnected cubic graph inherits one by swapping the parts of components as needed.

## Mostar index maximisers (arXiv 2612.45132, Conj. 1.1): no counterexample

Claim: among connected graphs on n vertices the Mostar index, the sum over edges uv of |n_u(v) - n_v(u)|, is largest for K_{n/3}
joined to an independent set of 2n/3 vertices. No earlier claim found (GitHub, 30 Dec 2026).
`src/dec2026/sweep30/mostar.cpp` on every connected graph: on 9 vertices the maximum is 90, on 10 vertices (11,716,571 graphs) it is 126,
each reached only by K_3 joined to an independent set (6 and 7 vertices), as predicted; K_3 joined to b independent vertices has
Mostar index 3b(b - 1).

## Perfect matchings of 3-connected cubic graphs (arXiv 2612.43547, Conj. 1.2): no counterexample

Claim: a 3-connected cubic graph on 2n vertices has at most L_n + 2 perfect matchings (L_n the Lucas numbers), with equality only
for the prism (n even) and the Moebius ladder (n odd). No earlier claim found (GitHub, 30 Dec 2026).
`src/dec2026/sweep30/pmat.cpp` on every 3-connected cubic graph with 2n <= 22 (30,468, 396,150 and 5,909,292 graphs on 18, 20 and 22
vertices): no violation, and exactly one equality graph on each order. On 18 vertices it is the Moebius ladder (78 matchings) and on
20 the prism (125); the one on 22 vertices was not identified. The earlier check reached 20 vertices.

## Copies of small trees (arXiv 2612.35997, Conj. 2): no counterexample

Claim: if T is a tree with t edges and H an n-vertex graph of average degree d >= t - 1, then H has at least n (d)_t labelled
copies of T, where (d)_t = d(d - 1)...(d - t + 1). No earlier claim found (GitHub, 30 Dec 2026).
`src/dec2026/sweep30/trees.cpp` counts injective homomorphisms of all 24 trees with at most 6 edges into every graph on 8 and 9
vertices (12,346 and 274,668 graphs): no violation, and the smallest ratio of copies to n (d)_t is exactly 1 for every t,
reached for example by complete graphs, where the two sides are equal.

## Well-ve-covered graphs of girth 8 (arXiv 2612.08962, Conj. 5.5): no counterexample, dropped

Claim: no connected well-ve-covered graph has minimum degree at least 2 and girth 8. Proved by others before our search:
I. Mogensen (Zenodo 24965549, 8 Dec 2026), Z. He (Zenodo 10.5281/zenodo.25025204, 9 Dec 2026), and in Lean 4 by
github.com/sakusakushiitake/well-ve-covered-girth-eight (13 Dec 2026) and github.com/Matthew-Eucaristo/well-ve-covered-girth-eight
(14 Dec 2026), as collected in lefttosolve2/open-math-agents issue 351777. Our search agrees:
`src/dec2026/sweep30/wve.cpp` finds no such graph on at most 18 vertices (19, 53, 130 and 407 connected graphs of girth 8 on 15 to
18 vertices) and reproduces the known well-ve-covered graphs C_6, C_7, C_9 and a 10-vertex graph of girth 6.

## Skipped

- arXiv 2612.29742, Conj. 6.6 (averaged matching polynomials are real-rooted): a proof candidate has been public since 21 December (the-omega-institute/trureturing issue 46279).
- arXiv 2611.38934, Conj. 10.1 (partition parity bias): a proof of a parity-bias conjecture of this type is on Zenodo, and a GitHub issue covers the even case.
- arXiv 2612.37690 (area/bounce procedure): verified by the author to n = 14, proof announced.

## Total acquisition on the triangular grid (arXiv 2612.32412)

False, but refuted by others a day earlier (rediscovered here at n = 23): see [triangular-acquisition](triangular-acquisition.md).

## Not yet examined

2612.15484 (strong edge colouring of bipartite graphs, Ore-degree), 2612.18870 (bonsai trees determine a tree, checked to 26 vertices; read, low priority: the invariants carry far more information than there are trees), 2611.39941 (p-adic valuation of A392714), 2612.11603 (gcd of central binomials; an odd-row counterexample is already public, formal-conjectures issues 11179 and 9803).
Added on 24 December: 2612.02839 (weighted burning, ceil(sqrt(n w_max)) rounds for trees), 2612.20358 (concurrence sum bound).
The line "no earlier claim found" that stood here rested on issue search only. GitHub code search (24 December) shows active work by others on
2612.15484 (lflowers01/bipartite-strong-edge-ore), 2612.18870 and 2612.02839 (rainwangphy/aftd), and 2612.20358 (DelicateNorman/pc-open-questions-20261216).
Only listings were found for 2611.39941 (2612.38194 is now examined above). 2611.39941 needs c(p) for primes p ≥ 23, a sum over permutations of 46 or more points, beyond the authors' p ≤ 21; set aside. The same search also shows others working on 2612.27023, 2612.21013, 2612.26228 and 2606.21532; not read yet.
