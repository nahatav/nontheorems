# Registry

Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.

Every entry is unreviewed. "Refuted" means a counterexample passed independent computer checks; "proved" means a proof was written here; neither has been examined by experts.

dropped: 1 · open: 51 · proved: 4 · refuted: 17

## Refuted

| Conjecture | Source | Novelty | Result | Verified by |
|---|---|---|---|---|
| [Independent domination against neighbour dominators](../problems/wowii-425e.md) | [WOWII 425e](http://cms.uhd.edu/faculty/delavinae/research/wowII/) | new | False. The smallest counterexamples have 12 vertices (computer-assisted), and the gap can be made arbitrarily large. | `verify/recheck_425e.py`, `verify/check_425e.py`, `verify/check_lean.py` |
| [Remoteness plus the second distance eigenvalue](../problems/jia-song-remoteness.md) | [H. Jia and H. Song, J. Inequal. Appl. 2018:69, Conjecture 3.8; Conjecture 1 in arXiv 2310.12777](https://doi.org/10.1186/s13660-018-1663-5) | new | False from 5 vertices (the bowtie); K_1 joined to two copies of K_k fails for all k >= 2, by a gap tending to 1/6. The stated equality case does not fit the printed bound. | `verify/check_jia_song.py` |
| [Distance Laplacian analog of Brouwer's conjecture](../problems/distance-laplacian-brouwer.md) | [Y. Zhou, L. Wang, Y. Chai, Comput. Appl. Math. 44 (2025) 138, as quoted in arXiv 2606.06945 and Rev. Un. Mat. Argentina 69 (2026); Theorem 3.2 of Alali et al., AIMS Math. 11(5) (2026)](https://doi.org/10.1007/s40314-025-03095-0) | new | As quoted, false for P4 and for 3,223 connected 10-vertex graphs with Delta <= 8 (all of diameter >= 4); the published caterpillar theorem fails for the 10-vertex comb. Original paper not yet read. | `verify/check_dl_brouwer.py` |
| [Unimodal intervals in the poset of graphs](../problems/graph-poset-unimodal.md) | [arXiv 1806.01821, Conjecture 5.2](https://arxiv.org/abs/1806.01821) | new | False for connected graphs; smallest counterexample has 7 vertices (rank sequence 1,1,1,3,2,3,1). For all graphs the smallest have 8 vertices; that half already followed from Stanton (1987). | `verify/recheck_poset_canon.py`, `verify/check_graph_poset.py`, `verify/check_graph_poset.py`, `verify/check_lean.py` |
| [Eigenvalues in (-1, 0)](../problems/inertia-interval.md) | [arXiv 1709.04009](https://arxiv.org/abs/1709.04009) | smallest-known | Withdrawn by its authors after a 31-vertex counterexample. Smallest counterexample: 12 vertices. | `verify/recheck_inertia_charpoly.py`, `verify/check_inertia_small.py` |
| [Borg's star conjecture for intersecting partitions](../problems/intersecting-partitions.md) | [arXiv 1304.6563](https://arxiv.org/abs/1304.6563) | smallest-known | Already refuted in arXiv 2610.01747. First failures: (n, k) = (29, 8) apart from (8, 3); n = 57 with any number of parts. | `verify/recheck_partitions_stars.py`, `verify/check_partition_family.py` |
| [A squarefree sequence](../problems/oeis-conjectures.md) | [OEIS A403966](https://oeis.org/A403966) | new | False: 1709^2 divides a(1589). | `verify/recheck_a403966_mod.py`, `verify/check_a403966.py` |
| [Machine-generated graph inequalities (AutoGraphForge)](../problems/autographforge.md) | [arXiv 2609.03478](https://arxiv.org/abs/2609.03478) | new | 158 refuted, each with a stored graph; many fail for the same few reasons. | `verify/check_agf.py` |
| [WOWII 154, 267, 281, 287, 308, 399b, 401b, 422c, 425d](../problems/wowii-rediscovered.md) | WOWII 154, 267, 281, 287, 308, 399b, 401b, 422c, 425d | already-known | Counterexamples built here, all published earlier by others. | `verify/wow2_independent.py` |
| [3^(3^n) + 2 is squarefree](../problems/oeis-conjectures.md) | [OEIS A083020](https://oeis.org/A083020) | already-known | 31^2 divides it for every n = 18 (mod 60). Refuted earlier in lefttosolve2/open-math-agents and VikramMenon09/oeis-counterexamples. | `verify/check_a083020.py` |
| [Eight OEIS cellular automaton recurrences](../problems/oeis-conjectures.md) | OEIS A267514, A281739-A281742, A285842, A285945, A285946 | already-known | All fail; each failure was already noted in the entries or in lefttosolve2/open-math-agents. | `verify/check_oeis_ca.py` |
| [Oboudi's orderings of trees](../problems/tree-ordering.md) | [arXiv 1303.3222](https://arxiv.org/abs/1303.3222) | already-known | False at orders 8 and 10; found earlier by Beaton and Cameron (arXiv 2006.05511) and in the-omega-institute/trureturing. | `verify/check_spiders.py` |
| [Pandey's parity conjecture; descents on skew tableaux](../problems/real-roots.md) | [arXiv 2601.03293](https://arxiv.org/abs/2601.03293) | already-known | Both fail; others published the failures first, some only days earlier. | `verify/check_skew.py` |
| [Triangular grid acquisition](../problems/triangular-acquisition.md) | [arXiv 2612.32412, Conjecture 5.21](https://arxiv.org/abs/2612.32412) | already-known | Refuted by others on 23 December 2026; found again here at n = 23. | `verify/play_acq.py` |
| [Claw-free graphs: zdmg <= 4 dmg (Davila)](../problems/arxiv-2607.16382-zombie.md) | [arXiv arXiv 2607.16382, Conjecture 22](https://arxiv.org/abs/2607.16382) | already-known | Refuted first by the-omega-institute/trureturing (16 Dec 2026, 15 vertices). Our addition: the smallest counterexamples have 9 vertices (151 graphs, dmg 2, zdmg 9); none on 8 or fewer. | `verify/check_zombie_damage.py` |
| [Chordal graphs: dmg = zdmg <= floor(gamma_c/2) (Davila)](../problems/arxiv-2607.16382-zombie.md) | [arXiv arXiv 2607.16382, Conjecture 21](https://arxiv.org/abs/2607.16382) | already-known | Refuted by others (12-vertex chordal graph). Holds for all chordal graphs with n <= 9 in our search. | - |
| [Orders of noncyclic simple groups are Zumkeller](../problems/oeis-conjectures.md) | [OEIS A001034](https://oeis.org/A001034) | already-known | Refuted in the entry by a(175) = 138297600 (only failure among the first 457 terms). Extended here: 149 failures among the 10,000 b-file terms, next a(458) = 7507189548 = |PSL(2,2467)|. | `verify/check_a001034_zumkeller.py` |

## Proved here (unreviewed)

| Conjecture | Source | Result | Verified by |
|---|---|---|---|
| [OEIS A072041, A394407, A256386](../problems/oeis-conjectures.md) | OEIS A072041, A394407, A256386 | Short proofs written; not reviewed. | `verify/check_oeis_proved.py` |
| [Signature against cycles mod 4 (Ma, Yang, Li 2013)](../problems/signature-cycles.md) | Ma, Yang, Li (2013) | Full proof written, unreviewed; another person claimed a proof first. | - |
| [WOWII 318, 343, 397c, 412b, 412d, 418b, 436c](../problems/wowii-leftovers-2.md) | WOWII 318, 343, 397c, 412b, 412d, 418b, 436c | Hand proofs (343 computer-assisted on trees); unreviewed. | - |
| [Slow coloring of Ferrers rook graphs (Mahoney-Rose IV, Conj. 3.10-3.12)](../problems/arxiv-2612.32287-slowcolor.md) | [arXiv arXiv 2612.32287, Conjectures 3.10-3.12](https://arxiv.org/abs/2612.32287) | Proved by others (alvinhhh/solved-conjectures, 24 Dec 2026, Lean). Our exact solver agrees on all H with <= 4 vertices and all Ferrers boards with <= 16 cells. | - |

## Open, with the range checked

| Conjecture | Source | Range checked | Verified by |
|---|---|---|---|
| [WOWII 40, 84, 189, 199, 232, 325](../problems/wowii-leftovers-2.md) | WOWII 40, 84, 189, 199, 232, 325 | all connected graphs to 11 vertices (232, 325: to 10) | - |
| [WOWII 133](../problems/wowii.md) | WOWII 133 | all connected C4-free graphs, 4 to 15 vertices | - |
| [Ehrhart roots of hypersimplices](../problems/arxiv-scan.md) | arXiv 1304.7587 | all n <= 66, exact | - |
| [Averaged matching polynomial real-rooted](../problems/arxiv-scan.md) | arXiv 2612.29742 | all connected graphs, 4 to 9 vertices | - |
| [Adding an edge raises the mean subtree order](../problems/arxiv-scan.md) | arXiv 1911.05794 | all connected graphs, 4 to 9 vertices | - |
| [Small counterexample to Zaker's greedy colouring conjecture](../problems/grundy-c4-free.md) | Zaker | 154 million clique blow-ups, plane graphs, cages | - |
| [Semicharacters divisible by the group order](../problems/semicharacters.md) | arXiv 1112.6125 | about 13,000 random p-groups and 43,000 glued cases; proved for class at most 2 | - |
| [Even perfect numbers as sums of three cubes](../problems/arxiv-scan.md) | arXiv 1504.07322 | exponents 3 to 31 | - |
| [Moebius values on path intervals (Schroder numbers)](../problems/graph-poset-unimodal.md) | arXiv 1806.01821, Conjecture 4.16 | all x + y = n <= 9 | - |
| [Moebius values on house intervals (Catalan numbers)](../problems/graph-poset-unimodal.md) | arXiv 1806.01821, Conjecture 4.17 | n <= 8 | - |
| [Numerical semigroups, s_m >= c + d - e](../problems/arxiv-scan.md) | arXiv 1002.1744, Conjecture 3.5 | all 21.3 million semigroups of genus <= 31 | - |
| [Largest permanent of a bipartite tournament](../problems/arxiv-scan.md) | arXiv 1310.5634, Conjecture 11 | annealing meets the value exactly at n = 9 and 11 (heuristic) | - |
| [Fewest connected induced subgraphs with c cut vertices](../problems/recent-papers.md) | arXiv 2612.00029 | all cactus graphs to 34 vertices | - |
| [X-rays of permutations](../problems/xrays.md) | arXiv 2606.21532, Conjecture 4.17 | 52.5 million sequences to n = 20 | - |
| [Stern Hankel determinants](../problems/december-2026.md) | arXiv 2612.26228, Conjectures 5.1-5.3 | n <= 8000, shifts to 2^11 | - |
| [Non-negative eigenvalues of G and its complement](../problems/inertia-product.md) | arXiv 2505.07305, Conjecture 4.3 | complete to 18 vertices | - |
| [Strong Target Conjecture (graph pebbling)](../problems/pebbling-target.md) | arXiv 2112.09753 | all connected graphs to 8 vertices with 2 pebbles wanted, 7 with 3 or 4 | - |
| [Expected chromatic number of random subgraphs](../problems/random-subgraph-chromatic.md) | arXiv 1811.02018, Conjecture 2 | edge-critical graphs, k = 4 to 11 vertices, k = 5 to 10, k = 6 to 9 | - |
| [Edge-magic maximal outerplanar graphs](../problems/edge-magic-outerplanar.md) | arXiv 1207.2977 | all graphs of order 11 and 13, 40 of order 17 | - |
| [Oriented diameter of Hamiltonian graphs with minimum degree delta](../problems/arxiv-2612.40225.md) | arXiv arXiv 2612.40225, final Conjecture (Chang, Dankelmann, Mafunda, Zhang, 24 Dec 2026) | all Hamiltonian graphs with n <= 9; n = 10 with delta >= 4 (n = 11 with delta >= 6 running) | - |
| [Nordhaus-Gaddum bound for normalized algebraic connectivity (small n)](../problems/arxiv-2612.39064-fkk.md) | arXiv Faught, Kempton, Knudson, Appl. Math. Comput. 480 (2024), Conjecture 1; open for n < 488 after arXiv 2612.39064 | all graphs with n <= 10 (12,005,168 at n = 10); near-extremal graphs to n = 13 | - |
| [Wang-Lazebnik-Thomason cycle lengths in Wenger graphs (small fields)](../problems/arxiv-2612.38329-wenger.md) | arXiv Wang, Lazebnik, Thomason; as stated in arXiv 2612.38329, Conjecture 1 | W_2(3), W_1(4), W_1(5) complete; W_2(4) up to half-length 61 (62, 63 running) | - |
| [Divisor sum c(2^n) mod 4 is periodic (Sarmah-Kalita)](../problems/arxiv-2612.14686-c6.12.md) | arXiv arXiv 2612.14686, Conjecture 6.12 (Sarmah, Kalita) | 2 <= n <= 52 (authors: n <= 30) | - |
| [Bridgeless cubic graphs have full zombie damage (Davila)](../problems/arxiv-2607.16382-zombie.md) | [arXiv arXiv 2607.16382, Conjecture 24](https://arxiv.org/abs/2607.16382) | all bridgeless cubic graphs with n = 10, 12, 14, 16 (3,874 graphs at n = 16; exact retrograde solver) | - |
| [Even-order minimizer of normalized lambda2(G) + lambda2(complement) (Liu-Sun-Das)](../problems/arxiv-2612.32121.md) | [arXiv arXiv 2612.32121, Conjecture 5.1](https://arxiv.org/abs/2612.32121) | all connected graphs with n = 4, 6, 8, 10: the conjectured graph is the unique minimizer | - |
| [Non-r-good primes for r-colored partitions (speculation in Conj. 2.5)](../problems/arxiv-2612.35186-rgood.md) | [arXiv arXiv 2612.35186, Conjecture 2.5](https://arxiv.org/abs/2612.35186) | reproduces the authors' table for primes <= 59; no exception for r = 2..5 and primes 61..397 (series to 2e6 terms) | - |
| [Kashima, 2-connected subgraphs of every order](../problems/kashima-2connected.md) | [arXiv arXiv 2612.39670, Conjecture 1.3 (Kashima)](https://arxiv.org/abs/2612.39670) | known theorems cover every n <= 24; ring-of-cliques constructions shown unable to reach the threshold (notes) | - |
| [Cycle minimises the probabilistic mixed metric dimension](../problems/arxiv-2612.35538-pdim.md) | [arXiv arXiv 2612.35538, Conjecture 8.1](https://arxiv.org/abs/2612.35538) | all connected graphs, n = 4 to 10 (11,716,571 graphs at n = 10): the cycle is the unique minimiser | - |
| [Restricted overpartitions modulo powers of 13 and 7](../problems/arxiv-2612.27900-overpartitions.md) | [arXiv arXiv 2612.27900, Conjectures 7.1 and 7.2](https://arxiv.org/abs/2612.27900) | running: 13-series to 2e7 terms, 7-series to 2.4e7 terms | - |
| [Spectral conjectures that resisted an AI campaign (N2, N2b, C21s, CH)](../problems/arxiv-2611.03879-survivors.md) | [arXiv arXiv 2611.03879, Section 10](https://arxiv.org/abs/2611.03879) | all connected graphs to n = 11 (1,006,700,565 at n = 11), floating point with tolerance 1e-7 | - |
| [Median eigenvalues under an average-degree bound](../problems/arxiv-2603.27434-median.md) | [arXiv arXiv 2603.27434, Conjecture 6.4](https://arxiv.org/abs/2603.27434) | all graphs to n = 9; every graph whose components have at most 8 vertices | - |
| [Sullivan's second neighbourhood conjecture](../problems/sullivan-second-neighbourhood.md) | [arXiv Sullivan 2006; arXiv 2603.29626, Conjecture 6.1](https://arxiv.org/abs/2603.29626) | all oriented graphs to n = 8 (575,016,219 at n = 8) | - |
| [Oriented diameter of Hamiltonian graphs with given minimum degree](../problems/arxiv-2612.40225-oriented-diameter.md) | [arXiv arXiv 2612.40225, Section 6](https://arxiv.org/abs/2612.40225) | all connected graphs with minimum degree at least 3 to n = 11 (577,076,528 at n = 11); 4-regular to n = 15, 5-regular to n = 14 | - |
| [Perfect restricted s-bases in finite abelian groups](../problems/arxiv-2211.13675-perfect-bases.md) | [arXiv B. Bajnok, C. Berson, H. A. Just, Involve 15 (2022); arXiv 2211.13675, Questions 6, 7, 10, 11](https://arxiv.org/abs/2211.13675) | exhaustive, no new basis: Q6 Z3 x Z21; Q7 orders 26, 42, 57, 99, 120, 163; Q10 all groups of order 64 at s = 3; Q11 orders 93, 130, 176 (Z176, Z4 x Z44). Orders 219, 247, 386 undecided at 3 h; more running | - |
| [Positive coefficients in expansions of Habiro elements](../problems/arxiv-2204.02628-habiro-positivity.md) | [arXiv Goswami, Jha, Kim, Osburn, Math. Z. 304 (2023); arXiv 2204.02628, Conjecture 4.1 (2), (3)](https://arxiv.org/abs/2204.02628) | exact coefficients n <= 40 for m <= 10 (all l) and k <= 15: all positive | - |
| [Harmonic numbers are Zumkeller](../problems/oeis-conjectures.md) | [OEIS A001599](https://oeis.org/A001599) | all 10,000 b-file terms (to 20 digits): each is practical with even sigma, hence Zumkeller | - |
| [Brouwer's Laplacian conjecture](../problems/brouwer.md) | A. E. Brouwer, as stated in Brouwer and Haemers, Spectra of Graphs; see arXiv 2609.12673 and 2607.03388 | by others to 11 vertices; here simulated annealing for n = 12 to 30 (running) | - |
| [A402360 at Bell numbers](../problems/oeis-conjectures.md) | [OEIS A402360](https://oeis.org/A402360) | r <= 14 (all exponent patterns below r#) | - |
| [Square-energy refinements (s+ >= n and sign rules)](../problems/arxiv-2506.07264-square-energy.md) | [arXiv arXiv 2506.07264, Conjectures 1.2, 9.1, 9.3, 9.4](https://arxiv.org/abs/2506.07264) | all connected graphs n <= 11 (1,006,700,565 at n = 11); unicyclic graphs n <= 16; local search on unicyclic graphs to 60 vertices; 9.5 by flip annealing to 20 vertices | - |
| [Distance antimagic conjecture](../problems/aim-problem-lists.md) | [Kamatchi and Arumugam (2013); AIM problem list graphstructureapp, Conjecture 1.45](http://aimpl.org/graphstructureapp/1/) | all graphs with at most 11 vertices (1,018,997,864 at n = 11) | - |
| [Real zeros of partial sums of Jacobi's identity](../problems/aim-problem-lists.md) | [AIM problem list hyperbolicpoly, Conjecture 8.1 (A. Vishnyakova)](http://aimpl.org/hyperbolicpoly/8/) | n <= 30 by a high-precision sign-change scan (screen only) | - |
| [Fisk's conjecture on Toeplitz minors](../problems/aim-problem-lists.md) | [AIM problem lists hyperbolicpoly 3.2, totalpos 1.6](http://aimpl.org/hyperbolicpoly/3/) | numerical search r = 3, 4, 5, degrees 3 to 20; every floating-point hit was ruled out by exact Sturm counts | - |
| [Erdős Problem 1082: distinct distances without three collinear points](../problems/erdos-1082.md) | [Erdős Problem 1082 (Szemerédi)](https://www.erdosproblems.com/1082) | any counterexample has at least 16 points and 7 distances (from the classification of planar k-distance sets, k <= 6); two concentric regular m-gons with one forced coincidence, m <= 16: never below the bound | - |
| [Erdős–Gyárfás conjecture: a cycle of length 2^k](../problems/erdos-64.md) | [Erdős Problem 64 (Erdős and Gyárfás)](https://www.erdosproblems.com/64) | annealing over cubic graphs on 50 to 120 vertices (2 h each): 4- and 8-cycles removed, at least 26 16-cycles always remained | - |
| [Seymour's second neighbourhood conjecture](../problems/seymour-snc.md) | P. Seymour (1990), as stated in Dean and Latka (1995); see arXiv 2601.21563 | annealing, 1 hour each at 15, 16, 18, 20, 24, 30 and 40 vertices: best is always one tight vertex, never zero; 60 running | - |
| [Forsgård–Shapiro bounds on real zeros of positive polynomials](../problems/arxiv-1503.05295-polynomials.md) | [arXiv arXiv 1503.05295, Conjectures 8, 9, 10](https://arxiv.org/abs/1503.05295) | hill-climbing search, degrees 3 to 20: equality reached, never exceeded; one floating-point hit ruled out exactly | - |
| [Average eccentricity minus remoteness (AutoGraphiX)](../problems/agx-ecc-remoteness.md) | [M. Aouchiche and P. Hansen, Networks 58 (2011); Conjecture 2 in arXiv 1204.1184](https://arxiv.org/abs/1204.1184) | all connected graphs to 10 vertices, and with at most n + 3 edges to 14 vertices; unique extremal graph is the path for odd n, so the stated equality case fails for odd n | - |
| [The 1-2 conjecture](../problems/one-two-conjecture.md) | [J. Przybyło and M. Woźniak, On a 1,2 conjecture, DMTCS 12 (2010)](https://dmtcs.episciences.org/491) | all graphs with at most 11 vertices (1,006,700,565 connected at n = 11) | - |
| [Total colouring conjecture](../problems/total-colouring.md) | [M. Behzad (1965); V. G. Vizing (1964); see the survey arXiv 1812.05833](https://arxiv.org/abs/1812.05833) | all graphs with at most 10 vertices (8,375,875 connected graphs in the open range 6 <= Delta < 3n/4 at n = 10); n = 11 queued | - |
| [Erdős–Nešetřil strong edge colouring bound at maximum degree 4](../problems/erdos-149.md) | [Erdős Problem 149 (Erdős and Nešetřil)](https://www.erdosproblems.com/149) | all connected graphs with at most 13 vertices (37,111,262 with at least 21 edges at n = 13); 14 queued | - |
| [Overfull conjecture](../problems/overfull.md) | [A. G. Chetwynd and A. J. W. Hilton (1986); see arXiv 2308.16808](https://arxiv.org/abs/2308.16808) | all connected graphs with at most 10 vertices; 11 queued | - |

## Dropped

| Conjecture | Source | Result | Verified by |
|---|---|---|---|
| A358354 is squarefree after n = 60 | [OEIS A358354](https://oeis.org/A358354) | A term fails only if its radical was already used; terms grow exponentially (about 10^48 at n = 750), so a repeat is essentially impossible and factoring past the b-file is infeasible. No counterexample is plausible. | - |
