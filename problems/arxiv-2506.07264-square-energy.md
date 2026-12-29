# Square-energy refinements (Akbari, Kumar, Mohar, Pragada, Zhang, arXiv 2506.07264)

s⁺(G) and s⁻(G) are the sums of squares of the positive and negative adjacency eigenvalues. The base conjecture of
Elphick, Farber, Goldberg and Wocjan, min(s⁺, s⁻) ≥ n − 1 for connected G, is proved (Liu, Tang, Zhang; arXiv 2607.18031),
and its equality cases (Conjecture 9.2 below) are settled in arXiv 2608.17329. Not ours. The refinements:

| Conjecture | Statement | Status elsewhere (checked 28 December 2026) | Checked here |
|---|---|---|---|
| 1.2 | connected, m ≥ n + 1 ⇒ s⁺ ≥ n | proved for 2-connected graphs (2609.04069) and minimum degree ≥ 2 (2609.06778), then in a stronger form in hexagon 2612.03850 (December 2026); paper checked n ≤ 9 | all connected graphs n ≤ 11 (1,006,700,565 at n = 11); smallest margin 0.656 at n = 11 |
| 9.1 | unicyclic, odd cycle length k: k ≡ 3 (mod 4) ⇒ s⁺ > n > s⁻; k ≡ 1 ⇒ s⁺ < n < s⁻ | proved by Ning and Zeng, arXiv 2605.24668 (May 2026) | all unicyclic graphs n ≤ 16 (311,465 at n = 16); local search to 60 vertices for k = 3, 5, 7, 9, 11, 13 |
| 9.3 | s⁺ = n ⇒ bipartite unicyclic | settled in hexagon 2612.03850 (December 2026) | all connected graphs n ≤ 11 |
| 9.4 | clique number ≥ 3 ⇒ s⁺ ≥ n | settled in hexagon 2612.03850 (December 2026) | all connected graphs n ≤ 11; smallest margin 0.415 at n = 11 |
| 9.5 | maximal planar, n ≥ 10 ⇒ s⁺ ≥ 3n; maximal outerplanar, n ≥ 8 ⇒ s⁺ ≥ 2n | open | flip annealing over triangulations (`src/sqenergy/triang_search.py`, 1 min per size): smallest s⁺ − 3n is 0.246 (n = 10), 2.0 (14), 4.17 (20); smallest s⁺ − 2n is 0.225 (n = 8), 1.54 (12), 3.61 (20). Tightest at the threshold and growing with n |

For unicyclic graphs s⁺ + s⁻ = 2m = 2n, so both halves of 9.1 are the sign of s⁺ − n. The smallest margin shrinks steadily
(0.031 at n = 9, 0.0010 at n = 16; local search reached 1.9 × 10⁻⁶ at k = 13, n = 58) but never changes sign. The extremal
graphs are long cycles with short trees hanging from many cycle vertices; for a cycle with long paths attached the margin
tends to a constant of the predicted sign that decays roughly like 1/k. So the shrinking comes from the cycle length, not
from a crossing. Code: `src/sqenergy/sqen.c` (exhaustive), `src/sqenergy/unicyclic_search.py` (local search).
Unreviewed.
