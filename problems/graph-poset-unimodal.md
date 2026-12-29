# Unimodal intervals in the poset of graphs (arXiv 1806.01821, Conjecture 5.2)

## Statement

### Source

J. P. Smith, *The poset of graphs ordered by induced containment*, arXiv 1806.01821 (J. Combin. Theory Ser. A, 2019).
Unlabelled graphs are ordered by H <= G when H is an induced subgraph of G; G^c is the subposet of connected graphs.
Both posets are graded by the number of vertices.

> Conjecture 5.2. All intervals of G and G^c are unimodal.

That is: for H <= G, the number of graphs F (up to isomorphism) with H <= F <= G and k vertices should rise and then fall as k grows.

## What is known

### Prior work

- The question for G was already answered in effect. Pouzet and Rosenberg (1986) asked whether principal downsets of finite relational structures are rank-unimodal;
  Stanton (1987) found partitions where they are not, and Vatter's survey (arXiv 2602.16355, 2026) notes that the disjoint union K8 + K8 + K4 + K4 (24 vertices) is a graph counterexample.
  Neither cites Smith's conjecture. Our contribution for G is only the smallest example (8 vertices).
- For G^c, a union of cliques is not connected, so that example does not apply. Jacobson, Kezdy and Seif found an 11-vertex rooted tree whose poset of subtrees containing the root is not unimodal,
  but that poset counts vertex subsets, not isomorphism classes, so it is a different object.
- Web and GitHub (code, issues) searches on 24 December 2026 found no other treatment of Conjecture 5.2. The connected case appears new.
- On 25 December 2026, one day after our first release, D. Ireland posted [hexagon 2612.07619](https://hexagonmath.org/abs/2612.07619)
  with the same smallest counterexamples (8 vertices, and 7 for connected graphs), found independently. It traces the question for
  the intervals [K1, G] to Goldberg in the 1960s (Vizing 1968) and claims proofs of Conjectures 4.16 and 4.17. Its text is marked as
  AI-generated and not checked by a human.

## What we checked

`src/graphposet/unimodal.cpp` (nauty canonical forms) takes every graph G on n vertices from geng, finds all isomorphism classes of induced subgraphs,
their containment relation, and the rank sizes of every interval [H, G] and [H, G]^c.

| n | graphs | intervals | non-unimodal in G | non-unimodal in G^c |
|---|---|---|---|---|
| <= 6 | 205 | 4,271 | 0 | 0 |
| 7 | 1,044 | 47,084 | 0 | 5 |
| 8 | 12,346 | 1,118,169 | 4 | 15 |
| 9 | 274,668 | 52,648,634 | 0 | 12 |

Lean: `verify/lean/Nontheorems/GraphPoset.lean` checks the connected rank counts of `FEhf?` (1, 1, 1, 3, 2, 3, 1) with the Lean kernel; the all-graphs example needed more memory than was spare.

Independent check: `verify/check_graph_poset.py` recounts the classes with networkx's isomorphism test (no nauty) and gives the same sequences.

### The same paper's other two conjectures: no counterexample

- Conjecture 4.16: for x + y = n, mu(1^n_p, 5^x 4^y_p) = (-1)^y T(n, x), with T the Schroder triangle (OEIS A088617).
- Conjecture 4.17: mu(1^n_p, H^n) = Catalan C_n, for H the house graph.

`src/graphposet/pathmobius.py` represents a graph of disjoint paths as a multiset of path orders (P_a contains disjoint paths b_1..b_k
induced iff sum b + k - 1 <= a), lists the interval, and computes the Moebius function directly. It reproduces the paper's Table 1 exactly.
`src/graphposet/housemobius.py` does the same for copies of any small connected graph (pieces inside one copy must form an induced subgraph of it);
run on copies of P5 it gives the Catalan numbers, matching Theorem 4.1.

Both conjectures hold in every case checked: 4.16 for all x + y = n <= 9, 4.17 for n <= 8. (The n = 9 run for 4.17 was stopped: the interval-by-interval method used about 6 GB of memory.)
No later proof or refutation found (web search, 24 December 2026). D. Ireland claims proofs of both
([hexagon 2612.07619](https://hexagonmath.org/abs/2612.07619), 25 December 2026, AI-generated and unreviewed), so they
are no longer listed as open.

### Rechecked 25 December 2026

With new code that uses its own canonical form instead of nauty or networkx isomorphism
(`verify/recheck_poset_canon.py`): FEhf? and G?zVf_ give the stated rank counts, no connected graph on at most 6 vertices
and no graph on at most 7 vertices gives a non-unimodal interval (all graphs in the networkx atlas). Fresh GitHub code search: nothing.

## Result

### Connected graphs (G^c), smallest counterexample, 7 vertices

Let G be the 6-cycle a1 b1 a2 b2 a3 b3 with one more vertex c joined to a1, a2, a3
(equivalently, K4 with the three edges of one triangle subdivided; graph6 `FEhf?`). Its connected induced subgraphs, up to isomorphism, by order:

| vertices | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| classes | 1 | 1 | 1 | 3 | **2** | 3 | 1 |

So [K1, G]^c is not unimodal (3, 2, 3). The 5-vertex classes are the path P5 and the banner (a 4-cycle with a pendant vertex), with degrees 1,2,2,2,3; the 6-vertex ones are C6 (delete c),
and two graphs with degrees 2,2,2,2,3,3 and 1,1,2,2,3,3. The same G also gives [K2, G]^c with ranks 1, 1, 3, 2, 3, 1 and [P3, G]^c with 1, 3, 2, 3, 1.

### All graphs (G), smallest counterexample, 8 vertices

For G = `G?zVf_` (vertices 0..3 against 4..7; 0 and 1 joined to all of 4..7, 2 to 4, 6, 7, and 3 to 5, 6, 7),
the induced subgraphs up to isomorphism number 1, 2, 3, 6, **5**, 6, 2, 1 by order. `GQhVUg` gives the same sequence.
