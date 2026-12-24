# Real-rootedness conjectures (firing logged as 06:56, 24 December 2026)

Source for most items: "Open problems on real-rootedness", symmetricfunctions.com (page dated 21 December 2026).
Root counts are exact (integer Sturm chains, `src/roots/gp.py`), checked against SymPy.

## False, but others got there first

**Pandey's parity conjecture** (arXiv 2601.03293, Conj. 4.1): for n >= 2k+1, the independence polynomial of GP(n,k) is real-rooted iff k is even.
- GP(7,2) and GP(7,3) are the same graph, since 2*3 = -1 mod 7. So the statement contradicts itself. In fact GP(7,3) is real-rooted.
- GP(9,2) has 5 real roots out of 7. The paper's own example k = 2, n = 25 has 18 real roots out of 20.
- Already refuted by: symmetricfunctions.com, Zenodo 10.5281/zenodo.24968353, github.com/creelie/eConjectureGPParity, github.com/Grasseed/conjecture-disproofs-2026.
- All these polynomials were log-concave for k <= 3, n <= 30 and k = 4, 5, n <= 21.

**Ordinary descents on skew tableaux** (listed as open on the page): the descent polynomial over SYT of a skew shape is real-rooted.
- Smallest failure found: 17 cells, shape (15,8)/(6), 5 distinct real roots out of 7. `verify/check_skew.py` lists all tableaux.
- Shapes overlapping in one column are exactly the posets of Braenden's 2004 counterexamples, which is how it was found here.
- Already refuted by: Zenodo records 25475139 and 25564992 (December 2026), same size, 17.

**Integral polymatroids** (Thawinrak, arXiv 2612.13314, Conj. 6.3): h* is always real-rooted.
- About 88,000 random laminar polymatroids with h*-degree <= 34 were all fine here (`src/roots/polym.py`).
- Zenodo 25173029 (14 December 2026) reports a disproof of this and of Conj. 6.1, building on the rank-two matroid counterexamples of arXiv 2609.37439, which have several hundred elements. Not rechecked here.

## No counterexample

| Conjecture | Published range | Range here |
|---|---|---|
| Natural descents on skew tableaux | not stated | all two-row skew shapes with 8-40 cells; about 11,500 random shapes with 3-5 rows, at most 32 cells (floating-point screen, exact check of suspects) |
| Alexandersson: ordered set partitions with t marking blocks of size >= j, real-rooted for j >= 3 | j = 3-5, n <= 30 | j = 3 to n = 121, rising to j = 30 and n = 399 (j = 27, 28 not run) |
| Ferroni-McGinnis Conj. 5.12, equal bounds (slices of cubes) | not stated on the page | r <= 12, 4 <= n <= 31, all k: 19,068 triples |
| P-Eulerian polynomials of unit interval orders | n <= 12 | 1,474 orders with 13-26 elements, steered towards close roots (repeated roots do occur) |
| Universality of the energy maximiser for integral circulants of order p^2 q^3 (arXiv 2604.09491, Conj. 1.3) | p^2 q^3 <= 10^8 | 306 ordered prime pairs with primes up to about 10^6; closest runner-up has 0.919 of the maximum |
| Generalised Glasby-Paseman sequences (arXiv 2604.14639, Conj. 1.1 a and c) | not stated | l up to 24, m up to 150, 18 values of a |

Interlacing claims in these conjectures were not tested.

## Next on this page
Skew Schur Ehrhart polynomials (published range |lambda| <= 8, k <= 4), balanced arrays with r >= 3, key-polynomial numerators.
