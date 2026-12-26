# The 1/2-conjectures on the domination game

## Statement

C. Bujtás, V. Iršič and S. Klavžar, *1/2-conjectures on the domination game and claw-free graphs*,
[arXiv 2010.14273](https://arxiv.org/abs/2010.14273); both open in google-deepmind/formal-conjectures. In the domination
game, Dominator and Staller alternately choose a vertex that dominates at least one new vertex. Dominator wants the
game short and Staller wants it long. γ_g(G) is the number of moves when Dominator starts and both play optimally.
- *Rall's 1/2-conjecture.* γ_g(G) ≤ ⌈n/2⌉ for every traceable graph G.
- *Conjecture 1.2.* γ_g(G) ≤ ⌈n/2⌉ for every graph with minimum degree at least 2.

## What is known

The paper checks Conjecture 1.2 by computer for all graphs on at most 10 vertices, and reports that the search
becomes slow beyond that. Cycles show the bound would be sharp.

## What we checked

`src/domgame/gamedom.c` plays the game exactly, by minimax over dominated sets. Since
γ_g ≤ 2γ − 1, where γ is the domination number, a counterexample needs 2γ − 1 > ⌈n/2⌉, so by default only those graphs are
played out. Control: playing every graph, it finds exactly the equality cases the paper lists among graphs with diameter
at least 3 and minimum degree at least 2: 5 on 6 vertices, none on 7, 23 on 8 and 5 on 9.

| n | connected graphs | result |
|---|---|---|
| ≤ 9 | 273,192 (all played) | both conjectures hold |
| 10 | 11,716,571 (9,665 played; 239 with δ ≥ 2) | both hold |
| 11 | 1,006,700,565 (738,353 played; 37,214 with δ ≥ 2) | both hold |

The 10-vertex result replicates the paper's check; 11 vertices are new. Unreviewed.
