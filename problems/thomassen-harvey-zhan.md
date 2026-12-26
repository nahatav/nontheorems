# Thomassen's chord conjecture, Harvey's conjecture and Zhan's conjecture

## Statement

As in [arXiv 2402.04572](https://arxiv.org/abs/2402.04572) and google-deepmind/formal-conjectures,
`Arxiv/2402.04572`, all marked open:
- *Thomassen (1976).* Every longest cycle of a 3-connected graph has a chord.
- *Harvey (2017).* Every longest cycle of a 2-connected graph with minimum degree at least 3 has a chord. It implies
  Thomassen's conjecture.
- *Zhan.* If G is k-connected with k ≥ 2 and x ≠ y, then every longest x–y path P has at least k − 1 internal vertices all
  of whose neighbours lie on P. It implies Harvey's conjecture.

## What we checked

`src/longpath/zhan.c`. Both questions depend only on vertex sets. A longest cycle has no chord exactly
when its vertex set induces a cycle, so Thomassen and Harvey fail iff some induced cycle is as long as the circumference.
For Zhan, whether a vertex has all its neighbours on P depends only on V(P). A dynamic program over subsets gives, for each
start x, the vertex sets of all x-paths and their ends, hence the circumference and every longest x–y path's vertex set.
Zhan is tested with k equal to the connectivity κ(G), the strongest case. Controls: the cycle C₅ has a chordless longest
cycle, and so do 17 and 47 of the 2-connected graphs on 8 and 9 vertices (all with κ = 2 and a vertex of degree 2,
outside both conjectures); the Petersen graph has circumference 9 with chords.

| n | 2-connected graphs | 3-connected | 2-connected, minimum degree ≥ 3 | result |
|---|---|---|---|---|
| ≤ 8 | 7,657 | 2,544 | 2,752 | all three hold |
| 9 | 194,066 | 80,890 | 84,151 | all three hold; Zhan's bound is attained (slack 0) |
| 10 | 9,743,542 | 5,114,079 | 5,201,856 | all three hold (159 graphs have a chordless longest cycle, all outside both conjectures) |

The 2-connected count at 10 matches OEIS A002218. Unreviewed.
