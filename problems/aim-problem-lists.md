# AIM problem lists (aimpl.org)

The American Institute of Mathematics keeps problem lists from its workshops: 164 lists. Harvested 25 December 2026 from
19 lists in combinatorics, polynomials and total positivity (362 problem statements). Below, the ones a computer can test.

## Distance antimagic conjecture (Kamatchi, Arumugam 2013; list "Graph theory: structural properties, labelings", 1.45)
G has a bijection f: V → {1, …, n} with all open-neighbourhood sums distinct iff no two vertices have the same open
neighbourhood. Reported checked for all graphs with at most 8 vertices ("Another antimagic conjecture", Symmetry 2021).
**Checked here for all graphs with 9, 10 and 11 vertices** (274,668, 12,005,168 and 1,018,997,864 graphs, the known totals;
205,914, 10,014,882 and 912,908,876 with distinct neighbourhoods); every one has a labeling. `src/antimagic/dam.c`: random labelings, then a complete backtracking search
(tested on its own for n ≤ 8).

The same paper (Simanjuntak and coauthors) states the general D-antimagic form: for a distance set D, a connected graph is
D-antimagic iff no two vertices have the same D-neighbourhood {u : d(u, v) ∈ D}, checked there to order 8. `dam D` handles
this case. All connected graphs with at most 9 vertices satisfy it for D = {0,1}, {1,2}, {2}, {0,2}, {1,3}, {3}, {2,3},
{0,1,2}. It also holds for all connected graphs with 10 vertices for thirteen distance sets: {0,1}, {2}, {1,2}, {0,2}, {1,3},
{2,3}, {0,1,2}, {1,2,3}, {0,1,2,3}, {3}, {0,3}, {0,1,3}, {0,2,3}. At 11 vertices it holds for {0,1} and {1,2} (all
1,006,700,565 connected graphs each).

## Vishnyakova (list "Stability and hyperbolicity", 8.1)
p_n(z) = Σ_{k ≤ n} (−1)^k (2k+1) z^{k(k+1)} has no real zeros for even n and exactly two for odd n. With x = z² these are
partial sums of Jacobi's identity Σ (−1)^k (2k+1) x^{k(k+1)/2} = ∏ (1 − x^j)³. Sign-change scan at 60 digits on 3,000 points
of (0, 3]: agrees for all n ≤ 30 (a screen only: two very close zeros could be missed). `src/oeis/vishnyakova.py`.

## Fisk (lists "Stability and hyperbolicity" 3.2, "Total positivity" 1.6)
If p has only real nonpositive zeros, the polynomial of r × r Toeplitz minors of its coefficients is real-rooted (r = 2 is
Brändén's theorem). Random root sets with hill climbing (`src/fisk/search.py`), r = 2 (control), 3, 4, 5, degrees 3 to 20.
Floating point reported non-real zeros only for root sets spread over 10⁻⁶ to 10⁹; the exact recheck (`src/fisk/exact.py`,
rational roots, Sturm count) showed all zeros real each time. Not refuted.

Unreviewed.
