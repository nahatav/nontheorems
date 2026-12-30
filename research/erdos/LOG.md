# Erdős counterexample hunt: log (from 28 December 2026)

Goal: disprove an Erdős problem (or a conjecture attached to one) with an explicit, independently verified counterexample.
Working files outside the repo: the scratchpad folder `erdos/` (database, Lean statements, problem pages).

## Sources gathered
- teorth/erdosproblems `data/problems.yaml` (1221 problems; 614 open, falsifiable, decidable or verifiable).
- google-deepmind/formal-conjectures `FormalConjectures/ErdosProblems` (1115 files): 746 open research statements, 154 of them
  with no asymptotic language (111 problems) — the pool where one finite object can be a counterexample.
- lefttosolve2/open-math-agents catalog (AI-agent registry; many Erdős statements already settled there in Lean).
- Every open problem page on erdosproblems.com, including its "Recent developments" box.

## Screened and dropped (prior art first)
- 883 (coprime graph, all odd cycles): proved for every n in Lean on 2 Dec 2026 (hamiltoneyeinc/erdos883-lean).
- 931: counterexample already found by AlphaProof; an affirmative proof of the intended version is claimed.
- 811: K4 settled by Clemen–Wagner; C6 claimed proved in Lean.
- 213: uniform upper bound now unconditional (Bombieri–Lang resolved), so the answer is already no for large n.
- 132: a counterexample needs every distance except the diameter to occur more than n times; with about n/2 distinct
  distances at best, that is essentially impossible for small n, and a proof of n^{1/32768} many such distances is claimed.
- 719: claimed proved for all large r.

## Current lead
- Problem 10, Granville–Soundararajan variant: every odd integer is a prime plus at most three powers of 2.
  A counterexample has to come from a covering-congruence obstruction (random failure is hopeless: about (log n)^2 representations).

## 28 Dec, morning: #778, #203, #1186
- #778 (clique game): Bob's win is computer-verified for 3 ≤ n ≤ 8 (Cambie et al., arXiv 2505.03497); n = 9 has 36 edges,
  beyond an exhaustive game search here. Dropped.
- #203 (is there m, (m,6)=1, with every 2^k 3^l m + 1 composite?): a real open covering problem. Forum (veljjanoski, Sep 2026)
  reports greedy/local search plateaus at 72–76% coverage. Our analysis: a covering reduces to one dimension exactly when the
  joint quotient of the lattices is cyclic, which forces, for every prime r, all primes p with r | |<2,3> mod p| to share one
  "slope" (the classes of 2 and 3 in H_p/H_p^r). Already for r = 2 the small primes split three ways
  (5, 19, 43 | 7, 17, 31, 41, 73 | 11, 13, 37), so a one-dimensional covering has far too little density. Not pursued further.
- #1186 (PRS conjecture δ_3 = 117/2192 for monochromatic 3-APs in 2-colourings of [n]): reduced exactly to
  δ_3 = 1/16 + min over μ:[0,1]→[−1,1] of (1/4)∬_{0<2b−a≤1} μ(a)μ(b) + (1/16)(∫μ)², using the identity of PRS; parity
  splits and fine-scale mixing cannot help. Checked against brute-force counts. Tabu search from random starts on 200,
  1096 and 1999 cells always returns the PRS 12-block colouring (0.0533759). Evidence for the conjecture; no counterexample.
- #1160 (sum form): Σ_{n<2^m} g(n) ≤ g(2^m) holds for m = 7..10 from the OEIS A000001 table (fails for m ≤ 6, as stated).
- #458: our 25 Dec survey said a failure needs two prime squares in one prime gap. That is incomplete: three prime powers
  with exponents 2, 3 and 5 (or 6) in one gap would also do, since 1/2 + 1/3 + 1/5 > 1. Checked directly for p_k < 10^8,
  and up to 10^24 by listing every pair of prime powers within 3000 of each other: only five prime gaps contain two or
  more prime powers ((7,11), (23,29), (113,127), (2179,2203), (32749,32771)), none fails. Still no counterexample.
- #835, #850, #647, #261, #366, #364, #7: existence questions or heavily searched; not counterexample targets.
- #677: no two equal lcms of k consecutive integers (k = 2..14, both blocks starting below 60000). Low odds; not pursued further.
- #151: page records a check for n ≤ 46 by another project. Dropped.
- #743: forum (8 Sep 2026) reports an exhaustive check at n = 12 (about 220 core-hours, one implementation); n = 10 and 11 done before. n = 13 is beyond a laptop. Dropped.
- #114: a paper claims the full result; interval certificates cover n ≤ 14 (forum). Dropped.
- #149: all connected 4-regular graphs on 15 vertices (805,491) have strong chromatic index ≤ 20 (our sec.c, exact DSATUR). 16 and 17 running.
- #472 (seed 3, 5): the sequence runs for 200,000 terms (last 5,849,653) and never needs a partner index above 135. No sign of stopping.
- #556 and #551: each has a claimed proof (page, 2026). #614: no conjectured value to refute. Problems above 1100: none can be settled by a finite counterexample.
- #64: planned an exhaustive search on 17 to 20 vertices, then dropped it before running. Two September 2026 preprints
  already go much further. Garcia (arXiv 2609.04686) proves by SAT with DRAT certificates that every graph with minimum
  degree 3 on at most 23 vertices has a 4-cycle or an 8-cycle. Ducoffe and Dumitru (arXiv 2609.28594) verify the conjecture
  for all graphs on at most 40 vertices, bipartite graphs on at most 66 and cubic graphs on at most 48. Burkhart
  (arXiv 2611.05060) proves it for Cayley graphs of odd order. Not a laptop target.
  The published general bound is still Markström's 17. Plan: build geng (nauty 2.9.3 source, now in the scratchpad) with a
  PRUNE hook that rejects any graph whose newest vertex lies on a cycle of length 4, 8 or 16, run with -d3, and check it
  against plain geng output for small n.
- #149 result: every connected 4-regular graph on 16 vertices (8,037,418) and on 17 vertices (86,221,634) has a strong edge
  colouring with 20 colours. The totals match the known counts of connected 4-regular graphs (OEIS A006820), so geng split
  the work without losing graphs. Regular graphs only; non-regular graphs with maximum degree 4 at 15–17 vertices are not checked.

## 28 Dec, afternoon: literature sweep, #23, #993, #939
- arXiv sweep: 800 recent listings mentioning Erdős (April to December 2026), saved in the scratchpad (`erdos/arx/`). Many
  Erdős statements were settled in 2026 by computer or AI-assisted work, so every target now needs a fresh arXiv check.
- OEIS data is mirrored on GitHub (oeis/oeisdata, updated 24 Dec 2026) and readable with curl. All 390 sequences linked
  to open Erdős problems are in `erdos/oeisgh/`, with a ranked list of short ones in `short.txt`.
- #23 (n²/25): a June 2026 computer proof for small n was withdrawn, but McKay's catalogue settles every N ≤ 23
  (OEIS A389646). Not pursued.
- #993 (tree independence polynomials unimodal): trees are bipartite, so the last third of the sequence is already known to
  decrease; recent work finds only log-concavity breaks. Low odds.
- #939, r = 4: the open Lean statement `erdos_939` needs one coprime triple a + b = c of 4-full numbers. Cambie's
  exhaustive search (forum, May 2026) excludes max(a, b) ≤ 10^14. Our search (`/root/e939/full3sum_d.c`, all r-full
  numbers up to X, then a two-pointer pass for each c) checks every c ≤ X. It reproduces Nitaj's 271³ + 2³·3⁵·73³ = 919³
  for r = 3 and also finds 1392672604221 + 2126285555779 = 3518958160000 below 10^13. An independent Python program
  (different generator, numpy matching) gives the same counts of r-full numbers and the identical list of 3281 solutions
  for r = 2 below 10^7. r = 4: no solution with c ≤ 10^18 (both programs agree to 10^16); the run to 10^23 is going.
- #85 (is f(n+1) ≥ f(n) for large n, f the minimum degree forcing a C4): Cambie (forum, 17 Sep 2026) reports f(48) = 8 and
  f(50) = 8 and says f(49) is the hard case. A C4-free graph on 49 vertices with minimum degree 7 decides whether f drops at 49,
  but the question is about all large n, so one drop would not disprove it. Not a finite target.
- #97 (convex polygon, every vertex with 4 equidistant others): the page (edited 20 Dec 2026) records a claimed formalised
  disproof with ≫ log log n equidistant vertices. Done by others.
- #939, r = 5: one polynomial identity T1 + T2 + T3 = T0 whose terms stay 5-powerful after X = u^5, Y = v^5 would give
  infinitely many solutions (as the r ≥ 6 construction does). With terms X^a Y^b (pX + qY)^5 and monomials, degree 5 is
  impossible (two fifth powers of linear forms never differ by fewer than three monomials), and an exact search over
  |p|, q ≤ 3 finds nothing in degrees 6 and 7. The polynomial abc theorem bounds the degree of any such identity.
- #149 reduction (our argument, unreviewed): a smallest counterexample with Δ = 4 has minimum degree at least 3. For a leaf
  edge uv, the edges within distance one number at most 3 + 9 = 12. For a vertex v of degree 2 with neighbours u and w, the
  edge vu conflicts with at most 4 + 9 + 3 = 16 edges. So, after 20-colouring G − v, both edges at v can still be coloured.
  All graphs with Δ ≤ 4 on at most 14 vertices are already checked, so 15 vertices needs only connected graphs with
  degrees 3 and 4 (about 4 × 10^8; counts 35,452, 327,041 and 3,325,439 at 11, 12 and 13 vertices). The run on 15 vertices
  is going (two jobs). Control: the C5 blow-up is flagged at 19 colours and passes at 20.
- #939 r = 5 identity search: nothing in degrees 8, 9 and 10 either (|p|, q ≤ 3).

## 28 Dec, evening: prior art on GitHub; new target from the "Missing Erdős problems" thread
- GitHub search is the fastest prior-art check. It showed that #939 r = 4 is already settled in the negative: an OpenAI
  preprint (14 Dec 2026, "Beal's conjecture and primes of order three", Corollary 7.3) excludes two coprime 4-full summands
  with a 4-full sum, formalised in Lean (dumbjack/erdos-939-lean; dawncx0825/jsp-000780-erdos-939-paper).
  joaquimmj/erdos-939 has exhaustive r = 5 searches to 10^22 and identity classifications. Our r = 4 run was stopped.
- #149: James-Software/erdos-149 (Nov 2026) reports exhaustive checks excluding minimal counterexamples on at most 17
  vertices (all degree sequences), plus Lean-checked reductions (minimum degree 3, essential 5-edge-connectivity).
  Our 15-vertex run was stopped. Our note problems/erdos-149.md still says no exhaustive check was published; that
  sentence is now out of date (fixed later the same day).
- New target, not on erdosproblems.com (posted by LouisD in the forum thread "Missing Erdős problems", 29 Apr 2026):
  Erdős, Füredi, Gould and Gunderson (JCTB 1995) proved ex(n, F_k) = ⌊n²/4⌋ + k² − k (k odd), ⌊n²/4⌋ + k² − 3k/2 (k even)
  for n ≥ 50k², and conjectured it for all n ≥ 4k. F_k is k triangles sharing a vertex. One F_k-free graph with more
  edges, n ≥ 4k, disproves it. arXiv and GitHub show no small-case computation.
  - Tool: geng with a PRUNE hook (`/root/efgg/fkprune.c`): G has F_k iff some neighbourhood has a matching of size k; a new
    copy must be centred at the new vertex or a neighbour of it. Validated against an independent networkx checker on
    every graph: 2,290 F_2-free graphs on 8 vertices, 8,820 F_3-free on 8 and 123,685 on 9, equal counts.
  - k = 3: n = 12 has exactly one F_3-free graph with 42 edges (the formula) and none with more; n = 13 has exactly two
    with 48 edges and none with more. The conjecture holds there. n = 14 is running (8 parts).
  - Local search (`/root/efgg/fkls.c`) reaches 42 and 48 in seconds; it will be used for k ≥ 4 near n = 4k.
  - Exact statement (forum post, citing the two paragraphs after Theorem 2.1 of the paper): the formula is proved for
    k ≤ √(n/50) and conjectured for all k ≤ n/4. Of the 114 works citing the paper (OpenAlex), none improves the range
    or computes small cases. The publisher page refuses automated reads, so the paper text itself was not read.
  - Hand checks: K_{n−2k+2,k−1,k−1} is F_k-free and has 5k²−2k−3 edges at n = 4k, k+3 short of the formula, and admits
    no extra edge. Bipartite graphs with extra edges on both sides cannot beat the formula (Chvátal–Hanson bound).
  - Local search: k = 4 reaches the formula exactly at n = 16, 17, 18 (74, 82, 91); k = 5 reaches 118/120 (n = 20) and
    128/130 (n = 21); k = 6 reaches 170/171 (n = 24). Nothing above the formula.
  - Reduction (rigorous). Write f(n) for the formula; f(n) − f(n−1) = ⌊n/2⌋. If ex(n−1, F_k) ≤ f(n−1) and G is F_k-free
    on n vertices with more than f(n) edges, then δ(G) ≥ ⌊n/2⌋ + 1 (else delete a low-degree vertex). For a vertex v of
    degree d, every vertex of N(v) has at least d + δ − n neighbours in N(v); a graph of minimum degree t on d vertices
    has a matching of size min(t, ⌊d/2⌋); so when ⌊δ/2⌋ ≥ k, Δ ≤ n + k − 1 − δ. For k = 3 and even n the graph would be
    (n/2+1)-regular. Script: /root/efgg/climb.sh (geng with -d/-D and the F_k prune).
  - ex(n, F_3) by exhaustive search: n = 5..11 gives 10, 15, 17, 20, 25, 30, 36 against f(n) = 12, 15, 18, 22, 26, 31, 36,
    so f is an upper bound for all n ≤ 13 and the reduction applies from n = 12 on. The climb reproduces n = 12, 13 (0
    graphs) in under a second; n = 14..22 running.
  - EFGG paper read (Gunderson's preprint, home.cc.umanitoba.ca/~gunderso/published_work/paper3.pdf). Conjecture, in
    the paragraph after Theorem 2.1: "(1) gives ex(n,F_k) for all n ≥ 4k (rather than n ≥ 50k²)"; also ex(2k+1,F_k) =
    2k²−1, above (1) for even k ≥ 4. k = 2 is proved for all n ≥ 5 (their Theorem 3.2). Lemma 6.2 (no lower bound on n):
    a graph with a partition V0 ∪ V1 where each side has matching number and maximum degree ≤ k−1, and
    deg_{G[Vi]}(x) + ν(G[N(x) ∩ V_{1−i}]) ≤ k−1, has at most |V0||V1| + f(k−1,k−1) edges. So a counterexample has no such
    partition. Li–Lu–Peng (arXiv 2212.05739, 2023): "This conjecture remains open." Chen–Gould–Pfender–Wei
    (intersecting cliques) and Hou–Qiu–Liu (intersecting odd cycles) make no all-n conjecture.
  - k = 3 climb: no F_3-free graph above (1) for n = 14, 15, 16 (degree windows 8–8, 8–9, 9–9). With the exhaustive
    n ≤ 13 results, the k = 3 case of the conjecture now holds for all n ≤ 16. n = 17 running.

## 28 Dec, night: Erdős–Pomerance analogue of Grimm's problem (from an OEIS comment)
- Source: OEIS A059751 comment, then the paper (Erdős and Pomerance, Util. Math. 24 (1983) 45–65,
  math.dartmouth.edu/~carlp/PDF/38.pdf). f(n) is the largest k such that the composites in n+1..n+k have distinct proper
  divisors; S(n) is the unique minimal blocking set. §6: "We have computed the blocking configurations for all n ≤ 436
  … we conjecture that … for every n, S(n) consists solely of integers the product of two primes." Theorem 3.1(iii)
  proves it for large n, and the proof works whenever f(n) < n^{2/3}. Not an erdosproblems.com entry (#375 is the prime
  version).
- Program /root/grimm/ep.c: sliding window over n with an incremental maximum matching. When the new composite m
  cannot be added, the elements reached by the failed search form a deficient set containing m; every deficient set
  containing m contains them, so they are exactly S(n). It matches all 71 OEIS terms of A059751.
- Result: the conjecture holds for every n ≤ 10^6, and every blocker n+f(n)+1 there is an odd semiprime. A Colab job
  (grimm_ep.sh) runs n ≤ 10^9. A counterexample needs f(n) ≥ n^{2/3}, so this is very unlikely to fail; it is a
  verification, not a lead.
- Colab: n ≤ 10^8 also clean (596 s); the run to 10^9 is going.

## 28 Dec, late night: #699, exact Erdős–Sárközy, F_k climbs, #137, and screening
- #699 (Erdős–Szekeres: for 1 ≤ i < j ≤ n/2 some prime p ≥ i divides gcd(C(n,i), C(n,j))). Status on the site:
  falsifiable, open. Proved for j ≤ 3i/2 and for n = 2j (proof claim on the page); Cong Lu's Rust search covered
  n ≤ 10^7 (github.com/conglu1997/erdos_699_rust). Correction, 29 Dec: Zining Li (kingsgold/erdos-699-binomial-gcd,
  Zenodo 10.5281/zenodo.25341167, 17-18 Dec 2026) had already searched to n = 2·10^10, and arshad3e/erdos-699-index-3
  covers i = 3 to 10^24, as problems/erdos-699.md already said. So the run below does not go past published work.
  - Reduction used: for a prime p > i, p | C(n,i) iff p divides one of n−i+1..n, and p ∤ C(n,j) iff every base-p digit
    of j is at most the matching digit of n (Lucas). So a counterexample needs (n−i, n] prime-free, j ≥ every such p,
    digit domination of j for every such p, and for prime i with i | C(n,i) also domination in base i.
  - Program /root/e699/s699.c: segmented factor sieve, window grown one member at a time, candidates for j built by the
    Chinese remainder theorem from the primes with the largest p/(n mod p + 1), survivors filtered as the window grows.
  - Controls: with p > i required (the stronger form) it finds exactly (10,3,5), (28,3,14), (28,5,14), (244,3,122),
    (2188,3,1094), (1594324,3,797162) up to 3·10^6, the published list for i ≥ 3; an exact big-integer gcd brute
    force agrees in both forms for n ≤ 400.
  - Result: no counterexample for any n ≤ 10^9 (about 1.5·10^10 (n,i) pairs), an independent check of part of the
    published range. The Colab job for 10^9..10^10 was stopped on 29 Dec once the earlier 2·10^10 search was found.
- Erdős–Sárközy exact bound (#13 is solved in the N/3 + O(1) form; Bedert proves |A| ≤ ⌊N/3⌋+1 only for large N).
  SAT (sequential counter, cadical):
  - b = c allowed (the #13 and A016777 reading): for N = 3m, no set of size m+1 for m ≤ 46 (Greathouse's OEIS check: sets of up to 12 elements). Correction,
    29 Dec: Bitmatico (Zenodo 10.5281/zenodo.25714835, 28 Dec 2026) already computed F_2(N) = ⌈N/3⌉ for every N ≤ 290
    in this reading, so our SAT run (stopped at N = 145) only confirms part of their range.
    Bedert's form, size ⌊N/3⌋+2 for every N: none for N ≤ 83 so far; the run continues to N = 200 (it was stopped
    at N = 145; see below).
  - b ≠ c required: fails already at N = 7 with {3, 4, 6, 7}, size 4 > ⌊7/3⌋+1. This reading is not the one on the
    site, so this is not a counterexample to #13.
- F_k climbs on Colab (same geng prune and degree window): k = 4, no F_4-free graph above the formula for n = 10..14;
  k = 5, none for n = 10..14; k = 6 beats the formula at n = 12..14, below its range n ≥ 24, as expected.
- #137 (can a product of k ≥ 3 consecutive integers be powerful?). Program /root/es2/esp.c: every prime ≥ k divides
  one member, so each member is (k−1)-smooth times powerful; anchors are the member coprime to 6 (or 2·odd for k = 3),
  enumerated as smooth × powerful. Agrees with direct factorisation to 10^6 for k = 3..12. Result: none for k = 3, 4
  up to 10^14. Tao (arXiv 2603.27990) reports no very bad interval beyond the trivial ones but gives no search bound.
- Erdős powerful binomial conjecture (C(n,k) powerful for 3 ≤ k ≤ n/2 only for C(50,3)): the same anchor method
  (/root/es2/esb.c, which tests the stronger "no prime p ≥ k with exponent exactly 1") finds only C(50,3) for k = 3
  up to 10^12; brute force agrees for n ≤ 2·10^5. Not an erdosproblems.com entry. Prior work found 29 Dec: M. K. Pham
  (github.com/robertkohahimn/erdos-powerful-products-binomials, 20 Dec 2026) classifies k = 3, 4, 5 completely, but
  conditionally on an announced height inequality; R. R. Kawane (Zenodo 10.5281/zenodo.25365484) closes k = 3 and 4 of
  #137 to 10^24.
- Screened and dropped this stretch: #583 (Gallai; all 11,000 connected even-degree circulants on 19–31 vertices and
  34,000 random dense even graphs decompose; dense case proved by Girão–Granet–Kühn–Osthus), #388 (fixed block lengths
  are finite by Beukers–Shorey–Tijdeman 1999; a disproof needs an infinite family), #114 (certified for n ≤ 14), #151
  (proved for n ≤ 39), #743 (exhaustive to n = 12), #375 (n ≤ 1.9·10^10), #723, #779, #617 and #1160 (proof claims),
  A330076 Erdős–Nicolas (H(n)/d(n) along highly composite numbers falls from 1.07 at 5040 to 0.15 at d(n) = 11520).
- Research agents: one found that 1052 of 1221 problems already have a GitHub repo and that most 2026 disproofs came
  from the literature or from modified classical constructions; the other ranked new searches. Next targets:
  trees versus odd cycles (R(T_n, C_m) = 2n−1 for n ≥ ⌈(2m−1)/3⌉; open window m = 7, n = 5..9 and m = 9, n = 6..13; no
  prior computation found) and the 4-colour Bondy–Erdős case R_4(C_5) = 33 (Boza, Zenodo 22086831, claims R_5(C_5) ≥ 73).

## 29 Dec, early: trees versus odd cycles, 4-colour Bondy–Erdős, repository fixes
- Trees versus odd cycles (Burr–Erdős–Faudree–Rousseau–Schelp 1982; conjecture of Huang, Zhang and Chen restated in
  arXiv 2607.17831): R(T_n, C_m) = 2n−1 for every tree T_n with n ≥ ⌈(2m−1)/3⌉, m odd. Proved for n ≥ 2m−4 and, by
  arXiv 2609.00944, for all large m with an ineffective constant. Open window: m = 7, n = 5..9; m = 9, n = 6..13.
  - Program /root/tc/tc.py: lazy SAT with cadical. A colouring of K_{2n−1} is red/blue; each round, red copies of T
    (networkx monomorphisms) and blue m-cycles (DFS) found in the model become clauses. SAT is a counterexample.
  - Controls: m = 5 gives UNSAT at N = 2n−1 and SAT at N = 2n−2 for all trees on 3, 4, 5 vertices.
  - Results so far: every tree on 5 and 6 vertices satisfies R(T, C_7) = 2n−1. m = 7, n = 7..9 and m = 9, n = 6..8 running.
- Bondy–Erdős, 4 colours: is every 4-colouring of K_33 forced to have a one-coloured C_5? (k = 5 claimed false by
  Boza, Zenodo 22086831.) Program /root/be/be.py, be2.py: colourings invariant under Z_g acting freely on n − f vertices
  and fixing f; one SAT variable per edge orbit and colour, one clause per 5-cycle and colour. Controls: R(C_5, C_5) = 9,
  K_16 3-colourable under Z_2 and Z_4, K_17 circulant UNSAT. Results: no Z_11-invariant colouring of K_33 (48 edge
  orbits, 1 s). Z_3 (176 orbits) and the fixed-point symmetries (Z_32, Z_16, Z_8, Z_4, Z_2 with one fixed vertex; Z_30,
  Z_15, Z_10, Z_6, Z_5 with three) are running.
- Powerful binomials: for k = 3, C(50,3) is still the only case up to 10^16 (1530 s).
- Erdős–Sárközy exact bound, b = c allowed: holds for every N ≤ 124 so far.
- Repository: the Strong Target Conjecture entry is now dropped with credit to Lundberg's 92-vertex counterexample
  (issue 1; the Lean statement matches ours and its CI replay passes). The #149 page now credits James-Software/erdos-149
  (minimal counterexamples excluded to 17 vertices) and lists our 4-regular checks at 15–17 vertices.
- Colab: the k = 6 F_k job was stopped (it searched below n = 24, where the formula is expected to fail).

## 29 Dec, 02:45 UTC
- Bondy–Erdős, 4 colours on K_33: no colouring avoiding a one-coloured C_5 is invariant under Z_32, Z_16 or Z_8 with one
  fixed vertex (Z_8: 251 s), or under Z_30, Z_15 or Z_10 with three fixed vertices. Z_3 (free) and Z_4 (one fixed vertex)
  still solving after two hours.
- Trees versus C_7: every tree on 7 vertices (11 trees) satisfies R(T, C_7) = 13. n = 8, 9 running; m = 9 restarted.
- Erdős–Sárközy exact bound, b = c allowed: holds for every N ≤ 144 (single SAT calls now take 5 to 14 minutes).
- Powerful binomials C(n,k) to 10^16: none for k = 4, 5, 6 (k = 3 has only C(50,3)). k = 7 onward running.
- Colab: #699 from 10^9 to 10^10 has run 2 h 40 min with no candidate (no part finished yet); F_k climbs for k = 4 and
  k = 5 found no graph above the formula at n = 14; Erdős–Pomerance clean to 10^8, 10^9 running.

## 29 Dec, 03:00 UTC: prior-work recheck of the whole registry
- An agent searched every entry again (hexagonmath.org, Palomar, lean4human, open-math-agents, solved-conjectures,
  Zenodo, arXiv, GitHub); each finding was then read at the source before any change. Jia–Song and the median
  Conjecture 6.4 had been refuted first on Zenodo (Hu's preprint also has a connected 16-vertex counterexample,
  checked here from its characteristic polynomial (x−5)(x−3)(x−2)^2(x−1)^4(x+2)^8). Fourteen open entries had been
  settled by others and are dropped; nine are partly settled. Registry now: 23 refuted (6 new), 5 proved, 67 open,
  19 dropped. The paper's totals now read 17 refuted first by others and 6 new.
- New target from this: Jünger–Reinelt–Pulleyblank is disproved only for s >= 53868 (solved-conjectures, 27 Dec).
  A counterexample with small s (5 <= s < 53868) is open; our search covered 3-edge-connected graphs to 10 vertices.
- Colab, 03:06 UTC: Erdős–Pomerance clean to 10^9 (11,106 s, bad = 0 in both forms). Still running: #699 from 10^9 to
  10^10 (3 h 13 min, no candidate), F_k climbs for k = 4 and 5. Locally: no symmetric 4-colouring of K_33 under Z_4 with one
  fixed vertex was found in 2 h (timeout, undecided); every tree on 6 vertices satisfies R(T, C_9) = 11.
- #699 correction: the earlier search by Zining Li reached n = 2·10^10 (Dec 2026), so our 10^9 run is only an
  independent check of part of it; the Colab job e699 (10^9 to 10^10) was stopped at 03:16 UTC.
- Erdős–Sárközy SAT run stopped at N = 145 (all UNSAT): Bitmatico's Zenodo record of 28 Dec already covers N ≤ 290.
- Powerful binomials to 10^16: none for k = 7 either (3028 s); run stopped, since Pham's conditional classification
  covers k ≤ 5 and larger k have no lead.
- Also found: Paul J. Lee (Paulee314/erdos699, Zenodo 10.5281/zenodo.25306666) searched #699 to 2.2·10^12, past Li's
  2·10^10.

## 29 Dec, 04:00 UTC: four-colour Bondy–Erdős, second SAT generator
- R_4(C_5) = 33 is open (33 ≤ R_4(C_5) ≤ 77). The Bondy–Erdős formula already fails at k = 5 (Boza, Zenodo
  10.5281/zenodo.22086831) and for large k (Day–Johnson). No K_33 SAT or symmetric search by others was found (GitHub,
  Zenodo, erdosproblems #556 covers three colours only).
- A second, independent CNF generator (edge orbits of a permutation group G; UNSAT rules out every G-invariant
  colouring). Controls: every K_32 instance under Z_32, Z_16, Z_8, Z_4, Z_2^5, Z_2^4, Z_2^3, Z_2^2 is SAT in seconds, and a
  separate checker confirms the decoded colourings and rejects a planted bad one.
- K_33, 4 colours, no one-coloured C_5, UNSAT under (vertex-orbit sizes): Z_33 (33), Z_32 (32+1), Z_16 (16+16+1),
  Z_11 (11×3), Z_8 (8×4+1), Z_15 (15×2+3), Z_10 (10×3+3), Z_7 (7×4+5), Z_5 (5×6+3), Z_31 (31+2), Z_2^5 (32+1),
  Z_2^4 (16×2+1). Undecided at 40 minutes: Z_4 (4×8+1), Z_3 (3×11), Z_2^3 (8×4+1), Z_3 (3×10+3), Z_6 (6×5+3). Cayley
  colourings: none for Z_33, Z_34, D_17, Z_35, Z_36, Z_3×Z_12, Z_3×Z_3×Z_4.
- 39 C_5-free 4-colourings of K_32 from random seeds have at least four colour-class edge profiles, (256, 128, 64, 48)
  (the Bondy–Erdős blow-up), (240, 128, 80, 48), (224, 124, 82, 66) and (160, 156, 108, 72), so the blow-up is not the
  only extremal colouring. None of the 39 extends to K_33.

## 29 Dec, 04:05 UTC: prior work for our own results, JRP small s
- AutoGraphForge: 19 of our 158 refutations were posted first by M. Llorens Giménez (Zenodo 10.5281/zenodo.24862411,
  4-5 Dec), under identifiers computed differently; found by comparing statement text. Credited everywhere. None of
  our ids appear in the catalogue's own refuted lists, its 16 issues, or the other AutoGraphForge repositories and
  Zenodo records (991e8e84, 338c86c3, a6cc2f98, fe71fb58, 5ed263d5, 5065dd93 are not ours).
- WOWII 425e: no earlier refutation on GitHub (repository and code search), Zenodo or Palomar. Kuberwastaken/c5-k4
  tests it on one 20-vertex graph only (holds there).
- JRP for 5 ≤ s < 53868: nothing on GitHub, Zenodo or arXiv beyond Davis (s ≥ 53868). Colab job jrp1 (6 workers,
  6 h): random cubic 3-edge-connected graphs by iterated 3-terminal substitution of cubic 3-edge-connected gadgets on
  4-10 vertices, 40-127 edges, exact s-partition search (spart -DWIDE) for 5 ≤ s ≤ 22, 30 s per graph. First 700
  graphs: every s has a partition; timeouts are logged and rise with size.

## 29 Dec, 04:20 UTC: hourly check
- Colab: EFGG k = 4, no F_4-free graph above the formula at n = 15 (15,972 s; degree window 8-10), so the k = 4 case
  holds for all n ≤ 15; n = 16 running. k = 5: n = 15 running. jrp1: 700 graphs, no failure.
- Local: trees versus C_7 at n = 8 and C_9 at n = 7, 8 still in the lazy SAT loop; K_33 under Z_6 with 3 fixed points
  past 75 minutes.
- Prior work for our remaining new results (Zenodo, arXiv): nothing for Borg's partition conjectures (arXiv 1304.6563),
  the (-1, 0) eigenvalue conjectures (1709.04009) or Aouchiche–Hansen 5.3; A403966 only Kapre's later record (26 Dec),
  already credited. OpenAlex rate-limited again (429).

## 29 Dec, 04:50 UTC: hourly check
- K_33, 4 colours, no one-coloured C_5: UNSAT under Z_6 with 3 fixed points (5002 s; undecided in the earlier
  40-minute run) and Z_5 with 3 fixed points. Z_2 with 1 fixed point (272 orbits) running.
- jrp1: about 1,700 graphs, no s without a partition. About a quarter hit the 30 s limit; a graph with no partition
  needs an exhaustive search and would most likely be among them, so the timeouts get a longer rerun next.
- hexagonmath API (api/v1/works, 600 works from 2612.10303 to 2612.10906) matched against every open entry and our
  new results by arXiv number and author names. One overlap: A. Kolumum Raja (2612.10704, 29 Dec 00:10 UTC) refutes
  Theorems 3.2 and 5.6 of Alali, Rani, Mir and Nisar independently, about 15 hours after our note (pushed 28 Dec,
  09:40 UTC). Theorem 5.6 stays new for us; the later work is credited in the note, problem page and registry.
- OEIS pass on fresh entries (agent, verified with two programs each): four false statements, all already recorded by
  others in Nov 2026, so none counted. A064169 exceptions continue past "tested to 20000" (4136, 9333, 9416, 9702,
  18030 below 60000; snapss-dev/discoveries, 11 Nov). A000846 and A051924 fail at n = 16843^2 and A014062 at
  n = 16843^4, through the Wolstenholme prime 16843 (snapss-dev, 11 Nov; soux369/math, 27 Nov). Held: A401850 to 7000,
  A392329/A391055/A391269/A392508 to 2·10^8, A392664-A392666, A238977 to 60000, A087178, A108866. Only 5 entries are
  newer than the mirror. Round 2 targets the 1,223 recent conjecture entries that no other project covers.

## 29 Dec, 05:10 UTC: AutoGraphiX survey results added
- The AutoGraphiX survey agent (GERAD G-2013-12 and G-2016-90) found two new refutations, each rechecked here with a
  separate exact program (verify/check_agx_survey.py) and read against rendered pages of the survey. Conjecture 3.3
  (average distance, order and minimum degree) fails for every delta >= 6: two K_{delta+1} joined by an edge exceed the
  bound by (2d^3 - 25d^2 + 101d - 134)/((d+1)(2d+1)), 25/13 > 171/91 at delta = 6; the survey's extremal graph (b)
  meets the bound for delta = 3, 4, 5 and exceeds it from 6. Table 8's odd-n bounds on r/rho (12/7 > 8/5 at n = 9,
  infinite family C_{2q} with every other vertex doubled) and on r - Ra, r/Ra (every odd n >= 5) fail. Prior work:
  web, arXiv, OpenAlex, hexagonmath, GitHub, Palomar, the 2023 remoteness survey; nothing found (Zenodo returned 403).
  Not counted: q1 - chi <= (3n-8)/2 (He, Jin and Zhang 2013 first); pi - Ra fails only for 4 <= n <= 8.
- Totals now 116 entries, 25 refuted, 8 new; the paper's count sentence and PDF are updated.

## 29 Dec, 05:30 UTC: queued while away
- Colab jrp2: waits for jrp1 to finish (about 09:40 UTC), then reruns every graph that hit jrp1's 30 s limit, one s at
  a time from 5 to 22 with 120 s each, 7 workers, 9 hours at most. Prints FAIL (no s-partition) and TO2 (still open).
- Local: K_33, 4 colours, Z_4 with 1 fixed point again, now with kissat and a 6-hour limit (cadical timed out at 2 h).
- Still running: K_33 Z_2 with 1 fixed point, trees against C_7 (n = 8, 9) and C_9 (n = 7, 8), Colab EFGG k = 4
  (n = 16) and k = 5 (n = 15), and the OEIS second-round agent.
- Also queued, 05:35 UTC: Colab agx3, every connected graph on 11 vertices with minimum degree at least 3 (nauty-geng,
  32 parts, 4 low-priority workers), largest average distance per minimum degree against Conjecture 3.3 of the
  AutoGraphiX survey, the open case delta = 3, 4, 5; sanity check at n = 10 first. Local: K_33 4-colour Z_3 with
  3 fixed points (kissat, 6 h). The OEIS second-round agent was stopped.
- Also queued, 05:40 UTC: trees against C_9 at n = 9 (6 h). A K_33 Z_3 run without fixed points was started and
  stopped at once to keep WSL under 3 GB; it waits for a free slot. Local load is now 7 solver threads.

## 29 Dec, 07:45 UTC: hourly check
- Colab agx3 finished: all 577,076,528 connected graphs on 11 vertices with minimum degree at least 3 (count agrees
  with the registry's earlier enumeration). Largest average distance 141/55, 118/55, 82/55, 7/5 for delta = 3, 4, 5, 6,
  all below the bound of AutoGraphiX Conjecture 3.3; the n = 10 sanity check matched (maxW 111, 85, 65). So the open
  part of the conjecture (delta <= 5) holds to 11 vertices.
- Colab efgg_k5: n = 14 none; n = 15 hit the 20,000 s limit. efgg_k4b n = 16 still running (8 h). jrp1: about 7,600
  graphs, no FAIL, about 2,000 timeouts; jrp2 waits for it (ends about 09:40 UTC).
- Local: K_33 Z_2 with 1 fixed point hit its 2 h limit (undecided). Z_4 f1 and Z_3 f3 (kissat) at 2 h 18 min, Z_3
  without fixed points started (6 h). Trees against C_7 at n = 8 and C_9 at n = 7, 8, 9 still in SAT rounds.
- Prior work: hexagonmath works 2612.10898-2612.10988 (76 new) checked against the registry; nothing touches our
  entries. Erdős #137 (no product of consecutive integers is powerful): X. An, hexagonmath 2612.10968, gives the
  negative answer with a Lean proof (posted 15-17 Dec on GitHub, dawncx0825/jsp-000141-erdos-137), so our #137 search
  is retired. Zenodo, searched by hand (the API returns 403): nothing on Conjecture 3.3 or the Table 8 rows.

## 29 Dec, 08:10 UTC: new search methods
- #64 (Erdős–Gyárfás): prior work updated. D. Garcia (arXiv 2609.04686, September 2026) shows by a DRAT-certified SAT
  search that any counterexample has at least 24 vertices (our page said 17); J.-F. Culus (arXiv 2610.26403) covers
  projective cubic graphs of large edge-width. Nothing found on vertex-transitive or Cayley graphs, so a Colab job now
  streams the census of all 111,360 cubic vertex-transitive graphs to 1,280 vertices (Potočnik, Spiga, Verret; Zenodo
  6576526) and looks for a 4-, 8- or 16-cycle through one vertex of each (enough, by vertex-transitivity).
- Family sweep (new method): the AutoGraphiX average-distance bound first fails at 14 vertices, past our exhaustive
  searches, so the open bound conjectures are now also tested on about 25 structured families (cliques joined or
  sharing vertices, barbells, lollipops, pineapples, complete splits, Turán graphs, cycle blow-ups, tadpoles, brooms,
  prisms, generalized Petersen graphs). Up to 16 vertices only the known equality cases are tight; 17 to 40 running.
- Stopped the trees-against-C_9 runs at n = 8 and 9 (5 h and 2.5 h with no SAT round finished) to free two threads.

## 29 Dec, 08:50 UTC: prior-work recheck of the twelve new results, and formal-conjectures as a source
- An agent searched the twelve results counted as new again; every overlap it reported was then read at the source.
  Graffiti.pc proofs: 412b, 397c and 412d were proved first by J. J. Gebendorfer (manuscripts of 1 September,
  14 October and 31 August 2026, filed as google-deepmind/formal-conjectures issues 7233, 7331 and 7226 on 12 to 14
  October, Lean in pull requests 7375, 7338 and 7376), and 343 by levzzz5154 (open-problems-lean, Lean, 27 November).
  Of our seven proofs only 436c is new; the registry, problem page, findings, site and RESULTS.md now say so. 232 and
  325 (no counterexample from us) were proved by vjdad4m in November.
- AutoGraphiX Conjecture 3.3: the GERAD abstract of the 2008 original (G-2008-35) says conjectures were given for
  minimum degree 3, 4 and 5, with two more for n = (δ+1)k and n = (δ+1)k + 2. The note and page now say that the
  refuted statement is the general form printed in the 2013 and 2016 surveys. Nothing else changes: no earlier
  refutation of either AutoGraphiX result, nor of 425e, Theorem 5.6 (before Raja), the Borg minimality, A403966, the
  OEIS proofs, the 158 AutoGraphForge refutations, or the Aouchiche-Hansen equality cases.
- formal-conjectures (Lean statements of open problems, cloned 29 Dec): of its 179 Written on the Wall II files, 21
  are open; we had not tested 15. The register already lists submitted counterexamples for 392e and 395a and proofs
  for 111, 137, 177 and 183 (137 has a three-line proof: a connected graph with no induced P_4 is a cograph, whose
  complement is disconnected). The other nine (180, 182, 384b, 389a and its rounding variants, 399c, 402, 434d,
  434e) hold on every connected graph to 8 vertices (12,111); 9 vertices running.

## 29 Dec, 10:30 UTC: a refuted AutoGraphiX conjecture on algebraic connectivity, and census checks

- New result (smallest-known): Belhaiza, de Abreu, Hansen and Oliveira (2005) Conjecture 1.1 fails. At n = 7, m = 8,
  two triangles through a middle vertex (FCQrO) have a = 2 - sqrt 3, below the only path-complete graph (0.2765).
  The candidate agent found it; here it was rechecked by hand (symmetry argument, exact quintic), by
  `verify/check_belhaiza.py` (sympy, networkx atlas) and by a separate batched numpy search of all graphs to 10
  vertices (10 failing pairs, 5 ties). Prior work: Shao-Guo-Shan 2008 / Li-Guo-Shiu 2010 Fig. 4 give the bicyclic
  minimiser B1 (two triangles and a path) for n >= 9, which already contradicts the conjecture at m = n + 1. Neither
  connects it to the conjecture; Biyikoglu-Leydold 2012 still call it a conjecture (full text blocked by Cloudflare).
- Erdős–Gyárfás on the cubic vertex-transitive census (cvt3, Colab): 100 of 111,360 graphs have no 4-, 8- or 16-cycle.
  This repeats Gebendorfer, Zenodo 10.5281/zenodo.18631619 (13 Feb 2026), who found exactly these 100 and a 32-cycle
  in each. Not new. cvt5 (Colab) checks the 32-cycles independently; the Cayley set to 5000 vertices (cvt2) would
  extend his window.
- Kourovka 20.115 (Wilde): o(x) chi(1) divides |G| whenever chi(x) != 0 holds on all 2,678 tables of the GAP
  character table library. 19.108 (odd p-groups): holds on all groups of order 3^k, k <= 6 (a run on 3^7, 5^5, 5^6, 7^5 and up is in progress). These
  are sanity checks; Wilde and Malle-Navarro-Tiep cover far more.
- Graffiti conjectures 180, 182, 384b, 389a, 399c, 402, 434d, 434e (formal-conjectures): hold on all 261,080 connected
  9-vertex graphs.
- The claims-check agent recomputed 25 claims from December papers and all held. It extended two published checks:
  arXiv 2612.03860 Conj. 7.1 holds for trees to 20 vertices, and arXiv 2612.43547 holds for cubic graphs to 20 vertices.

## 29 Dec, 11:00 UTC: record extensions, and an AutoGraphiX sweep

- Stevanović–Ilić (2010) conjecture: the complete Δ-ary tree minimises the distance spectral radius among trees with
  maximum degree Δ. It is proved only for Δ ≥ ⌈n/2⌉ (Luo–Zhou 2015) and for 2Δ+1 ≤ n ≤ Δ²+1 (arXiv 2610.34114). Our
  search (`src/distspec/dsr_maxdeg.c`, gentreeg parent arrays, power iteration) covered all trees for Δ = 3 to 28
  vertices (32.9 million at n = 28) and Δ = 4 to 24. The complete tree is the unique minimiser every time, at least
  0.19 below the runner-up. Δ = 5 and 6 are still running. The first version's stopping test was too strict for
  floating point (2000 iterations every time); it now stops at a relative change of 4e-15·n (about 15 iterations).
- Colab alg11: Belhaiza et al. Conjecture 1.1 on all connected 11-vertex graphs, every m (running). Colab cvt6:
  Erdős–Gyárfás on all cubic Cayley graphs to 5000 vertices (running).
- Colab efgg_k4b: k = 4, n = 16 hit the 20,000 s limit (n ≤ 15 clean, logged before).
- GAP: Wilde 19.108 also holds on all 9,310 groups of order 3^7.
- An agent was started to sweep the "VNS for extremal graphs" series exhaustively to about 10 vertices, the method that
  found the Belhaiza counterexample.

## 29 Dec, 11:20 UTC: Erdős–Gyárfás on all cubic Cayley graphs to 5000 vertices

- Colab cvt6 (933 s): all 1,939,864 cubic Cayley graphs in the graphsym.net lists (2,499 files, orders 4 to 5000)
  have a cycle of length 4, 8, 16 or 32 through vertex 0 (39,585 / 185,799 / 1,694,924 / 19,556). None needed 64,
  nothing timed out, every graph was connected and cubic. Recorded on problems/erdos-64.md and the registry as a
  record extension.
- Prior work: Gebendorfer's Zenodo record (read through the DataCite API, since Zenodo pages show a bot check) covers
  only the vertex-transitive census to 1280. Marszałek's Machina Mundi has the same census plus cubic symmetric graphs
  to 10,000. Kwok covers special PSL₂(p) Cayley families. GitHub repos (nicogarrr, graphoratory, eg-explorer,
  Prixkuri) have no Cayley-graph census. We found no earlier check of all cubic Cayley graphs past 1280.
- Independent re-check cvt7 queued on Colab: a new sparse6 parser, iterative DFS from a start vertex that depends on
  the graph, edge-by-edge cycle checks, a comparison of per-file counts and L = 32 lists with cvt6, and a networkx
  re-parse of a sample.
- Stevanović–Ilić: Δ = 5 holds through 23 vertices so far. Larger cases (Δ = 3 at 29 to 31, Δ = 4 at 25 to 27) were
  moved to Colab (dsr1), to keep local use at 8 threads. The GAP Wilde 19.108 run was stopped after 3^7 (9,310
  groups) and 5^5 (77 groups), both clean.
- Read Roucairol–Cazenave (arXiv 2207.03343, 2409.18626): Graffiti and Wagner conjectures, nothing on Belhaiza or the
  AutoGraphiX algebraic-connectivity statements. The 2010 spectral survey (for C29) is still unreadable here: GERAD has
  no PDF, and ScienceDirect blocks this connection.
- Stevanović–Ilić, local runs finished: Δ = 5 to 25 vertices (37.5 million trees at n = 25) and Δ = 6 to 24, besides
  Δ = 3 to 28 and Δ = 4 to 25. The complete tree is the unique minimiser in every case; the smallest margin to the
  runner-up is 0.179 (Δ = 5).
- Lost runs: stopping the extra tree loop, I killed its parent process, which was a WSL session process. That ended
  every WSL job: the three K₃₃ kissat runs (about 4.8 h of 6 h lost each), the trees-versus-C₇/C₉ runs and the
  AutoGraphiX agent's runner. No results were lost, because none had finished. The three kissat runs restarted with
  the same CNF files and a 6 h limit (log in /root/be/k33_restart.log), and tc.py restarted at the unfinished sizes
  (C₇: n = 8, 9; C₉: n = 7, 8). Lesson: stop programs by their own pid only, never a parent found by ppid.
- Then WSL refused new sessions (Wsl/Service/E_UNEXPECTED). Restarting only the Ubuntu distribution fixed it
  (`wsl --terminate Ubuntu`); Docker's distribution was untouched. The runs were started a second time. C: has 6.6 GB
  free (12 GB this morning). The 31.9 GB WSL image is mostly the user's own folders, which were left alone; four old
  CNF files of ours (about 200 MB) were deleted inside WSL.

## 29 Dec, 11:45 UTC: Cayley check confirmed; spectral gap conjectures

- WSL: Ubuntu was restarted a second time at about 05:36 WSL time, and not by me (the AutoGraphiX agent was asked not
  to restart WSL). The K₃₃ and tree-versus-cycle runs were started again, detached inside WSL. C: is steady at 6.1 GB.
- Colab cvt7 matched cvt6 exactly (file by file, and the 19,556 graphs that need 32). Every cycle was checked edge by
  edge, and networkx re-read 3,584 sampled graphs. The Cayley-graph result is now confirmed. Code:
  src/erdosgyarfas/eg7.c.
- Colab jrp1 finished: 12,700 random cubic 3-edge-connected graphs, no failure, 3,357 timeouts (re-run in jrp2: so
  far no FAIL and 55 still open after 120 s).
- Citing works of Belhaiza et al. (OpenAlex, 24): none reports a counterexample. Among them is Stanić, Graphs with
  small spectral gap (ELA 2013), whose Conjecture 2.1 says the double kite minimises λ₁ − λ₂ over connected graphs
  (checked by him to 10 vertices). Liu, Tait and Wang (arXiv 2609.37774) prove it only for sufficiently large n.
  The tree version (Jovović, Koledin and Stanić 2017, double comets) was checked to 20 vertices.
- New search, src/spectralgap/tgap.c: Jacobs–Trevisan elimination counts the eigenvalues above x in O(n), λ₁ by
  bisection between √Δ and 2√(Δ−1), then one count decides whether a tree beats the best double comet. It reproduces
  the paper's minimisers (n ≤ 20), and numpy agrees on C(2,5). All trees to 22 vertices: the best double comet is the
  unique minimiser (C(5,12), gap 0.000687 at n = 22). Colab tgap1 runs n = 23 to 28. A general-graph run at
  n = 11 (about 10⁹ graphs) is next, after alg11 frees Colab.

## 29 Dec, 12:45 UTC: after a usage-limit pause

- The WSL VM shut down during the pause (it had just booted at 12:41 UTC), so the K₃₃ and tree-versus-cycle runs were
  started a fourth time; the AutoGraphiX agent, stopped by the usage limit while checking its n = 10 run, was resumed.
  C: has 7.9 GB free.
- Colab tgap1 (trees, spectral gap): n = 23 to 26 all have the best double comet as the unique minimiser
  (C(5, n − 10); 279,793,450 trees at n = 26, gap 0.0000429). n = 27 and 28 are running.
- Colab dsr1 (Stevanović–Ilić): Δ = 3 at n = 29 (75,021,749 trees), the complete tree is again the unique minimiser.
  Colab is overloaded (load 25 on 8 cores), so the rest of dsr1 is slow; no new Colab jobs this hour.

## 29 Dec, 13:30 UTC: two AutoGraphiX products

- VNS 19 Conjecture 4 (Aouchiche, Hansen and Zheng, MATCH 58, 2007): R * a least for a balanced double comet from
  n = 10. False: at n = 37 DC(8, 7) has 0.1221867 < 0.1222091 (best balanced, DC(7, 7)) and the path; exact by
  inertia counts in rationals plus interval arithmetic (`verify/check_vns19_randic.py`). Same at n = 48 and 55. For
  10 <= n <= 13 the path beats every balanced double comet; at n = 10 the path is the unique minimiser over all
  11,716,571 connected graphs. Prior work: 23 citing works (OpenAlex), the 2013 survey and Gebendorfer's audit
  (zenodo 21843723, R/a only) say nothing on it; Li-Shi (arXiv 1012.4856) prove only path cases. Marked new.
  Note `notes/vns19-randic-algebraic-connectivity.md`.
- Survey G-2013-12 Table 9, q1 * pi <= 2n - 2: first fails at n = 10 (ICQRDitlW, 18.017 > 18), holds to 9; kites fail
  from 11. Zixuan He (zenodo 25039169) refuted it first with Ki(13, 6); the record itself was rate-limited (410, then
  403), so only its DataCite description was read. Marked already-known, credited on `problems/agx-survey-2013.md`.
- Still to check from the same agent sweep: the equality cases of VNS 17 Theorems 2.2 and 2.3, the Table 9 kite rows
  q1 * rho and q1 / a, and the misprints in Theorem 4.10 and Conjecture 5.6 of the survey.
- VNS 17 Theorem 2.2 (and survey Theorem 4.8): for n = 3k + 2 both S(n, 2k+1) and S(n, 2k+2) reach alpha + lambda1 =
  4k + 2 (the square roots are 3k + 2 and 3k + 1), so the "if and only if S(n, a')" is wrong; at n = 5 the star is
  the second graph. Recorded as a wrong equality case, `problems/vns17-theorems.md`.
- Gebendorfer's tadpole record zenodo 21827917 (Aug 2026, "Randic index-algebraic connectivity conjecture") has no
  readable description; tadpoles are above the best trees for R * a at every n from 10 to 60, so it is not about the
  double comet part. Added to the R * a note's earlier work.
- Started: R * a minimum over all trees, n = 17 to 25 (WSL, /root/tra, 3 threads); to 16 the best double comet (or the
  path) is the unique tree minimiser.
- VNS 17 Theorem 2.3 (lambda1 - beta, even n): as printed (2 pi/(n+1)) attained by no graph; the comb's index uses
  2 pi/(n+2). All connected graphs on 4, 6, 8 vertices: comb is the unique minimiser at the n + 2 value. Same page.

## 29 Dec, 14:00 UTC: Table 9 kite rows; trees for R * a

- R * a over all trees: n = 25 (104,636,890 trees) and 26 (279,793,450): DC(4, 4) and DC(5, 5) are the unique tree
  minimisers. n = 27 running (3 parts).
- Table 9 q1/a (max at Ki(n, ceil(n/3)+1), structural open): the maximiser to 9 vertices is always a kite but not that
  one; at n = 9 Ki(9, 5) beats Ki(9, 4) under both floor and ceiling readings (exact). Already known: Zixuan He,
  zenodo 25039157, and n1stal/conjecture-lab essay hansen-lucas-spectral-ratio (7-vertex kite, floor reading).
- Table 9 q1 * rho (max at Ki(n, ceil((n+4)/2))): fails from n = 5; already known (He, zenodo 25039169, Conjecture 23).
- He has a series of Zenodo records on Table 9 (signless-connectivity gap, clique with one leaf, least signless
  eigenvalue over chromatic number) and on the Lin-Miao-Guo spread conjecture: treat that table as mined, and check
  his records (DataCite query "signless") before any further Table 9 claim.
- Prior work found in n1stal/conjecture-lab (J. Nistal, AI-assisted, Lean): (i) the Jovovic-Koledin-Stanic tree
  spectral gap conjecture is claimed complete (9 Dec 2026, orders 21..199, with Cai-Chen-Zhang arXiv 2610.02913 for
  n >= 200): registry entry jks-tree-spectral-gap set to dropped; our run to 26 stays as a uniqueness record. Colab
  tgap1 (n = 27, 28) is now only a uniqueness extension. (ii) hansen-lucas-spectral-ratio (q1/a) and
  hansen-lucas-spectral-products (maximiser clauses of Conjectures 22 and 23; the finite-order inequality of 22 is
  not addressed, so our n = 10 is still the smallest counterexample to it). Nothing there on R * a, VNS 17, Belhaiza,
  Stanic's double kite or Stevanovic-Ilic. Add conjecture-lab's results-index.md to every prior-work search.

## 29 Dec, 15:00 UTC: distance energy; trees to 28

- R * a over all trees: n = 27 (751,065,460) and 28 (2,023,443,032): DC(5, 5) unique. n = 29 running (4 parts).
- Caporossi-Chasset-Furtula 2009 (GERAD G-2009-64) Conjecture 5, ED <= 4n(n^2-2m-n)/(n^2-2m) for
  (n-2)(n-3)/2 <= m <= n(n-3)/2: false for every n from 5 to 10. Exhaustive over the range: failures only at the lowest
  1-3 values of m; at m = (n-2)(n-3)/2 the maximiser is F_n (K_{n-3}, x joined to n - 5 clique vertices, path x y z),
  which is the structure of the paper's own Conjecture 4. F_n holds the bound from n = 11. Exact check. Prior work:
  28 citing works, DataCite, GitHub, conjecture-lab: only the complete multipartite conjecture (Stevanovic et al.
  2013) is settled. Marked new; note `notes/ccf-distance-energy.md`.

## 29 Dec, 15:40 UTC: trees to 29; distance energy at 11 vertices

- R * a over all trees, n = 29 (5,469,566,585 trees in 4 parts): DC(5, 5) is the unique minimiser. Note and registry
  updated to 29.
- CCF Conjecture 5 at n = 11, all connected graphs with 36 <= m <= 44 (17,387,811): no violator; the maximiser at
  m = 36 is F_11 (33.3782 < 34.1224). The note says so.
- CCF Conjectures 3 (ED >= 4(n - 1 - m/n)) and 6 (upper bound for m >= n(n-3)/2): hold for all connected graphs to
  9 vertices and for n = 10 with m >= 35. Neither claims equality cases, so the agent's "not attained" flags are
  not counterexamples. AH11 Conjecture 4.4 (PK(n, m) maximises the distance signless Laplacian index) claims no
  uniqueness, so the tie at (10, 42) is not one either.
- Das, Aouchiche, Hansen (G-2017-96) Problem 4, a connected G other than K_n with E = LE = SLE = DE = DLE = DSLE:
  none on at most 9 vertices (all connected graphs), and no circulant on 4 to 30 vertices has E = DE (for
  circulants the six reduce to E = DE). A question, not a conjecture; nothing to record.
- Started: CCF Conjecture 4 (maximisers for m <= (n-2)(n-3)/2 are path-complete) at n = 11, m = 10..35, 3 threads
  (/root/ccf/c4_11_*.txt).

## 29 Dec, 16:40 UTC: distance energy is already known; Colab stopped

- Prior-work recheck: Omar (GitHub omar7550/ml-optimization-frontiers, folder
  aouchiche-hansen-laa2014-conj813-distance-energy, imported 7 Dec 2026) refutes CCF Conjecture 5 with PK(n, m) at
  twelve pairs for 5 <= n <= 10 (our F_n are these PK graphs; the twelve pairs are exactly our Table 2), and CCF
  Conjecture 4 (= Aouchiche-Hansen survey Conjecture 8.12/8.13) for every n >= 12 with complete multipartite graphs.
  So ccf-distance-energy is now already-known: headline, site row and RESULTS section removed; findings row
  (first: true) and note credit added. Our exhaustive search to 11 vertices stays as the addition. The n = 11 run of
  Conjecture 4 is now only a record (and would show whether n = 11 still holds; they show n >= 12 fails).
- Checked the same author's other repositories (math-open-problems, 57 folders; ml-optimization-frontiers, 116):
  no other overlap with our results.
- Aouchiche-Hansen distance spectra survey (GERAD G-2013-81), Section 7, Graffiti conjectures on distance
  eigenvalues: WOW 404 proved (LAA 2015), WOW 284 refuted (arXiv 2607.27452), WOW 313 refuted (omar7550, Dec 2026),
  WOW 36 follows from interlacing (a diametral shortest path is an isometric subgraph whose distance matrix has D
  negative eigenvalues). WOW 32 and 283 hold for all connected graphs to 8 vertices (9 running); also WOW 32 held on
  the c5-k4 graph arsenal (Kuberwastaken/c5-k4).
- Colab bridge: status.txt last written 15:25 UTC; the runtime has stopped. Final outputs: tgap1 to n = 27
  (comet unique), dsr1 Delta = 3 to 29, jrp2 1 of ~30 parts, alg11 and cvt4 nothing. Needs the bridge cell rerun.
- WOW 32 and 283 also hold for all 261,080 connected graphs on 9 vertices.
- Global GitHub code search (report numbers, titles, author names, arXiv ids) for the other eight results marked
  new (425e, Alali Thm 5.6, VNS 19 R * a, the two G-2013-12 rows, 1806.01821, A403966, 2609.03478, G-2011-77 path):
  nothing earlier found; the only hit (nidrissi/mathbox) cites the AutoGraphForge paper. All eight stay new.
- All 8 local threads busy (3 kissat, 2 cadical, 3 for the CCF Conjecture 4 run at n = 11); no new search started.

## 29 Dec, 17:40 UTC: Kneser r-independent sets (taken); tree spectral gap to 27

- Scanned the 60 newest math.CO arXiv papers with "conjecture" in the abstract. Picked arXiv 2612.43430 (Zhang, 27
  Dec), Conjectures A and B on alpha_r(K_{n:k}), the largest union of r intersecting k-families (a question of
  Erdős). Exact CP-SAT checks (values, and the structure claim by forbidding every conjectured labelled family):
  both hold at (6,2,2), (6,2,3), (7,2,3), (7,2,4), (8,2,2), (8,2,3), (7,3,2). Then the global GitHub search found
  Conjecture A already disproved twice (Matthew-Eucaristo/math-problems at n = 25, k = r = 8;
  blakestone-x/math at (26, 10, 5), today) and B's structure settled for k = 3 (math-problems, kneser-triples).
  Recorded as dropped. Lesson: new arXiv conjectures are claimed within a day or two; search GitHub before computing.
- jks-tree-spectral-gap: Colab tgap1 finished n = 27 before the runtime stopped (751,065,460 trees, C(5, 17)
  unique); registry updated.
- Colab still down (status.txt 15:25 UTC). Local: 3 kissat (near their 6 h limit), 2 cadical, CCF Conjecture 4 at
  n = 11 on 3 threads (paused twice briefly for the CP-SAT runs, resumed).

## 29 Dec, 18:40 UTC: K33 runs ended; sources for older conjectures

- The three K33 kissat runs (k33_g3_f0k, k33_g4_f1k, k33_g3_f3k) hit their 6 h limit again with no answer
  (k33_restart.log). Not restarted: two 6 h attempts each; the cases stay undecided.
- AutoGraphiX VNS 20 (MATCH 58, 2007): its printed Conjectures 1 (R * alpha) and 2 (pineapples maximise
  lambda_1 - average degree) were already checked to 10 vertices by the agent sweep (hold). The full list of 171
  open comparisons is not in the paper. VNS 21, 24 and 25 (GERAD G-2006-73, G-2007-33, G-2007-47) and the 2010
  spectral survey (G-2009-18) have no PDF on GERAD (numeric ids scanned), ScienceDirect blocks us, and the Ghent copy
  of VNS 21 is not served.
- Roucairol and Cazenave (arXiv 2409.18626) searched the spectral Graffiti and AutoGraphiX conjectures of the 2010
  survey but skipped every conjecture whose score needs an NP-hard invariant (colouring, independence,
  domination). Their repository RoucairolMilo/refutation-COCOON2022 has a copy of Written on the Wall (July 2004,
  216 pages, Type 3 fonts, no text layer). A research agent is transcribing it from page images into a list of
  conjectures with their 2004 status, to pick open ones with NP-hard invariants on 20 to 30 vertices.
- Started: tree spectral gap (JKS) uniqueness at n = 28 (2,023,443,032 trees), 3 threads, /root/tgap_out.

## 29 Dec, 19:40 UTC: Written on the Wall transcribed; two AutoGraphiX results already known (AI Village)

- A research agent transcribed Written on the Wall (July 2004) from page images: 618 conjectures, pp. 3-215, with
  the 2004 status (228 open, 194 unclear, 103 proved, 93 refuted). Scratch copy only (wow_conjectures.jsonl,
  wow_glossary.md, open_computable.md), not committed: the transcription is unchecked.
- WOW 876 (d-regular triangle-free: d <= min over v of the odd-sphere vertices minus their inner edges): checked on the
  page image. Holds for every 4-regular triangle-free graph to 14 vertices, fails for the circulant C_19(1, 7)
  (omega = 3 < 4), C_19(2, 3), and C_25(1, 7) (omega = 2); independent BFS check agrees. Already refuted: the AI
  Village project (gitlab.com/ai-village-agents/village/graffiti-verification, section 7ak) and B. Senk's project
  (15 vertices). The agent's other suggestions, 863 and 766-768, 773, are settled there too (sections 7at, 7al, 7jl).
- Their README (5.5 MB, 481 refutations, 234 from Graffiti and WOWII and 247 from the literature, including some
  2,000 lines on the 2006 AutoGraphiX thesis of Aouchiche) was searched for every result we mark new. Two were there
  first:
  - VNS 19 Conjecture 4 (R * a): section 7js, 9 Sep 2026, same DC(8, 7) at n = 37, same orders 48 and 55, the path
    for 10 <= n <= 13, all graphs at n = 10. Reclassified already-known; our trees to 29 vertices stay as the addition.
  - The three Table 8 rows of G-2013-12 (r/rho, r - Ra, r/Ra): sections 7ku and 7kt, 15-16 Sep 2026, as thesis
    Conjectures A.355, A.361 and A.363, with HCOethk, twinned even cycles and the same tree. Reclassified
    already-known.
  - Not there: 425e (they refuted 425d), Alali Theorem 5.6, Conjecture 3.3 on average distance, 1806.01821, A403966,
    AutoGraphForge, dL2 path (Conjecture 5.3), Belhaiza.
  Both moved from the headline results to the findings in every view (registry, findings, site, RESULTS, notes,
  notes/README, problem page, CHANGELOG, STATUS); the stale certificate pages (and the one left from distance energy)
  were removed.
- Lesson: Graffiti, WOWII and the AutoGraphiX thesis are heavily mined by the AI Village project; their README is the
  first prior-work check for any of these sources (download it with curl from gitlab raw, grep for witnesses).
- Of the 2004 "open" Written on the Wall entries, 36 are never named in the AI Village README; most are number
  theory, Paley graphs, interpolation problems or the fullerene block (which they scanned to order 80 in bulk). Seven
  general ones with clear definitions (150, 168, 219, 254, 262, 290, 291: derivatives of Laplacian and gravity
  spectra, the smallest adjacency eigenvalue against Even, girth-5 bounds with mean gravity) hold for all connected
  graphs to 9 vertices; 262 is tight (equality), the rest have slack growing with n. Not pursued further: WOW looks
  mined out.

## 29 Dec, 20:20 UTC: Naserasr-Wang conjectures on j-colourable Kneser families

- Jobs: CCF Conjecture 4 at n = 11, part 0 of 3 finished (per-m maxima of distance energy for m = 10..35, with
  argmax graph6); parts 1 and 2 still running. Tree gap n = 28 (3 threads) running. Colab still down.
- New source: Naserasr and Wang, arXiv 2612.42004 (25 Dec 2026). Conjecture 1: alpha_j(K(n, k)) is the largest
  union of j strict weighted majorities; Conjecture 2: structure; Conjecture 3: alpha_j at n = 2k + j - 1;
  Conjecture 4: alpha_2(K(2k + s, k)) = C(n, k) - min_a H_a(k, s). They verify Conjecture 4 for s = 1 (odd graphs,
  proved) and s = 2, k <= 12. Prior work: Matthew-Eucaristo/math-problems (kneser-triples proves the Conjecture 3
  structure for k = 3; kneser-omissions refutes Zhang's Conjecture A, not these). Nothing on Conjecture 4 for s >= 3.
- Frankl's theorem for the Erdos matching conjecture with no three pairwise disjoint sets gives alpha_2 <= two stars
  for n >= 3k, so Conjecture 4 (which predicts two stars there for small k) is settled when n >= 3k. The first open
  cases are n = 2k + s < 3k with s >= 3: K(11, 4) (prediction 204), K(13, 5) and K(14, 5) (825, 1210).
  CP-SAT on K(11, 4), two colours, started (1 thread, 50 min limit).
- Correction: K(11, 4) is not open. The bound alpha_2(K(v, d)) <= C(v-1, d-1) + C(v-2, d-1) (two stars) holds for
  v >= (3 + sqrt 5) d / 2, as quoted in Kuryatnikova-Sotirov-Vera (arXiv 2001.09644, bound (34)), so Conjecture 4
  is settled for n >= 2.618k. The CP-SAT run on K(11, 4) (1 thread, 50 min) found no solution and is moot. Open
  cases with s >= 3: K(13, 5), K(15, 6), K(17, 7), K(18, 7), K(19, 8), K(20, 8), ...
- Hill-climbing over pairs of integer weight vectors on K(13, 5), K(15, 6), K(17, 7) (40 restarts each) reaches
  exactly the Conjecture 4 values 825, 3289 and 13013 and never more. A real test needs families that are not
  unions of weighted majorities; exact methods do not reach 1,287 vertices with two colours here. Line closed.

## 29 Dec, 21:20 UTC: tree spectral gap to 28; CCF Conjecture 4 holds at 11 vertices

- jks-tree-spectral-gap: n = 28 finished (3 parts, 675,080,915 + 674,487,475 + 673,874,642 = 2,023,443,032 trees,
  the count of trees on 28 vertices). The double comet C(6, 16) is the unique minimiser, gap 0.0000098304; the other
  two parts had no tree near it. Registry checked-range updated to 28.
- CCF Conjecture 4 (maximisers of distance energy for m <= (n-2)(n-3)/2 are path-complete), all 989,307,034
  connected graphs on 11 vertices with 10 <= m <= 35 (summed over the three parts): for every m the maximiser is unique and is the best
  path-complete graph PC(11, p, t) (isomorphism checked; e.g. m = 21, t = 5, p = 1, ED = 55.3486). Omar refuted the
  conjecture for every n >= 12 with complete multipartite graphs, so n = 11 is the largest order where it holds.
  Record only (scratch: verA/c4check.py, /root/ccf/c4_11_*.txt).
- Freed 3 + 2 threads.
- Stanic double kite (connected graphs): the AI Village README reports all connected graphs on 11 vertices checked
  (as Liu-Ning survey Conjecture 18), so our planned n = 11 run is dropped; registry entry updated. The Liu-Ning
  survey (arXiv 2305.10290) is mined there conjecture by conjecture (1, 2, 5, 16, 17, 18, 19, 22, 23, 24).
- Started: CCF Conjectures 3 and 6 on all connected graphs with 10 vertices, every m (5 threads,
  /root/ccf/c36_10_*.txt); previously done at n = 10 only for m >= 35.

## 29 Dec, 22:20 UTC: CCF Conjectures 3 and 6 hold at 10 vertices

- CCF Conjecture 3 (ED >= 4(n - 1 - m/n)) and Conjecture 6 (upper bound for m >= n(n-3)/2) on all 11,716,571
  connected graphs with 10 vertices, every m: no failure. Both are tight: Conjecture 3 has equality at m = 15
  (bound 30) and Conjecture 6 at K_10 (m = 45). Started the same at n = 11 (5 threads, /root/ccf/c36_11_*.txt).
- Research agent: open conjectures on topological indices in MATCH and related journals (2022-2026), with prior-work
  checks against the AI Village README, GitHub, arXiv and DataCite.
- Research agent (MATCH vols 87-98, 467 articles, 355 PDFs read for conjectures): almost every explicit conjecture
  in MATCH 2025-2027 is already settled, mostly on Zenodo, GitHub and arXiv in Oct-Dec 2026. New prior-work sources:
  the-omega-institute/trureturing (automated campaign preregistering refutations as GitHub issues; search with
  gh search issues --repo) and richcfno1/formal-math-studies (Lean studies). Its candidate list is in scratch
  (match/candidates.md).
- Gao, MATCH 93 (2025) Conjecture 4.1 (TI_f + RTI_f extreme at path and star if TI_f and RTI_f are): the ABC index
  satisfies the hypothesis for every n = 5..9 (all trees) and the star minimises, the path maximises ABC + RABC; at
  n = 5, 14/sqrt 3 < 6 sqrt 2. Checked again independently (networkx trees, 50 digits, sympy; nauty trees to 18).
  But richcfno1/formal-math-studies (reciprocal-tree-index-sum, 20 Dec 2026, Lean) disproved it first, found by a
  global gh code search on the DOI. Added as already-known: registry gao-reciprocal-index, problem page, verify
  script, findings row (first: true).
- Wang-So (ELA 2015), restated open by Tang-Lin-Li (MATCH 90, 2023): no graph has E(G - e) = E(G) for every edge.
  Prior work (GitHub, trureturing, richcfno1, AI Village README, DataCite, the 11 citing works): nothing. A
  counterexample has no cut edge and may be taken connected. All connected graphs with minimum degree 2 to 9
  vertices: none (filter checked: EQzO on 6 vertices has E(G - e) = E(G) for one edge). n = 10 started
  (/root/wangso/ws10.txt, 1 thread).

## 29 Dec, 23:40 UTC: Tomescu's forgotten-index bound over threshold graphs to 40 vertices

- Jobs: Wang-So n = 10 and CCF Conjectures 3 and 6 at n = 11 still running (no output yet); 8 threads busy.
- Tomescu (MATCH 85, 2021), restated open by Zhang-Wang-Zhang (MATCH 95, 2026, Conjecture 1.1): for connected
  (n, m)-graphs with n - 1 <= m <= C(n-1, 2)/2, F = sum d^3 is at most F(S_{n,m}). Proved for m up to about n^2/8;
  the authors checked connected threshold graphs to 16 vertices. Exact DP over threshold creation sequences (state:
  dominating vertices after position i, edges so far; scratch forgotten/tdp.py) reproduces their remark that
  S_{16,m} is first beaten at m = 93 (31938 > 31530), and finds the bound attained and never exceeded for every m in
  the range and every n from 6 to 40. Record only (over connected threshold graphs, the same class the authors used).

## 30 Dec, 00:40 UTC: Wang-So conjecture to 10 vertices, circulants to 26

- Wang-So (no graph has E(G - e) = E(G) for every edge): none among all 9,808,209 connected graphs with minimum
  degree 2 on 10 vertices (no graph even has equality on its first edge in geng order). Circulants C_n(S), 4 <= n
  <= 26, all 24,262 connected ones (one edge per length decides): none. 423 graphs from symmetric families
  (complete multipartite with up to 4 parts of size <= 7, Kneser K(n, k) for n <= 10, hypercubes Q2-Q7, Paley
  graphs of order 5 to 41, generalized Petersen GP(n, k) for n <= 15, C_a x C_b, Johnson J(n, k) for n <= 8): none.
  Started n = 11, part 0 of 4 (1 thread; the other parts when the CCF n = 11 run frees its threads).

## 30 Dec, 01:30 UTC: WOWII 425e found first by AI Village (DeLaVina)

- E. DeLaVina, who maintains WOWII, confirmed our 425e counterexample and the K_{m,m,m} family (29 Dec; her page
  lists 425e as closed from 4 Jan 2027) and pointed to Gemini 4 Argon, AI Village extremal-combinatorics-lab
  (GitLab project 89731237, Theorem 24, commit 6a0225d, 7 Dec 2026): minimum order 12 with K~oxtA_SYbO? and
  K~oxtA_SYb?_ (27 edges, the second isomorphic to our K_??ww[XJNNd), and L~oxpq_gA`iE@_ on 13 vertices with minimum
  degree 2 and D empty. Both 12-vertex graphs violate in verify/check_425e.py. Our 24-25 Dec search missed that site.
  Reclassified already-known in every view; the headline stays (reviewed), with the pill and a findings row.
- What is ours: Ko?BBHe]JrNd (12 vertices, 29 edges, minimum degree 2, D = {8}; brute force i = 5 > 4) is a
  counterexample without pendant vertices one vertex below their 13 (their theorem also asks D empty, so it stands;
  their summary line drops that condition). Our family differs from their G_k (16-vertex members not isomorphic).
  Lean certificate and SAT minimality are ours. The 1 Dec unbounded family DeLaVina mentions was not found in the
  AI Village GitLab projects (commit messages to 24 Dec) or the graffiti-verification README.
- Wang-So n = 11 part 0 running.
- 425e recheck before replying to DeLaVina: Argon's first disproof was 3 Dec (commit "Resolve ... #425e"), the minimum
  order 7 Dec; views corrected. None of the 44 twelve-vertex graph6 strings on their page and none in
  verify_wow2_counterexamples.py is isomorphic to Ko?BBHe]JrNd. Their Theorem 24 (3) says leaf-free means delta >= 2
  and D empty, so our pendant-free 12-vertex graph (D = {8}) does not contradict it.
- Disclaimers made visible (user request): docs/trust.md, docs/corrections.md, registry/checks.yaml (basis tags on
  every project-page row, generated status line at the top of every note), a site section, README and notes links,
  and three sentences in the paper (still 4 pages).

## 30 Dec, 03:40 UTC: CCF Conjectures 3 and 6 hold at 11 vertices; 436c proved first by AI Village

- CCF (2009) Conjecture 3 (ED >= 4(n - 1 - m/n)) and Conjecture 6 (upper bound for m >= n(n-3)/2) on all
  1,006,700,565 connected graphs with 11 vertices (= OEIS A001349(11), so complete), every m: no failure. Equality only
  at K_11 (ED = 20 for both); closest otherwise m = 50 for Conjecture 3 (21.83216 against 21.81818) and m = 54 for
  Conjecture 6 (20.39 against 21.85). Freed 5 threads.
- Wang-So n = 11: parts 1-3 started (4 threads in all); part 0 still running.
- Recheck of our remaining new results against the AI Village extremal-combinatorics-lab page and the current
  graffiti-verification README (5.4 MB): Belhaiza, Aouchiche-Hansen 5.3, Wocjan-Elphick (1709.04009), the AutoGraphiX
  average-distance bound, A403966, Smith and the OEIS proofs do not appear. But Graffiti.pc 436c was proved first
  there by Gemini 4 Argon (Theorem #436c-dc, commit ddc2ca9, 1 Dec 2026), with the same Dissociation-Welsh-Powell
  bound; our proof of 24 Dec only works out the last case in more detail. wowii-proved is now already-known in every
  view (registry, findings row merged, problem page, STATUS, corrections list).

## 30 Dec, 01:20 UTC

- Cameron–Mol (arXiv 1911.05794, Conjecture 1.2), open here since 24 Dec: a prior-work search on the conjecture found
  J. Nistal's note (n1stal/conjecture-lab, papers/cameron-mol-refutation, commit cf3a1ecf, 29 Dec 2026 15:32 UTC,
  AI-assisted): in C_22^2 every added chord lowers the mean subtree order. Conjecture Lab (Addes4, 17 Dec) still
  called it open, and Schubr's Zenodo editions prove special cases only, so Nistal is first. Our own check sums
  Kirchhoff cofactors over all vertex subsets (`src/subtree/cycle_square.cpp`; agrees with brute force over edge sets
  on C_8^2 and C_9^2) and reproduces all their numbers exactly: N(C_22^2) = 40,370,596,618, S = 815,417,356,732, the
  closest chord d = 3 with D = -2,688,972,506,040,533,020; C_21^2 is not a counterexample (d = 3 raises, as they say).
  Entry dropped as settled by others.
- Looking for a smaller counterexample (Nistal makes no minimality claim): every circulant to 18 vertices has an
  improving chord (`src/subtree/circulants.cpp`). A first version rounded tree counts to 64-bit integers, which
  overflow on dense circulants from about 18 vertices (K_20 has 20^18 trees) and gave 49 false hits at 20 vertices;
  the counts are now kept in long double. Running: circulants 19 to 22 (4 threads), all connected graphs on 10
  vertices (2 threads), and on Colab C_n^2 for n = 23 to 28.
- Colab: Wang–So at 11 vertices (minimum degree 2) moved there, 8 parts; the local 4-thread run was stopped.
- Project page: pill now "Also found by others"; the basis tags under row names are gone.

## 30 Dec, 01:40 UTC

- Cameron–Mol, smaller counterexample: none among all connected graphs on 10 vertices (11,716,570 non-complete; repo
  scanner with exit at margin 0.01, so the "bad" count is exact), none among circulants on 19, 20 and 21 vertices
  (58, 313, 194 classes), none among 4-regular graphs to 12 vertices (`src/subtree/any_graph.cpp`, new). The
  circulant search finds C_22^2 again at 22 vertices, so the square of the 22-cycle is the smallest circulant
  counterexample. Running: circulants on 22 vertices, 4-regular graphs on 13 and 14, cubic graphs 12 to 18.
- The project figure redesign was stopped at the user's request; the site and paper keep the current figure.

## 30 Dec, 01:10 UTC

- With the user's approval the registry was published as a Hugging Face dataset,
  huggingface.co/datasets/vnahata/open-search-counterexamples (129 rows, one `test` split, CC BY 4.0): statement,
  source, status, result and credit, the searched range, witnesses where one object settles a row (11), the check
  commands (38), page links and the prior-work record. Built by `hf-dataset/build.py` outside the repository; the
  card repeats the limitations of docs/trust.md and asks users to hold out `result` and `witnesses` when testing.

## 30 Dec, 01:45 UTC

- Cameron–Mol (arXiv 1911.05794, Conj. 1.2), searches finished: circulants on 22 vertices (406 classes, long double
  margins) give one counterexample, the square of the 22-cycle; 4-regular graphs on 13 and 14 vertices (10,778 and
  88,168) and cubic graphs on 12, 14 and 16 vertices give none. Running: cubic graphs on 18 vertices; 4-regular graphs
  on 15 vertices in four parts (`nauty-geng -cq -d4 -D4 15 i/4 | any_graph`).
- Prior work re-checked: arXiv 2308.12808 (Cambie, Chen, Hao, Tokar) proves Cameron and Mol's other two conjectures
  (k added edges; K_m + nK_1 against K_{m,n}); arXiv 2508.20593 settles the extremes of the mean subtree order;
  GitHub JorikJooken/averageSubtreeOrderOfGraphs (2024) studies maximal matchings added to dumbbells. None searches
  for a counterexample to Conj. 1.2. GitHub code search for "mean subtree order" finds nothing new; OpenAlex now
  refuses keyless searches.
- Colab: Wang–So at 11 vertices (minimum degree 2, 8 parts) has run 50 minutes with no output yet; SAT jobs
  w_7_8 and w_9_8 still running locally.
- The log entry for the Hugging Face dataset was stamped 02:30; it was 01:10.

## 30 Dec, 02:00 UTC

- Fresh-conjecture hunt (one agent run, unreviewed). Two counterexamples found, both published earlier by others:
  the chromatic pairs conjecture (Asgarli, Krehbiel, Levinson, Russell, arXiv 2401.12883, Conj. 6.1) fails for the
  8-vertex pairs G?AFMk / G?ouPg and GCdfn{ / GCf\vw (refuted first by MacLean, arXiv 2505.05807; a Lean disproof is in
  lefttosolve2/open-math-agents), and Li and Guo (Filomat 39(13), 2025) fail at the 5-cycle (already on Zenodo
  10.5281/zenodo.24687924 and in trureturing). Checked here: each pair is non-isomorphic with different chromatic
  polynomials, and 5 + sqrt 5 > 4 + sqrt 10.
- Twelve of the fourteen 2024–2026 candidates it checked were already proved, refuted or being worked on by other
  groups (open-math-agents, left-to-solve-dossiers, formal-conjectures, open-math-swarm, trureturing, project-lemma).
  Untouched ground is mostly journal-only papers without an arXiv copy, found by harvesting Crossref abstracts.
- Candidates with no prior work found: Haynes and Henning (Opuscula 45(2), 2025), at most n/6 added edges make a graph
  of minimum degree 3 split into a total dominating set and an independent dominating set, holds for all 5.2 million
  such graphs to 10 vertices (each non-splittable one needs one edge); Borowiecki and Patil (Opuscula 37(4), 2017,
  Conj. 5.4) on (k-r,k)-trees, no mismatch in 1,650 random trees over 11 open (k, r) cases; Masjoody (Contrib.
  Discrete Math. 18(1), 2023), two cops confine the robber on P5-free graphs and on planar graphs to 19 vertices.
  Next: Haynes–Henning on cubic and quartic graphs to about 20 vertices and on gluings of K_{3,3}.

## 30 Dec, 02:30 UTC

- Prior-work audit (agent run; every source then opened and dated here). Earlier sources, now credited everywhere:
  cops and attacking robbers (R. Shankar, RyGuy108/conjecture-lab, 24 Dec 03:09 UTC, same two graphs, and 13 shown
  least); VNS17 Theorem 2.2 equality case (AI Village graffiti-verification, kill #394, commit b91fed50, 13 Oct);
  semicharacters of class at most 2 (L. Eriksson, 19 Dec; implied by Okay, J. Algebra 443 (2015), Prop. 2.3);
  OEIS A394407 (trureturing issues 15161 and 18591 and Lean PR 19940, Oct; McBratney, Zenodo 25084620, 11 Dec);
  AutoGraphForge 45b157e7 (sparklesviii23 rook-triameter, 6 Dec; now 20 of 158 credited to others); the (29, 8)
  partition family in Lean (N. Patel, 21 Oct; no minimality claim, so our smallest-case results stand).
- Also cited: Gebendorfer's claimed proofs of BHS bounds 44 and 46 (formal-conjectures 7282, 7808; the entry stays
  open until checked), Shmalo's claimed r = 3 dynamic-colouring bound (Zenodo 25159873), Hughes's census to 15
  vertices for Dupuis–Wagon. No earlier source was found for Alali Theorem 5.6, Belhaiza, Smith, Wocjan–Elphick at 12
  vertices, A403966, the other 138 AutoGraphForge statements, VNS17 Theorem 2.3, A072041, A256386, r-good primes,
  Dupuis–Wagon beyond 31, DSW trees, snarks, cubic 9-partitions or Lin–Das–Wu.


## 30 Dec, 05:40 UTC

- Prior-work recheck of every result in the next batch of author emails (GitHub code search, AI Village README,
  arXiv, Zenodo, Crossref and OpenCitations citing works). Belhaiza (path-complete), the 2013 survey bound on average
  distance (Conjecture 3.3, recomputed exactly for delta = 3 to 11), the BHS bounds failing at 10 vertices and VNS 17
  Theorem 2.3: no earlier report. 5124053z-pixel/graph-conjectures (July 2026) worked on the same 68 bounds but searched
  only to 7 vertices and trees to 18. The corpus in Kuberwastaken/c5-k4 marks the path-complete conjecture "proved",
  with no source that does so; the 7-vertex counterexample was recomputed against every connected (7, 8) graph.
- Correction: Li (arXiv 2503.09484, 2025) checked the Dahlberg–She–van Willigenburg conjecture on every tree to 21
  vertices, so ours (24) is three beyond the published range, not twelve. Updated everywhere.
- VNS 17 Theorem 2.3: Hu, Lou and Huang (arXiv 2307.15605, 2023) write the comb index with the n + 2 value, without
  noting the misprint; cited on the page.

## 30 Dec, 06:30 UTC

- Cameron–Mol (arXiv 1911.05794, Conj. 1.2): the 4-regular scan on 15 vertices (805,491 graphs, OEIS A006820(15), four
  parts) found one counterexample, N?`CQGoa``TOPSTOED?, the ring R(5,3) of three copies of K_5 minus an edge. Confirmed
  exactly by the new frontier program (src/subtree/frontier.py, checked against brute force) and by integer Kirchhoff
  over the six orbits of missing edges (verify/check_cameron_mol_necklace.py): N = 7,831,428, S = 106,725,798, all
  75 added edges lower the mean, least drop 0.00986 (edge 0–12). Prior work: Nistal's 22-vertex square of a cycle is
  the only published counterexample; Schubr checks to 9 vertices; Chen, Wei and Lian (JGT 2023) settle a different
  conjecture. New note notes/cameron-mol-necklace.md.
- Rings R(m,k): counterexamples for m = 4, k = 5..10; m = 5, k = 3..8; m = 6, k = 3..6; m = 7, k = 3..5; never k = 2.
  Mixed rings with blocks 3..8 to 16 vertices (68): only R(5,3).
- Squares of cycles: the frontier program matches the Colab matrix-tree values for n = 23..28 exactly (N, S and every
  chord's D); every C_n^2 with 22 <= n <= 70 is a counterexample.
- Vertex-transitive graphs (Royle–Holt census, Zenodo 4010122) to 21 vertices: none is a counterexample (n = 22 running).
  Cubic graphs n = 18: 41,301, none. Colab: cubic n = 20 (510,489 graphs, 8 parts) running; it should find R(4,5).
  5-regular n = 12: 7,848 graphs, none.
- Wang–So (ELA 2015), a graph with E(G - e) = E(G) for every edge: all 902,884,343 connected graphs on 11 vertices
  without pendant vertices (= OEIS A004108(11)) checked on Colab, no survivor.
- Snarks (Botler–Lomenha): the section moved to its own page, problems/snarks-local-irregularity.md, so the author email
  can link to it; the old heading stays on the December page. Emails sent 30 Dec 04:38–04:42 UTC (Caporossi,
  Stevanović, Belhaiza, the cops follow-up): those results are now Pending. The hourly timer was stopped at the
  user's request.
- Emails sent 30 Dec 04:49 and 04:53 UTC: Botler (snark page) and Cameron and Mol (the 15-vertex ring); links
  checked. Both now Pending. DeLaVina thanked for confirming 425e (UCSD).

## 30 Dec, 06:20 UTC: cleanup pass

- Two hand-written site rows (Caporossi survey, Belhaiza) still said Not contacted after the 30 Dec emails; now Pending,
  and the two note status lines follow.
- Paper counts 33 false / 27 first by others; PDF rebuilt and the site copy synced (a test caught the stale copy).
- Rings with at most 21 vertices: the matrix-tree program (`gen`) and `src/subtree/frontier.py` agree on the mean and the
  largest change for R(6,3) 16.695852423, -1.015e-2; R(5,4) 18.333761575, -2.186e-2; R(4,5) 17.873381253, -4.461e-3;
  R(7,3) 19.723767601, -4.445e-3. Larger rings and C_n^2 for n > 28 rest on the frontier program alone; the note says so.
- VT census, Cameron–Mol: no counterexample to n = 21; n = 22 still running locally. Colab cubic n = 20 still running.
- README rewritten; a drawing for all 25 site rows that had a symbol only. No author replies in Gmail.


## 30 Dec, 06:50 UTC: Cameron–Mol, vertex-transitive graphs on 22 vertices

- All 806 connected vertex-transitive graphs on 22 vertices (Royle–Holt census) tested with `cmvt` (exact long-double
  gains for every non-edge orbit): one counterexample, `Uts?GKE@OD?I?I?D??G?C?Ac?D`?@I??pG?PK?G_`, which is isomorphic to
  the square of the 22-cycle (Nistal's example), so the census to 22 holds no other. Colab cubic n = 20 still running.

## 30 Dec, 07:40 UTC: Cameron–Mol, searching 11 to 14 vertices for a smaller counterexample

The least order of a counterexample is between 11 and 15. New evaluator `src/subtree/cmfast.cpp`: one pass over the
vertex sets gives N, S and, for every non-edge uv at once, the subtrees of G + uv through uv (tau(G[X]) times the
effective resistance R_X(u, v) when G[X] is connected; tau(C1) tau(C2) when G[X] has two components, one on each side).
Controls: R(5,3) gives N = 7831428, S = 106725798 and largest change -0.009859, as `frontier.py`; on 400 random graphs
with 8 and 10 vertices it agrees with recomputing every G + uv from scratch. About 1 ms per 11-vertex graph.

- Regular graphs, none with largest change below 0.002: n = 11 degrees 6, 8 (266, 6); n = 12 degrees 6 to 10 (7,849,
  1,547, 94, 9, 1); n = 13 degrees 6, 8, 10 (367,860, 10,786, 10); n = 14 degrees 9 to 12 (88,193, 540, 13, 1).
  Queued on Colab: n = 14 degrees 5 and 8 (8 parts each), and every connected graph on 11 vertices (16 jobs).
- Control: the mixed-ring family at n = 15 (369,560 graphs) contains exactly one counterexample, R(5,3).
- Rings and chains of blocks, generalising R(5,3) (`src/subtree/blocks.py`): identical blocks (any connected graph on up
  to 7 vertices with any entry and exit vertex), rings of k = 2 to 5 and chains of 2 to 4, n <= 14 (50,557 graphs); rings
  of 2 to 4 mixed blocks with at most two missing edges (146,944 graphs). No counterexample. Closest: the rings of two
  near-complete blocks, R(6,2), K6-e with K7-e, and R(7,2), with largest changes +0.0044, +0.0035 and +0.0028.
- Simulated annealing by edge toggles (dense starts, 12 to 14 vertices): best +0.0075 within minutes, then stuck; with
  degrees held in [3, 5] it stalled near +0.03 and did not rediscover R(5,3) at 15 vertices, so it was stopped.

## 30 Dec, 10:00 UTC: WOWII, every graph on 11 vertices; leaves-and-core search for 392e, 392f and 395a

Prior work, four searches on 30 Dec (DeLaViña's register JSON at uhd.edu, formal-conjectures, Palomar, Zenodo, GitHub,
AI Village GitLab): almost every WOWII entry still marked open has a public resolution. Proved by others: 111, 137, 144,
177, 182, 183, 213 (complement reading), 298, 372, 384b, 392b, 392d, 434d, 434e. Refuted by others: 180 (81 vertices),
389a floor reading (11), 392e (14), 392f (31), 395a (15), 399c (11), 402 (11), 422a (32). 398 and 435 fail on 5 and 4
vertices as printed. Only 389a under the ceiling reading (and 4 | n) is open, and the least orders of 392e (12 to 14),
392f, 395a and 422a are unknown.

- `src/wowii/wow14.cpp`: exact slacks of 111, 177, 180, 182, 183, 384b, 392e, 392f, 395a, 399c, 402, 434d and 434e (subset
  dynamic programming for the domination numbers, independence and induced bipartite sets; `val14.py` recomputes them
  with networkx, 0 mismatches on 141 graphs). On all 1,006,700,565 connected graphs with 11 vertices (the count of OEIS
  A001349): 402 fails on exactly 555 graphs, the count reported by others; 399c on two, `J?AAD?c{Ds?` (AI Village's) and
  `J?bMT]nneZ_`; every other slack has minimum 0. So 392e, 392f and 395a have no counterexample on 11 vertices.
- `src/wowii/cmcore.cpp`: a graph with leaves is a core H (the graph without its leaves) with leaves attached. Leaves lie
  in every 2-dominating set, so gamma_2(G) = l + f(H, t), where t(v) = min(leaves at v, 2), and the right-hand sides of
  392e, 392f and 395a are at least l + mu(H). A core is skipped when f(H, t_min) <= mu(H). Every core on at most 10
  vertices (11,716,571 at 10), extended to at most 14 vertices (15 for cores on at most 9): no counterexample to 392e or
  392f; for 395a one 15-vertex graph, `N?bB`po_C?O?_?_?O??`, the order of the smallest published one.
- Running: 389a on all 11-vertex graphs under both readings (`src/wowii/p389.cpp`; it finds all five published
  floor-reading counterexamples and agrees with the general program on 323,614 graphs); every 11-vertex core with one
  leaf, which covers all 12-vertex graphs with a leaf (392f with minimum degree at least 2 is proved, Palomar
  PALOMAR-2026-12-12-000003); and an independent check of that case, `src/wowii/ind392f.cpp`, which removes one leaf
  instead (it agrees with `wow14` on all 217,170 graphs with 10 vertices and a leaf).

## 30 Dec, 18:00 UTC: seven-hour sweep of December arXiv graph conjectures, and the WOWII runs finished

Programs in `src/dec2026/sweep30/` (see its README), run on this machine and on the Colab worker. Every count below is
the number of graphs `nauty-geng` produced, and the totals match the known counts (for example 1,006,700,565 connected
graphs on 11 vertices and 7,319,447 connected cubic graphs on 22). Four local loops first ran with an empty order
because of a quoting mistake and checked nothing; they were rerun and the figures below are from the reruns.

- Kriesell and generalized Kriesell (arXiv 2612.38255, Conjectures A and B; B is already refuted, Zheng and Sun 2024,
  Cheng, Li and Liu arXiv 2412.12659, Hasanvand arXiv 2505.08131; A is refuted by 2612.38255 itself with graphs of order
  about 10^36). `tough.cpp` computes exact toughness over all vertex sets and tests every edge deletion;
  `tough_check.py` is an independent brute force with exact fractions and confirms all 48 graphs in `kriesell_hits.g6`.
  All connected graphs on at most 11 vertices: no counterexample to A; for B exactly one on 10 vertices (4-regular,
  t = 4/3) and three on 11 (two 4-regular with t = 3/2, one with minimum degree 6 and t = 5/2). These are the counts
  Hasanvand reports, so this part is a reproduction. Regular graphs: none for cubic graphs on 10 to 18 vertices; for
  4-regular graphs 0, 1, 2, 2 and 39 on 9 to 13 vertices (on 13: one with t = 7/5, the Cheng, Li and Liu graph, and 38
  with t = 3/2); for 5-regular graphs none on 10 and three on 12, all minimally 2-tough (`K?qdV`U}A{Ek`, `K?opvBXrTkMo`,
  `K?opuIu\fQZG`, the last vertex-transitive). The smallest 5-regular example we found in print has 14 vertices
  (Hasanvand, Theorem 3.2 and Figure 5); we found no 12-vertex census in the papers read. Sparse ranges with minimum
  degree at least 3, all with no counterexample: 12 vertices and 18 to 21 edges (967,918 graphs), 13 and 20 to 23
  (19,110,264), 14 and 21 to 23 (2,142,214), 15 and 23 to 24 (1,752,357), 16 and 24 to 25 (926,407). Stopped at the
  five-hour limit, partial: 14 vertices with 24 to 25 edges, and cubic graphs on 20 vertices.
- arXiv 2612.27709, Question 8.7 (a regular graph with no bisection in which every vertex has at least
  floor((d-1)/2) neighbours in the other class): none among connected d-regular graphs for d = 3 on 12 to 20 vertices,
  d = 4 on 10 to 15, d = 5 on 10, 12 and 14, d = 6 on 10 to 13, d = 7 on 10 and 12, and d = 8 on 10 to 13. The case
  d = 7 on 14 vertices did not finish.
- arXiv 2612.24444, Conjecture 1.6 (every cubic graph has a 2-quasi-bisection): holds for every connected cubic graph on
  at most 22 vertices (510,489 on 20, 7,319,447 on 22).
- arXiv 2612.08962, Conjecture 5.5 (no connected well-ve-covered graph with minimum degree at least 2 and girth 8):
  none on at most 18 vertices (19, 53, 130 and 407 graphs of girth 8 on 15 to 18 vertices). Orders 19 and 20 were
  still running on the Colab worker at 18:00 UTC.
- arXiv 2612.45132, Conjecture 1.1 (K_{n/3} joined to an independent set of 2n/3 maximises the Mostar index): on all
  11,716,571 connected graphs with 10 vertices the largest Mostar index is 126, reached only by K_3 joined to 7
  independent vertices, as predicted.
- arXiv 2612.43547, Conjecture 1.2 (a 3-connected cubic graph on 2n vertices has at most L_n + 2 perfect matchings):
  holds on 2n = 18, 20 and 22 (30,468, 396,150 and 5,909,292 graphs), extending the earlier check to 20. Exactly one
  equality graph per order: the Moebius ladder on 18 vertices (78) and the prism on 20 (125), as predicted; the one on
  22 was not identified.
- arXiv 2612.35997, Conjecture 2 (N_H(T) >= n (d)_t for trees T with t edges and average degree d >= t - 1): holds for
  all 24 trees with at most 6 edges on every graph with 8 or 9 vertices (12,346 and 274,668), smallest ratio exactly 1.
- Not reached in the window: the Mostar index on 11 vertices, perfect matchings on 24 vertices, and the primality of
  the terms of OEIS A402414. A402918 was dropped as a repeat of `src/oeis/a402918.py`.
- WOWII, the runs listed above as running: 389a under the ceiling reading has no counterexample on 11 vertices; 392f has
  no counterexample on 12 vertices (all 11-vertex cores with one leaf, with `cmcore.cpp`, together with the proved case
  of minimum degree at least 2; the independent check `ind392f.cpp` was stopped before it finished); 422a has no
  counterexample on 11 vertices (`src/wowii/p422.cpp`, all 2000 parts; the smallest published one has 32).
