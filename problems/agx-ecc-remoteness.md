# Average eccentricity minus remoteness (Aouchiche and Hansen, AutoGraphiX)

## Statement

### Source

M. Aouchiche and P. Hansen, *Proximity and remoteness in graphs: results and conjectures*, Networks 58
(2011) 95–102. Stated as Conjecture 2 in J. Sedlar, *Remoteness, proximity and few other distance invariants in graphs*,
Filomat 27 (2013), [arXiv 1204.1184](https://arxiv.org/abs/1204.1184), who proved it for trees.

For a connected graph on n ≥ 3 vertices with remoteness ρ (largest average distance from a vertex) and
average eccentricity ecc,

ecc − ρ ≤ (3n + 1)(n − 1)/(4n) − n/2 for n odd, and ≤ (n − 1)/4 − 1/(4n − 4) for n even,

with equality if and only if G is the cycle Cₙ.

## What is known

### Status

Proved for trees (Sedlar 2013). The 2023 survey [arXiv 2310.12777](https://arxiv.org/abs/2310.12777)
records only the tree case, and a search on 25 December 2026 found no proof for general graphs. A Zenodo search on
28 December found one: B. Yılmaz, *A proof of the Aouchiche–Hansen conjecture on average eccentricity and
remoteness*, 30 November 2026, [doi:10.5281/zenodo.24682094](https://doi.org/10.5281/zenodo.24682094), checked in
Lean. It proves the bound for all connected graphs, with equality only for Cₙ (n even) and Pₙ (n odd), and notes that
the original AutoGraphiX formulation already had the path for odd n. So the odd-n equality case below was known
first, and the conjecture is now a theorem. The companion
Conjecture 3 (ρ − r) was proved for all graphs by Hua, Chen and Das (Discrete Appl. Math. 2015), and by Wu and Zhang.

## What we checked

`src/remoteness/agx.c`, in exact integer arithmetic, on

- all connected graphs with at most 11 vertices (1,006,700,565 at n = 11);
- all connected graphs with 11 to 16 vertices and at most n + 3 edges (176,177,728 at n = 16), and with 17 and 18 vertices and at most n + 2 edges (314,209,951 at n = 18).

No violation. Exactly one graph meets the bound at each n: the cycle for even n, but **the path for odd n**. So
for odd n the stated equality case is wrong. The odd bound is the value at Pₙ, and Cₙ gives only (n − 3)/4. This
is a slip in the statement, not a counterexample to the inequality.

The same program also checks Conjecture 3 (now a theorem) as a control: no violation, with equality at Cₙ alone for
even n and at 4 graphs for odd n, matching the four extremal graphs in Hua, Chen and Das.
