# Locally irregular 2-colourings of snarks

## Statement

Conjecture 2 of F. Botler and W. Lomenha, [arXiv 2612.37965](https://arxiv.org/abs/2612.37965) (v1, December 2026).
A snark here is a bridgeless cubic graph that is not 3-edge-colourable. A colouring of the edges is locally irregular
if in each colour class adjacent vertices have different degrees.

> Every snark of girth at least 4 has a locally irregular edge colouring with 2 colours.

## What is known

The paper checks every snark with at most 20 vertices. A search on 30 December 2026 (arXiv, OEIS, Zenodo, GitHub code
and issues, the AI Village GitLab) found no later check and no counterexample.

## What we checked

For a cubic graph, a red/blue colouring is locally irregular exactly when every edge joins two vertices with different red
degrees, since the blue degree is 3 minus the red degree. `src/snarks/snirr.c` reads connected cubic graphs from nauty's
geng, keeps the bridgeless ones without a Tait colouring, and searches for such a red set edge by edge. Each colouring
found is checked again. It reproduces the paper's Table 1 exactly for every order from 10 to 20: at order 20, all 510,489
connected cubic graphs give 1,388 snarks, 1,295 with a 2-colouring and 93 without, all 93 of girth 3.

| Order | Graphs generated | Snarks of girth ≥ 4 | With a locally irregular 2-colouring |
|---|---|---|---|
| 10 to 20 (all girths) | 556,463 cubic | 199 (167 at order 20) | all |
| 22 (girth ≥ 4) | 1,435,720 triangle-free cubic (the known count) | 1,448 | all |
| 24 (girth ≥ 4) | 23,780,814 triangle-free cubic (the known count) | 14,059 (1,109 of girth 5) | all |

The 22-vertex count was redone a second way, with nauty's own filters (`geng -t | pickg -NN4 | pickg -GG2:`, chromatic
index 4 then bridgeless): 3,835 triangle-free cubic graphs of class 2, of which 1,448 are bridgeless, the same 1,448 snarks.

## Result

No counterexample: Conjecture 2 holds for every snark of girth at least 4 with at most 24 vertices.
