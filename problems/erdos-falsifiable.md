# Erdős problems that a finite counterexample could settle

Survey of 25 December 2026. Source list: the community database (github.com/teorth/erdosproblems, `research/data/problems.yaml`), which tags 29 open problems as *falsifiable*. Statements were read from the formal-conjectures Lean files (github.com/google-deepmind/formal-conjectures) and the problem pages and forum threads on erdosproblems.com, which were read in a browser.

## Finding

These problems are heavily searched, largely with AI-assisted tools, and their forum threads record search frontiers far beyond a laptop sweep. The database tag lags behind: #488 is marked falsifiable but its page says it is disproved. Nothing here is a good target for a plain small-case search. A real attempt needs a new idea or a structured family nobody has tried.

| # | Problem | Where it stands (as recorded on the page or forum) | Verdict |
|---|---|---|---|
| 23 | Triangle-free graph on 5n vertices bipartite after deleting n² edges | n ≤ 5 settled (Balogh–Clemen–Lidický plus McKay's catalogue) | skip |
| 64 | Min degree 3 forces a cycle of length 2^k | true for large min degree (Liu–Montgomery); partial cases | skip |
| 107 | Happy ending, f(n) = 2^(n−2)+1 | f(6) = 17 by SAT; next case far out of reach | skip |
| 114 | Lemniscate length maximised by z^n − 1 | n = 2 proved; Tao 2025 asymptotics | numerical search possible, low odds |
| 128 | Sparse halves force a triangle (1/50) | many partial results (Razborov 27/1024) | skip |
| 149 | Strong chromatic index ≤ 5Δ²/4 | Δ = 3 settled; Δ = 4 open (bound 21 vs 20) | searched ([notes](erdos-149.md)) |
| 151 | τ(G) ≤ n − H(n) | SAT check n ≤ 22, then a proof for n ≤ 39 (forum, Sep 2026) | skip |
| 167 | Tuza's conjecture | heavily studied | skip |
| 242 | Erdős–Straus | verified n ≤ 10^18 | skip |
| 287 | Unit fractions with all gaps ≤ 2 | ruled out below about 10^60 (forum, Lean) | skip |
| 375 | Grimm's conjecture | verified n ≤ 1.9 × 10^10 | skip |
| 398 | Brocard | none below 10^9; a Lean proof is claimed (arXiv 2612.26449) | skip |
| 458 | lcm(1..p_{k+1}−1) < p_k lcm(1..p_k) | failure needs two prime squares in one prime gap, i.e. a gap above 2√p; ruled out far beyond any search by known gap records (our argument, unreviewed) | skip |
| 488 | Density of multiples, factor 2 | disproved (page) | done by others |
| 583 | Gallai path decomposition | many partial results | skip |
| 617 | Erdős–Gyárfás balanced colourings | r = 3, 4, and r = 5 by SAT (arXiv 2610.24484) | skip |
| 628 | Erdős–Lovász Tihany | partial | skip |
| 677 | M(n,k) ≠ M(m,k) | only finitely many per k | possible search, low odds |
| 699 | Prime ≥ i dividing gcd of two binomials | counterexample needs n ≤ j^(i/(i−π(i−1))) and a prime-free (n−i, n] (forum) | finite, but bounds shrink it a lot |
| 701 | Chvátal's conjecture | proof claimed (arXiv 2609.19123) | skip |
| 723 | Projective planes only of prime-power order | order 12 open, far beyond search | skip |
| 743 | Gyárfás tree packing | n ≤ 9 (Fishburn); large-n partial results | small n beyond 9 is a possible SAT target |
| 779 | Deaconescu primes | verified n ≤ 1000; failure "ridiculously" unlikely | skip |
| 982 | Convex polygon, ⌊n/2⌋ distances from a vertex | bounds near 13n/36 | skip |
| 993 | Tree independence polynomials unimodal | all trees n ≤ 32 checked; PatternBoost sampling to 101 | skip |
| 1020 | Erdős matching conjecture | many ranges proved | skip |
| 1041 | Lemniscate path between roots | disproved (degree 7, forum) | done by others |
| 1082 | Distinct distances, no three collinear | single-point version disproved (8 points); main question open | searched ([notes](erdos-1082.md)) |
| 1160 | g(n) ≤ g(2^m) for n ≤ 2^m | holds where g is known | skip |

## Possible targets

, each with low odds: #149 at Δ = 4 (a 5-colourable-type search over graphs with maximum degree 4), #743 tree packing for n = 10–12 by SAT, #114 by numerical optimisation over monic polynomials, #677 by direct search.
