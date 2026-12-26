# Local irregularity: total colourings and doubled graphs

## Statement

Both open in google-deepmind/formal-conjectures.
- *Total Local Irregularity Conjecture* (O. Baudon, J. Bensmail, J. Przybyło and M. Woźniak, 2015; as in
  [arXiv 2603.13178](https://arxiv.org/abs/2603.13178), which proves it for cacti, subcubic graphs and split graphs).
  Colour the vertices and edges with 2 colours. The total degree of a vertex in colour i is the number of its edges of
  colour i, plus 1 if the vertex itself has colour i. Every edge of colour i must join vertices of different total
  degree in colour i. The conjecture: every graph has such a colouring.
- *Local Irregularity Conjecture for 2-multigraphs* (I. Grzelec and M. Woźniak,
  [arXiv 2208.08809](https://arxiv.org/abs/2208.08809)). Double every edge of a connected graph G other than K₂. The
  conjecture: the doubled multigraph splits into two locally irregular submultigraphs, so each pair of parallel edges goes
  (2, 0), (1, 1) or (0, 2) to red and blue, and in each colour the two ends of every edge present have different
  degrees counted with multiplicity.

## What we checked

`src/colouring/liri.c` backtracks over all such colourings, checking each edge as soon as both ends are
fully decided. Controls: K₂ plus an isolated vertex fails the doubled version, as it must. With one colour, the total
version accepts exactly the locally irregular graphs, and its counts (4, 13, 64 for n = 5, 6, 7) agree with a separate
Python count.

| n | connected graphs | total version | doubled version |
|---|---|---|---|
| ≤ 9 | 273,192 | all colourable | all colourable |
| 10 | 11,716,571 | all colourable | all colourable |
| 11 | 1,006,700,565 | not run | all colourable |

The 11-vertex doubled run was split into four parts of 240,722,772, 234,372,703, 263,262,466 and 268,342,624 graphs,
which add up to the number of connected graphs on 11 vertices. Unreviewed. Prior work: a formalisation of the complete
multipartite case of the total version (shaivsaga/formal-math-shelf); no exhaustive search found.
