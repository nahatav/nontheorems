# Minimally tough chordal graphs (Dallard et al., Conjecture 1.2)

## Statement

A graph is *minimally t-tough* if its toughness is t and deleting any edge lowers it. C. Dallard,
B. Fernández, G. Y. Katona, M. Milanič and K. Varga conjectured that no non-complete chordal graph is minimally t-tough
for any t > 1/2 ([arXiv 2210.00383](https://arxiv.org/abs/2210.00383), Conjecture 1.2). Katona and Varga proved the range
1/2 < t ≤ 1. The case t > 1 is open in google-deepmind/formal-conjectures (`Arxiv/2603.05100`, from Gollin, Milanič and
Ogrin, *Minimal toughness in subclasses of weakly chordal graphs*).

## What we checked

`src/tough/extchordal.c` generates connected chordal graphs by adding a simplicial vertex (a vertex
joined to a nonempty clique) and removing isomorphic copies with nauty's `labelg`. Its counts match OEIS
[A058862](https://oeis.org/A058862) for n = 2 to 11. `src/tough/mintough.c` computes toughness exactly as a fraction
over all vertex sets, and tests minimality edge by edge whenever t > 1/2. Controls: with the `all` option, general
graphs on 5 to 8 vertices include minimally t-tough graphs with t > 1, and chordal graphs include minimally t-tough
ones with t ≤ 1/2 (trees, for example).

| n | connected chordal graphs, non-complete | toughness > 1/2 | minimally t-tough with t > 1/2 |
|---|---|---|---|
| ≤ 9 | 13,846 | 4,432 | none |
| 10 | 109,538 | 39,641 | none |
| 11 | 1,247,690 | 505,696 | none |
| 12 | 17,566,430 | 7,931,152 | none |

The generator's count at 12 (17,566,431 with K₁₂) also matches A058862. Unreviewed.
