# Minimally t-tough graphs and the generalized Kriesell conjecture

## Statement

Luo and Wu, arXiv 2612.38255 (v1, 23 Dec 2026), Introduction, Conjectures A and B.

> Conjecture A. (Kriesell) Every minimally 1-tough graph has a vertex of degree 2.
>
> Conjecture B. (The generalized Kriesell's conjecture) Every minimally t-tough graph has δ(G)=⌈2t⌉.

The toughness of a non-complete graph G is t(G) = min |S| / c(G - S) over all vertex sets S with c(G - S) >= 2, where c
counts components. G is minimally t-tough if t(G) = t and t(G - e) < t for every edge e. A t-tough graph that is not
complete has minimum degree at least 2t, so Conjecture B says that some vertex has degree exactly ⌈2t⌉. Conjecture A is
the case t = 1.

## What is known

Both conjectures are false. Conjecture B was refuted by Zheng and Sun (Discrete Math. 347 (2024), 113982) with 4-regular
minimally (1 + 1/(2k - 1))-tough graphs, k >= 2. Cheng, Li and Liu (arXiv 2412.12659) added 4-regular minimally
(k + 1)/(k - 1)-tough graphs of order 2k + 1 and 6-regular minimally 2k/(k - 1)-tough graphs of order 3k + 1, which are
counterexamples for k >= 5. Hasanvand (arXiv 2505.08131) reports a computer search: among connected graphs on at most
10 vertices there is a unique counterexample, and there are three on 11 vertices; he also gives a 7-regular minimally
3-tough graph on 12 vertices, infinitely many planar 4-regular minimally 3/2-tough graphs, and 5-regular minimally
2-tough graphs from K_n □ P_3 (14 vertices for n = 5, by our count from the construction). Conjecture A is refuted by
Luo and Wu themselves, with graphs of order about 10^36 or more.

Prior work searched on 30 Dec 2026: arXiv (the three papers above and later papers on minimal toughness), web search.
The Zheng and Sun paper itself could not be opened; its family is known here through the two later papers.

## What we checked

`src/dec2026/sweep30/tough.cpp` computes the exact toughness over all vertex sets with pruning and tests every edge
deletion. `src/dec2026/sweep30/tough_check.py` is a separate brute force with exact fractions; it confirms all 48 graphs
in `src/dec2026/sweep30/kriesell_hits.g6`. `verify/check_generalized_kriesell.py` rechecks four of them.

| Range | Objects | Result |
|---|---|---|
| all connected graphs, n <= 9 | | none |
| all connected graphs, n = 10 | 11,716,571 | one: `I?rFf_{N?`, 4-regular, t = 4/3 |
| all connected graphs, n = 11 | 1,006,700,565 | three: two 4-regular with t = 3/2, and `JQhVe[~~Fw_` with minimum degree 6, 34 edges, t = 5/2 |
| cubic graphs, n = 10 to 18 | 41,301 at 18 | none |
| 4-regular graphs, n = 9 to 13 | 10,778 at 13 | 0, 1, 2, 2 and 39 (on 13: one with t = 7/5, 38 with t = 3/2) |
| 5-regular graphs, n = 10 and 12 | 60 and 7,848 | none on 10; three on 12, all minimally 2-tough |
| minimum degree >= 3, n = 12, 18 to 21 edges | 967,918 | none |
| minimum degree >= 3, n = 13, 20 to 23 edges | 19,110,264 | none |
| minimum degree >= 3, n = 14, 21 to 23 edges | 2,142,214 | none |
| minimum degree >= 3, n = 15, 23 to 24 edges | 1,752,357 | none |
| minimum degree >= 3, n = 16, 24 to 25 edges | 926,407 | none |

The three 5-regular graphs on 12 vertices are `K?qdV`U}A{Ek` (automorphism group of order 20), `K?opvBXrTkMo` (order
16) and `K?opuIu\fQZG` (order 96, vertex-transitive); none is planar. Two runs stopped at a five-hour limit and are
partial: 14 vertices with 24 to 25 edges, and cubic graphs on 20 vertices.

## Result

Refuted, already known. The counts on at most 11 vertices are those Hasanvand reports, and no graph found here is
minimally 1-tough, so nothing bears on the size of the smallest counterexample to Conjecture A. What may be new is
minor: the three 5-regular minimally 2-tough graphs on 12 vertices are smaller than the 5-regular examples we found in
print, and the counts for 4-regular graphs on 12 and 13 vertices and 5-regular graphs on 12 do not appear in the
papers read.
