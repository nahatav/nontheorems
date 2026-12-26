# Dupuis–Wagon conjecture on Hamilton paths in vertex-transitive graphs

## Statement

A connected graph is H*-connected if it is Hamilton-laceable when bipartite (a Hamilton path joins every pair of vertices
in opposite colour classes) and Hamilton-connected otherwise (a Hamilton path joins every pair of vertices).

> Every Hamiltonian vertex-transitive graph is H*-connected, except the cycles Cₙ with n ≥ 5 and the dodecahedral graph.

This is Conjecture 1.1 of arXiv 2612.40234 (Li and Han, 24 December 2026), which combines the vertex-transitive cases of
Questions 4.1 and 4.3 of M. Dupuis and S. Wagon, *Laceable knights*, Ars Math. Contemp. 9 (2015) 115–124. In Wagon's
original form every connected vertex-transitive graph is H*-connected apart from the cycles, the dodecahedron and the four
known non-Hamiltonian vertex-transitive graphs (Petersen, Coxeter and their triangle-replaced versions).

## What is known

MathWorld (entry "H*-Connected Graph") records that the conjecture has been verified for all vertex-transitive graphs with
up to 31 vertices. Li and Han prove that almost all vertex-transitive graphs are Hamilton-connected and almost all
bipartite ones Hamilton-laceable, so a counterexample would be rare. Chen and Quimpo (1981) settle connected Cayley
graphs of degree at least 3 on abelian groups of odd order. Prior-work search (26 December 2026; OEIS, GitHub, web):
no check beyond 31 vertices found.

## What we checked

Since the graphs are vertex-transitive, it is enough to join vertex 0 to every admissible end. `src/vertextransitive/hstar.c`
searches for each Hamilton path by depth-first search with exhaustive pruning (an unvisited vertex keeps two available
neighbours, forced moves, the unvisited part stays connected), and when its node limit is reached it tries randomized
restarts. Every path found is checked edge by edge. A report of no path comes only from a completed exhaustive search.
Controls: the dodecahedron fails at exactly 6 of its 19 ends, the Petersen and Coxeter graphs and the cycles fail, and the
cube, Heawood, Desargues and K₃,₃ pass. These all agree with an independent bitmask dynamic program
(`src/vertextransitive/hamdp.c`). Vertex-transitivity of every named graph was confirmed with nauty
(`src/vertextransitive/vtcheck.sh`: one canonical form with a single vertex fixed, for every choice of that vertex).

| Family | Graphs | Orders | Result |
|---|---|---|---|
| Archimedean solids with icosahedral or octahedral symmetry (coordinates; truncations built combinatorially) | 11 | 24–120 | all H*-connected |
| Symmetric cubic graphs: Nauru, Tutte 8-cage, Dyck, Foster (LCF notation), the Klein cubic graph and the Biggs–Smith graph (coset graphs of PSL(2,7) and PSL(2,17)); also the vertex-transitive cubic graphs with LCF codes [15, −15]²⁰ and [−7, 7]²⁴ | 8 | 24–102 | all H*-connected |
| Triangle replacements T(G) of the symmetric cubic graphs above and of K₄, K₃,₃, the cube, Petersen, Heawood, Möbius–Kantor, Pappus, the dodecahedron and Desargues (vertex-transitive because G is arc-transitive) | 13 so far; T(Foster) and T(Biggs–Smith) running | 12–168 | all H*-connected except T(Petersen), a known non-Hamiltonian exception |
| Vertex-transitive generalized Petersen graphs GP(n, k), k² ≡ ±1 (mod n), n ≤ 120 | 134 of 238 so far | 10–240 | all H*-connected except GP(5, 2), the Petersen graph |
| Coset graphs Cos(G, H, D) of PSL(2,p), p = 7, 11, 13, 17, valency 3 or 4, isomorphism classes by nauty | 192 (running) | 42–220 | all finished ones H*-connected except the triangle-replaced Coxeter graph (84 vertices), a known exception, found without being looked for |

The coset-graph search reaches every vertex-transitive graph in principle (Sabidussi), here restricted to subgroups H found
from one or two random generators. The runs continue with PGL(2,11), PGL(2,13), A₆, S₆, A₇ and S₅, and with cubic
Cayley graphs of dihedral groups, Frobenius groups Z_p ⋊ Z_k, A₅, S₅, S₄ × Z₂ and A₄ × Z_k.

## Result

Open. No counterexample among the vertex-transitive graphs above, which go beyond the 31 vertices of the published check.
Unreviewed.
