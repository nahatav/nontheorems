# Conjectures from recent papers, tested 24 Dec 2026 (firing 06:19)

| Source | Claim | Tested here | Result |
|---|---|---|---|
| arXiv 2305.00279, Conj. 1 | Cay(S_n,T), T transpositions, is integral only if G_T is a generalised complete multipartite graph | all connected non-cographs with 4-10 vertices | no counterexample |
| arXiv 2512.12874 (closing remarks) | every graph has at least n/3 minimal forts | all connected graphs, 3-10 vertices; two joined copies of every connected graph with 3-6 vertices, at every root | no counterexample |
| arXiv 2506.03620, Conj. 1.4 and 1.5 | 13/66 <= pi(a,b)/pi(ab-a-b) <= 1/2 for coprime 3 <= a < b | a = 3-60 with ab-a-b <= 2*10^7; a = 61-2200 with ab-a-b <= 5*10^6 | no counterexample; equality only at the two pairs the authors name |
| arXiv 2611.03879, N2b | Laplacian energy >= 2(n - alpha), connected graphs | all connected graphs, 6-10 vertices; about 4.3 million blow-ups of graphs with 2-7 vertices, up to thousands of vertices | no counterexample; blow-up search only reaches equality at complete graphs |

Notes
- Cayley. Cographs are always integral (joins and disjoint unions only add commuting class sums), and every connected cograph is
  generalised complete multipartite, so only non-cographs matter. Filter: integral Laplacian, then the action on ordered pairs, then on
  triples. The 3x3 rook graph (9 vertices) is the only one to pass the pair test; it fails on triples. Eigenvalues are floating point,
  with the smallest deviation from an integer 0.236, so rounding is not a concern.
- Already proved by others, dropped: induced linear forest bound of arXiv 1911.02332 (arXiv 2403.17568); upper bound on minimal
  forts of trees from arXiv 2404.05963 (arXiv 2605.07298).
- Not searched: C21s of arXiv 2611.03879 (E >= n-1+delta, A non-singular). A determinant estimate suggests only small near-complete
  graphs could fail, and the authors checked up to 11 vertices.

## arXiv 2612.00029, Conjecture 1: fewest connected induced subgraphs with c cut vertices

Checked 28 December 2026: Conjecture 1 was proved by others in Lean on lefttosolve2/open-math-agents (PR 362717, merged 25 December 2026, reviewed in issue 365337), including that the chains are the only minimisers.

Claim: among connected graphs with n vertices and c cut vertices, only the chains Ch(a,c,b) attain the minimum. The authors checked n <= 12 and proved c <= 4 and c >= n-4.
Result: `src/cutvertex/cacti.cpp` computes the exact minimum over all cactus graphs. It equals the chain value for every c up to n = 34. No counterexample.
Not covered: graphs with a block that is not an edge or a cycle, and whether the minimiser is unique.

Code: `src/forts/forts.cpp` (minimal forts), `src/primes/axby.cpp` (arXiv 2506.03620), `src/cayley/` (integral
Laplacian spectra and the action on ordered pairs).
