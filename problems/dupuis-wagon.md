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

Since the graphs are vertex-transitive, it is enough to join vertex 0 to every admissible end. For each end,
`src/vertextransitive/hstar.c` first tries short randomized depth-first searches and Pósa rotations, then an exhaustive
depth-first search with pruning (every unvisited vertex keeps two available neighbours, forced moves, the unvisited part
stays connected) up to a node limit. Every path found is checked edge by edge. Every end the search leaves open, and every
end it reports impossible, then goes to a SAT encoding solved by CaDiCaL (`src/vertextransitive/hpsat_lib.py`: one arc out
of and into each inner vertex, positions in order encoding), whose paths are decoded and checked again
(`src/vertextransitive/drive.py`). So every reported failure has two independent proofs. Controls: the dodecahedron
fails at exactly 6 of its 19 ends, the Petersen and Coxeter graphs and the cycles fail, and the cube, Heawood, Desargues
and K₃,₃ pass. The search, the SAT encoding and a bitmask dynamic program (`src/vertextransitive/hamdp.c`) agree on all of
them. Vertex-transitivity of every named graph and truncation was confirmed with nauty (`src/vertextransitive/vtcheck.sh`:
one canonical form with a single vertex fixed, for every choice of that vertex). Coset and Cayley graphs are
vertex-transitive by construction. Within each family, isomorphic copies were removed with nauty.

| Family | Graphs | Orders | Result |
|---|---|---|---|
| Archimedean solids with icosahedral or octahedral symmetry (coordinates; truncations built combinatorially) | 11 | 24–120 | all H*-connected |
| Symmetric cubic graphs: Nauru, Tutte 8-cage, Dyck, Foster (LCF notation), the Klein cubic graph and the Biggs–Smith graph (coset graphs of PSL(2,7) and PSL(2,17)); also the vertex-transitive cubic graphs with LCF codes [15, −15]²⁰ and [−7, 7]²⁴ | 8 | 24–102 | all H*-connected |
| Triangle replacements T(G) of K₄, K₃,₃, the cube, Petersen, Heawood, Möbius–Kantor, Pappus, the dodecahedron, Desargues, Nauru, the Tutte 8-cage, Dyck and Klein (vertex-transitive because G is arc-transitive) | 15 (with T(Foster) and T(Biggs–Smith)) | 12–306 | all H*-connected except T(Petersen), a known non-Hamiltonian exception |
| Vertex-transitive generalized Petersen graphs: GP(n, k) with k² ≡ ±1 (mod n), n ≤ 120, and GP(24, 5) | 239 | 10–240 | all H*-connected except GP(5, 2), the Petersen graph |
| Coset graphs Cos(G, H, D) of PSL(2,q) and PGL(2,q) for q = 7, 11, 13, of PSL(2,17), and of A₅, S₅, A₆, S₆; valency 3 or 4 | 428 | 40–240 | all H*-connected except the triangle-replaced Coxeter graph (84 vertices), a known exception, found without being looked for |
| Cubic Cayley graphs of non-abelian groups: dihedral (412), Frobenius Z_p ⋊ Z_k (44), A₄ × Z_k, S₄ × Z₂ and A₅ × Z₂ (116), split metacyclic Z_m ⋊ Z_n (87), GL(2,3) (6) | 665 | 32–128 | all H*-connected |
| Regular Z_k covers (k ≤ 8) of K₄, K₃,₃, the cube, Petersen, Heawood, Möbius–Kantor, Pappus, the dodecahedron, Desargues, Coxeter and T(Petersen), kept when vertex-transitive and not isomorphic to a graph above (`covers.py`, `dedupe.sh`) | 46 | 8–112 | all H*-connected except the dodecahedron (a double cover of the Petersen graph), a known exception, found without being looked for |

In all, 1,409 graphs are settled, 1,360 of them with more than 31 vertices. The only failures are the four known
exceptions above. The coset-graph search reaches every vertex-transitive graph in principle (Sabidussi), here restricted
to subgroups H found from one or two random generators. The cyclic covers probe graphs close to the known exceptions; the
only failure among them is the dodecahedron itself.

## Result

Open. No counterexample among the vertex-transitive graphs above, which go beyond the 31 vertices of the published check.
Unreviewed.
