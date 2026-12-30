# Status (29 Dec 2026)

The counterexample table below was written on 25 December and corrected on 28 December; the sections further down
are dated. RESULTS.md and `registry/conjectures.yaml` are the current record and take precedence.


## Prior-work recheck, 28 December 2026

Every registry entry was searched again, now also on hexagonmath.org, the Palomar registry, lean4human,
open-math-agents and 1337isnot1337/solved-conjectures. Changes:
- Found first by others: Jia–Song (Gebendorfer, Martin Venti) and the median Conjecture 6.4 (Hu), both now marked
  refuted first by others; Graffiti.pc 318, 343, 397c, 412b, 412d, 418b proved before us (343, 397c, 412b found 29 Dec). Ireland found the smallest unimodality
  counterexamples a day after us.
- Settled by others and dropped: Strong Target Conjecture (Lundberg, disproved), Jünger–Reinelt–Pulleyblank
  (disproved for s >= 53868), Seymour's second neighbourhood conjecture (proved), Davila's Conjecture 24, Faught–
  Kempton–Knudson and Liu–Sun–Das, Kashima, Alanazi–Saikia 7.1/7.2 (claimed), Wang–Wu Question 4.2, Lužar–Soták
  (claimed, Lean), minimally tough chordal graphs, both Barrett–Evans–Hall–Kempton conjectures, Balister–Győri–Schelp
  (claimed), Sarmah–Kalita 6.12, Alghafri–Dossou-Olory Conjecture 1, Smith's 4.16 and 4.17 (claimed).
- Partly settled, still open: perfect restricted bases (Q6, Q11 answered), square energy (only 9.5 open), the
  survivors report (Fajtlowicz's E >= 2(n - alpha) proved), the theta-sum S(p) > 0 (the larger bounds open), WOWII 84,
  total colouring and rainbow diamonds at Delta = 6, multiplicative Merino–Welsh with few degree-2 vertices, and
  e-positivity of caterpillars.

## Theorem 5.8 of Alali et al., Lorentzian ratios, Merino–Welsh, 30 December 2026

- Theorem 5.8 of Alali, Rani, Mir and Nisar (λ₂/λ₁ → 1 for uniform caterpillars) is false, with a hand proof:
  λ₂/λ₁ < 95/98 for every P_m ∘ K̄_ℓ with m ≥ 5, ℓ ≥ 1 (section 6 of `notes/caterpillar-brouwer.md`,
  `verify/recheck_caterpillar_58.py`, section 7 of `verify/check_dl_brouwer.py`). The proof was read line by line and
  its identities rechecked symbolically; the proof of Theorem 5.8 in the paper was read in the published PDF. Nothing
  earlier found (Zhang v4, Barlas v3, Eriksson and Kolumum Raja treat other theorems). Authors not yet written to.
- Tang–Wang Conjecture 1.6: through the Euclidean form of Proposition 4.3, 1,230 seeded L-BFGS-B restarts for s ≤ 10
  (`src/lorentzian/euclidean_table.py` and its log) reach F_s = 1 to within rounding, never more. The map back to a
  Lorentzian matrix was checked on random points.
- Multiplicative Merino–Welsh: the fourth part of the 8-vertex run (7,048,530 multigraphs) finished, so 8 vertices with
  at most 4 extra edges is complete (35,101,299, least ratio 1.6875); and 2,807 unicyclic-based 8-vertex multigraphs
  outside Chen's theorem with 5 or 6 extra edges hold, least ratio 4/3 (`src/merinowelsh/unicyclic8.py`).
- Prior work found: Garman's Lean work on Lew's Conjecture 1.5; others' work on 2202.05897, 1712.08666, A245211 and
  A245212.

## A topological index plus its reciprocal, 29 December 2026

Gao's Conjecture 4.1 (MATCH 93, 2025) says that if the path and star are the extreme trees for TI_f and, reversed,
for its reciprocal RTI_f, they are also extreme for TI_f + RTI_f. The ABC index satisfies the hypothesis for
5 <= n <= 9 and reverses the conclusion (`problems/gao-reciprocal-index.md`). Already known: richcfno1
(formal-math-studies, 20 Dec 2026) refuted it first with a weight of their own.

## Distance energy, 29 December 2026

Conjecture 5 of Caporossi, Chasset and Furtula (GERAD G-2009-64), an upper bound on distance energy for dense graphs,
is false at every order from 5 to 10 (`notes/ccf-distance-energy.md`): F_9 has 28.67 > 360/13. Exhaustive in the
range to 10 vertices; the failures sit at the lowest edge counts, and the family satisfies the bound from n = 11.
First marked new; on 29 Dec we found that Omar (GitHub omar7550/ml-optimization-frontiers, 7 Dec 2026) had refuted
it first with the same graphs, so it is now already-known; our search of all graphs to 11 vertices is the addition.

## Randić index times algebraic connectivity, 29 December 2026

Conjecture 4 of VNS 19 (Aouchiche, Hansen and Zheng, MATCH 2007), that R * a is least for a balanced double comet
from n = 10, is false (`notes/vns19-randic-algebraic-connectivity.md`): at n = 37 DC(8, 7) beats every balanced
double comet and the path, exactly; also n = 48, 55. For 10 <= n <= 13 the path beats every balanced double comet.
First marked new (none of the 23 citing works, the 2013 survey or Gebendorfer's audit treats it); later on 29 Dec
we found that the AI Village project (graffiti-verification README, section 7js, 9 Sep 2026) had refuted it first
with the same double comets, so it is already-known; our tree search to 29 vertices is the addition. In the same
sweep the Table 9 bound q1 * pi <= 2n - 2 fails first at n = 10; Zixuan He (Zenodo 25039169) refuted it first.
Both came from a candidate-search agent over the AGX papers and were rechecked here.
Also: VNS 17 Theorem 2.2 (alpha + lambda1) has a wrong equality clause for every n = 3k + 2, two complete split
graphs attaining the bound (`problems/vns17-theorems.md`).

## Minimum algebraic connectivity, 29 December 2026

Conjecture 1.1 of Belhaiza, de Abreu, Hansen and Oliveira (2005), that the graphs of least algebraic connectivity for
given n and m are all path-complete, is false (`notes/belhaiza-algebraic-connectivity.md`): at n = 7, m = 8 two
triangles through a middle vertex have 2 - sqrt 3 < 0.2765. Up to 10 vertices: 10 failing pairs, 5 ties. Marked
smallest-known, since Shao-Guo-Shan (2008) and Li-Guo-Shiu (2010) imply the m = n + 1, n >= 9 case without saying so.
Found by a candidate-search agent from the AGX literature, then rechecked here (exact and exhaustive).

## AutoGraphiX survey, 29 December 2026

Two new refutations of statements printed as open in GERAD G-2013-12 (`notes/autographix-survey.md`):
Conjecture 3.3 on average distance and minimum degree fails for every delta >= 6 (two K_{delta+1} joined by an edge;
25/13 > 171/91 at delta = 6), and Table 8's odd-n bounds on r/rho (12/7 > 8/5 at n = 9, infinite family) and on
r - Ra, r/Ra (every odd n >= 5) fail. Later on 29 Dec we found that the AI Village project
(gitlab.com/ai-village-agents/village/graffiti-verification, 15-16 Sep 2026) had refuted the three Table 8 rows first,
as thesis Conjectures A.355, A.361 and A.363, with the same graphs; they are now already-known. Conjecture 3.3 stays
new. Already known: the Hansen-Lucas bound
q1 - chi <= (3n-8)/2 (He, Jin and Zhang 2013). Small exceptions only: pi - Ra <= 1 - sqrt(n-1) for 4 <= n <= 8.

## Counterexamples
| Problem | Result | Novelty | Evidence |
|---|---|---|---|
| WOWII 425e | FALSE: smallest counterexample has 12 vertices (computer-assisted), and an infinite family on which the excess is unbounded | found first by Gemini 4 Argon (AI Village, 7 Dec 2026); confirmed by DeLaVina, 29 Dec | [note and proof](../../problems/wowii-425e.md), `verify/check_425e.py` |
| Cameron–Mol 2021 Conj. 1.2 (arXiv 1911.05794), some added edge raises the mean subtree order | FALSE: a 4-regular graph on 15 vertices (three copies of K5 minus an edge in a ring); rings of K_m minus an edge for degrees 3 to 6; squares of cycles for 22 <= n <= 70 | refuted first by Nistal (29 Dec 2026, the square of the 22-cycle); the 15-vertex graph and the rings are new here | [note](../../notes/cameron-mol-necklace.md), `verify/check_cameron_mol_necklace.py` |
| Eigenvalues in (-1,0) and n-(G)+n-(co-G), arXiv 1709.04009 | Conjectures already withdrawn by their authors (counterexample on 31 vertices). NEW here: smallest counterexample has 12 vertices, and no constant below the trivial one can work | no earlier source found for either statement; proof not reviewed | [note and proof](../../problems/inertia-interval.md), `verify/check_inertia_small.py`, `verify/check_planes.py` |
| Borg's star conjectures for partitions (arXiv 1304.6563) | Already refuted by arXiv 2610.01747. NEW here: first failures are (29,8) for fixed length, apart from (8,3), and n = 57 for any length | no earlier statement found | [notes](../../problems/intersecting-partitions.md), `verify/check_partition_minimality.py` |
| WOWII 154, 267, 281, 287, 308, 399b, 401b, 422c, 425d | FALSE, found again here by hand | already published by others | [table](../../problems/wowii-rediscovered.md), `verify/wow2_independent.py` (all but 154 and 401b), [154](../../problems/wowii-leftovers.md) with `verify/check_154.py` |
| AutoGraphForge (arXiv 2609.03478), 158 machine-made statements | FALSE, each with a stored graph | 20 refuted first by others (19 by Llorens Giménez, Zenodo, Dec 2026; 45b157e7 by sparklesviii23, 6 Dec 2026); none earlier found for the other 138, with the caveats listed in the notes; low significance | [notes and tables](../../problems/autographforge.md), `verify/check_agf.py`, `verify/check_agf2.py` |
| Jia–Song 2018 Conj. 3.8, remoteness plus second distance eigenvalue | FALSE from 5 vertices (bowtie); infinite families; equality case inconsistent with the printed bound | refuted first by Gebendorfer (Zenodo, 22 Aug 2026) and Martin Venti (Zenodo, 8 Sep 2026), found 28 Dec | [notes](../../problems/jia-song-remoteness.md), `src/remoteness/js.c`, `verify/check_jia_song.py` |
| Alali, Rani, Mir, Nisar (AIMS Math. 2026) Theorem 3.2, Brouwer-type bound for uniform caterpillars | FALSE: the 10-vertex comb (diameter 6) and combs to diameter 10 | refuted first by Zhang (Zenodo, 30 Nov) and Barlas (2 Dec), found on 28 Dec; authors confirmed; Theorem 5.6 of the same paper also fails (new, 28 Dec) | [notes](../../problems/distance-laplacian-brouwer.md), `src/remoteness/dlb.c`, `verify/check_dl_brouwer.py` |
| Alhevaz–Baghipur–Ganie–Pirzada 2021, distance signless Laplacian Brouwer-type conjecture | FALSE from 6 vertices (6 graphs, 2 of them trees; 231 at 9 vertices) | refuted first by Barlas (Zenodo, 2 Dec) and Besevic (8 Dec, the same tree), found on 28 Dec; the counts are new | [notes](../../problems/distance-laplacian-brouwer.md), `verify/check_dl_brouwer.py` |
| Zhou–Wang–Chai 2025, distance Laplacian Brouwer-type conjecture, as quoted by three papers | FALSE as quoted (P4 already); original paper not read, so not counted | refuted first by Huang (arXiv, June 2026) and four Zenodo preprints (Nov-Dec 2026); counted as known | [notes](../../problems/distance-laplacian-brouwer.md) |
| Aouchiche–Hansen: ecc − ρ bound; Conjecture 5.3 on ∂ᴸ₂; Lin–Das–Wu (DAM 2016) Theorem 3.2 | equality clauses wrong (path for odd n; a spider ties P5; the star meets Theorem 3.2); inequalities hold as far as checked, except 5.3 at n = 4, where the star beats the path | ecc − ρ equality case found first by Yılmaz (Zenodo, 30 Nov); the other two not found elsewhere; minor | [ecc − ρ](../../problems/agx-ecc-remoteness.md), [5.3](../../problems/aouchiche-hansen-distance-laplacian.md), [Lin–Das–Wu](../../problems/lin-das-wu-remoteness.md) |
| OEIS A403966, "a(n) is squarefree for n >= 7" | FALSE: 1709^2 divides a(1589) | no earlier refutation; found again independently by Kapre (Zenodo, 26 Dec); conjecture two days old, low significance | [notes](../../problems/oeis-conjectures.md), `verify/check_a403966.py` |
| arXiv 1806.01821 Conj. 5.2, unimodal intervals of graphs under induced containment | FALSE for connected graphs (7 vertices, smallest); all graphs fail from 8 vertices | connected case new; the general case follows from Stanton 1987 | [notes](../../problems/graph-poset-unimodal.md), `src/graphposet/unimodal.cpp`, `verify/check_graph_poset.py` |
| OEIS A083020, 3^(3^n) + 2 squarefree | FALSE: 31^2 divides it for n = 18 (mod 60) | already published by others | [notes](../../problems/oeis-conjectures.md), `src/oeis/a083020.cpp` |
| OEIS A001034, orders of noncyclic simple groups are Zumkeller | FALSE: a(175) = |PSp(4,7)|; 149 failures in the first 10,000 terms, next a(458) = |PSL(2,2467)| | a(175) is in the entry; the later failures are new here, low significance | [notes](../../problems/oeis-conjectures.md), `verify/check_a001034_zumkeller.py` |
| Eight OEIS cellular automaton formulas (A267514, A28174x, A28594x and others) | FALSE, found again here | already published by others | [notes](../../problems/oeis-conjectures.md), `verify/check_oeis_ca.py` |
| Oboudi's two tree ordering conjectures (arXiv 1303.3222) | FALSE (orders 8 and 10), found again here | already published by others | [notes](../../problems/tree-ordering.md), `verify/check_spiders.py` |
| Pandey's parity conjecture (arXiv 2601.03293); real-rooted ordinary descents on skew tableaux | FALSE, found here by independent reasoning | already published by others, some only days earlier | [notes](../../problems/real-roots.md), `verify/check_skew.py` |

## Exhaustive searches with no counterexample
| Problem | Range |
|---|---|
| WOWII 40, 189, 199 (84 since proved by others, Palomar, Nov 2026) | all connected graphs, 3 to 11 vertices |
| Cazenave survivors N2b, C21s, CH (arXiv 2611.03879; N2 is Fajtlowicz's conjecture, proved by others in arXiv 2607.19817) | all connected graphs to 11 vertices: [notes](../../problems/arxiv-2611.03879-survivors.md) |
| WOWII 232, 325 | all connected graphs, 4 to 10 vertices; both proved by others in November 2026: [notes](../../problems/wowii-leftovers-2.md) |
| Ehrhart roots of hypersimplices (arXiv 1304.7587) | all n <= 66, exact: [scan notes](../../problems/arxiv-scan.md) |
| Averaged matching polynomial real-rooted (arXiv 2612.29742) | all connected graphs, 4 to 9 vertices: [scan notes](../../problems/arxiv-scan.md) |
| Small counterexample to Zaker's greedy colouring conjecture (refuted by others for large degree) | 154 million clique blow-ups, plane graphs, cages: [notes](../../problems/grundy-c4-free.md) |
| Number of semicharacters divisible by the group order (arXiv 1112.6125) | about 13,000 random p-groups and 43,000 glued cases; proved here for class at most 2, first proved by Eriksson (19 Dec 2026) and implied by Okay (2015): [notes](../../problems/semicharacters.md) |
| Even perfect numbers as sums of three cubes (arXiv 1504.07322) | exponents 3 to 31, complete; half of all exponents proved, already known: [scan notes](../../problems/arxiv-scan.md) |
| Moebius values on path and house intervals (arXiv 1806.01821 Conj. 4.16, 4.17; claimed proved by Ireland, hexagon 2612.07619) | 4.16 for all n <= 9, 4.17 for n <= 8: [notes](../../problems/graph-poset-unimodal.md) |
| Oriented diameter of Hamiltonian graphs, od <= floor(3n/(delta+1)) (arXiv 2612.40225, Section 6) | all graphs with minimum degree >= 3, n <= 11: [notes](../../problems/arxiv-2612.40225-oriented-diameter.md) |
| q,t-Catalan flat middle (arXiv 2605.13003 Conj. 5.38; proved since, arXiv 2609.21403) | all n <= 20: [triage](../../problems/openconjecture-triage.md) |
| Numerical semigroups, s_m >= c + d - e (arXiv 1002.1744 Conj. 3.5) | all 21.3 million semigroups of genus <= 31: [scan notes](../../problems/arxiv-scan.md) |
| Largest permanent of a bipartite tournament, odd n (arXiv 1310.5634 Conj. 11) | annealing meets the conjectured value exactly at n = 9 and 11: [scan notes](../../problems/arxiv-scan.md) |
| Least sum-Balaban index; unimodal overpartition binomials; Wiener index minus eccentricity | ranges in the [scan notes](../../problems/arxiv-scan.md) |
| WOWII 133 | all connected C4-free graphs, 4 to 15 vertices |
| Integral Cayley graphs, minimal forts n/3, primes ax+by, Laplacian energy N2b | see [recent papers](../../problems/recent-papers.md) |
| Fewest connected induced subgraphs with c cut vertices (arXiv 2612.00029; proved by others in Lean, Dec 2026) | all cactus graphs to 34 vertices |
| Five real-rootedness and extremal conjectures (cube slices, set partitions, unit interval orders, circulant energy, Glasby-Paseman) | see [real roots](../../problems/real-roots.md) |
| X-rays of permutations, arXiv 2606.21532 Conj. 4.17 (implies two 2005 conjectures) | 52.5 million sequences to n = 20, and all n for small excess: [notes](../../problems/xrays.md) |
| Stern Hankel determinants, arXiv 2612.26228 Conj. 5.1-5.3 | n <= 8000, shifts to 2^11: [notes](../../problems/december-2026.md) |
| Toric line conjecture, arXiv 2612.21013 Conj. 1.3 | 10.2 million random overlays, 3-6 matchings: [notes](../../problems/december-2026.md) |
| Sunflowers are optimal, arXiv 2612.27023 Conj. VII.14 | heuristic search, 238 parameter pairs: [notes](../../problems/december-2026.md) |
| Non-negative eigenvalues of G and its complement, product >= n, arXiv 2505.07305 Conj. 4.3 | complete to 18 vertices; argument for all large n (smaller count >= 5 by hand, 2-4 numerically): [notes](../../problems/inertia-product.md) |
| Strong Target Conjecture (graph pebbling), arXiv 2112.09753 | all connected graphs to 8 vertices with 2 pebbles wanted, 7 with 3 or 4, a few skipped; n = 9 about 80 percent. Disproved by Lundberg (Dec 2026) on a 92-vertex graph: [notes](../../problems/pebbling-target.md) |
| Expected chromatic number of random subgraphs, arXiv 1811.02018 Conj. 2 | edge-critical graphs: k = 4 to 11 vertices, k = 5 to 10, k = 6 to 9, plus sparse larger ones: [notes](../../problems/random-subgraph-chromatic.md) |
| Edge-magic maximal outerplanar graphs, arXiv 1207.2977 | all graphs of order 11 and 13, 40 of order 17: [notes](../../problems/edge-magic-outerplanar.md) |
| Triangular grid acquisition, arXiv 2612.32412 Conj. 5.21 | FALSE, already refuted by others (23 December); rediscovered here at n = 23: [notes](../../problems/triangular-acquisition.md) |
| OEIS formulas checked by machine; A403965, A403235, A394038, A346607, A210186, A050498, A011774, A182510, A100113, A352187, A332665 | 4,190 formulas agree with longer b-files, 1,680 with our own automaton runs (the two sets overlap): [notes](../../problems/oeis-conjectures.md) |
| Erdos 699 | to 10^9 (others reached 2.2*10^12 first); retired |

## Shown true here (not reviewed by anyone else)
- OEIS A072041 (all conjectural "-1" values are right; complete description of attained counts), A394407 (proved first by trureturing, Oct 2026, and McBratney, Dec 2026), A256386: short proofs in the [notes](../../problems/oeis-conjectures.md), `verify/check_oeis_proved.py`.
- Signature against cycles mod 4, -c3 <= p - n <= c5 (Ma, Yang, Li 2013): full proof written, unreviewed. Another person claimed a proof first (repository no longer reachable): [notes](../../problems/signature-cycles.md).
- WOWII 436c (hand proof; proved first by Gemini 4 Argon, AI Village, 1 Dec 2026); 397c, 412b, 412d and 418b also proved here, but others proved them first (Gebendorfer, October 2026; Ivers, Zenodo, December 2026): [notes](../../problems/wowii-leftovers-2.md)
- WOWII 343 (computer-assisted, all trees; proved first by levzzz5154, Lean, 27 Nov 2026) and 318 (hand proof; proved first by others on 18 Nov 2026): [notes](../../problems/wowii-leftovers.md)

## Next
Plan from 26 December: aim at conjectures likely to be false. Every counterexample so far came from bounds and
extremal claims in spectral, distance and topological-index papers, from machine-made conjectures, and from OEIS
claims checked only to small bounds. Pushing famous conjectures one vertex further has found nothing. So:
- A. One fast harness (`src/harness/`) with a large invariant library: spectra of A, L, Q, normalised L, D, Dᴸ, Dᴽ;
  energies, Estrada-type, Randić, ABC, GA, Sombor, Zagreb and other indices; Wiener-type, eccentricity, proximity and
  remoteness. It tests hundreds of stated inequalities and extremal clauses in one pass over every graph to 10
  vertices and every tree to 20, then anneals the closest cases at 20 to 60 vertices.
- B. Mine those conjectures in bulk: arXiv math.CO 2012 to 2026 ("we conjecture", "it is conjectured", "open
  problem", "we propose"), the AIMS Math, LAA, LMA, MATCH, DAM and Kragujevac papers they cite, and AutoGraphiX,
  Graffiti and TxGraffiti lists. Record each as a one-line spec, with prior work checked in bulk before compute.
- C. Extremal clauses ("the unique graph attaining ... is ..."): every stated equality case gets checked, since these
  failed most often.
- D. OEIS: a systematic pass over "Conjecture:" entries with a stated checked bound, ranked by a failure heuristic.
- F. Study before searching. Every target gets a written study in its `problems/` page first: the evidence behind it
  (what was checked and how far), the proofs of special cases and where their method stops, the equality and
  near-equality graphs, and what a counterexample would have to look like. That leads to whole families ruled out by
  proof, and to searches aimed at the cases still open: perturbations of equality cases, asymptotics of competing
  families, and structured constructions. Worked example: N2b in `problems/arxiv-2611.03879-survivors.md`.
- E. Named conjectures only where a structure gives a real chance (gadgets, products, Cayley and strongly regular
  graphs, as with the homogeneous colouring exceptions); no more blanket one-vertex extensions.
- OEIS: more uncovered claims where a heuristic predicts failure (squarefree, "always prime", "never zero"), see [notes](../../problems/oeis-conjectures.md).
- Signature proof: an independent line-by-line check of L1, L2, L4 (see [notes](../../problems/signature-cycles.md)).
- Product conjecture 2505.07305 Conj. 4.3: finish the proof ([what is missing](../../problems/inertia-product.md)).
- Inertia note: orders 15, 17, 19 undecided.
- Method worth reusing: realise an integer symmetric matrix M as almost the whole spectrum of a graph (affine-plane blocks). Aim it at other conjectures about inertia or eigenvalue counts.
0. Older conjectures (2008-2024) that no automated project covers. Filter by arXiv id against the file lists of lefttosolve2/open-math-agents, oneski/left-to-solve-dossiers, Javiops/open-lemma and kolinhuang0427/open-math-results, then code search. Dropped this way: 2010.11112 (monomial graphs, already disproved); 1711.10033 (proof claimed, jaredec/todayinai issue 170); 1309.0949 (1337isnot1337/solved-conjectures); 1709.06187 (partial proofs by njallskarp). December 2026 papers only as a last resort.
1. Tree conjectures from recent papers: decide them for all sizes with the dynamic program of `src/local/tree343.py`.
2. Conjectures whose authors tested only small cases AND whose claim is about large n (exhaustive search to 10 rarely breaks the others).
3. Remaining rows of Table 1 in arXiv 2611.03879 at orders above 400.
4. Erdős problems: see research/erdos/LOG.md (151 and 617 dropped; 149 excluded to 17 vertices by others).
5. Digraph Reed conjecture (Kawarabayashi and Picasarri-Arrieta, arXiv 2407.05827). A minimal counterexample is
   k-dicritical, so k − 1 ≤ Δ̃ ≤ 2k − 3 − ω; the digraph Brooks theorem rules out k = 3 and k = 4 with digons. The first
   open case is an oriented 4-dichromatic graph with d⁺d⁻ ≤ 16 at every vertex. It needs a dedicated generator.

## Already settled by others, dropped 24 December
- Defective colouring of clique blow-ups (2411.06941): refuted in 2504.01548; best constant is exactly 2, claimed in 2609.17557.
- Perfect matching scheme, second eigenvalue (2510.17135): proofs claimed in lefttosolve2/open-math-agents and others.

## Running now (28 Dec 2026, evening)
- Local: trees versus odd cycles (m = 7, n = 8, 9; m = 9, n = 7, 8) and symmetric 4-colourings of K_33 avoiding a
  one-coloured C_5 (Z_3 free; Z_6 with 3 fixed points). See research/erdos/LOG.md.
- Colab: F_k climbs for k = 4 and 5 (Erdős–Faudree–Gyárfás–Gyori conjecture), and a random search for cubic
  3-edge-connected graphs without connected s-partitions for 5 <= s <= 30 (Jünger–Reinelt–Pulleyblank, small s).
- Stopped on 28 Dec because others had gone further: the exact Erdős–Sárközy bound (our SAT run reached N = 145;
  Bitmatico's Zenodo record covers N <= 290), powerful binomial coefficients (k <= 7 to 10^16; Pham's conditional
  classification covers k <= 5) and #699 (10^9; Lee reached 2.2·10^12).

## Stopped 27 December
Every search was stopped early on 27 December, for a pause and a review of the project. What the stopped runs reached:
- Universal decomposability of near-regular tournaments, order 12 with every length multiset: 76 of 128 parts
  (11,610,096 tournaments), all decomposable. Parts 11–15, 18–23, 26–31, 35–39, 41–47, 55, 61–63, 69–71, 77–79,
  84–87, 94, 95 and 121–127 were not checked ([notes](../../problems/december-2026.md)).
- Multiplicative Merino–Welsh inequality, multigraphs on 8 vertices: 3 of 4 parts (28,052,769), no violation
  ([notes](../../problems/december-2026.md)).
- Connected s-partitions of the cubic graphs on 24 vertices: 2 of 16 parts started and were stopped with no result;
  20 and 22 vertices were not run ([notes](../../problems/december-2026.md)).
- Wenger graph W₂(4), half-lengths 62 and 63: the SAT search ended after more than 11 hours without an answer
  ([notes](../../problems/arxiv-2612.38329-wenger.md)).
- Tang–Wang Lorentzian-matrix search: s = 3 and 4 hit the 3-hour limit with no result saved; s = 5 was not run
  ([notes](../../problems/december-2026.md)).
- Parked: the 8 remaining perfect-basis cases of order 256 and the one of order 562 (`~/hunt/out/jobs.parked`). All 12
  finished order-256 cases hit the 3-hour limit undecided, so these need a faster method, not more time.

## Finished 28 December
- Prior work on Zenodo, found through the works citing Zhou, Wang and Chai (OpenAlex): Zhang, Eriksson, Barlas and
  Besevic had refuted the three Brouwer-type statements for distance Laplacians before us. All three moved to known.
- Alali, Rani, Mir and Nisar, Theorem 5.6 (λ₁ ≤ cn, c < 2.2): false, since λ₁ ≥ max Tr = n²/4 + n − 2 for combs.
  Kolumum Raja (hexagonmath 2612.10704, 29 Dec) refuted it independently about 15 hours after our note.
  Theorem 5.8 (λ₂/λ₁ → 1) disagrees with computation (ratio about 0.82 to 384 vertices); not proved. Lemmas 5.2–5.4
  and Theorem 5.5 hold on 666 caterpillars. Table 1 uses (r+2)/3 for C(r+2,3)
  ([notes](../../problems/distance-laplacian-brouwer.md)).
- Works citing the sources of the other new results (OpenAlex): none earlier for Jia–Song, Smith, AutoGraphForge and
  the median conjecture; the rest were rate-limited. (Later the same day Zenodo searches found Jia–Song and the median
  conjecture refuted first by others; see the recheck above.) Zenodo title searches for every result: one more overlap, the
  Aouchiche–Hansen eccentricity–remoteness bound, proved by Yılmaz (30 Nov) with the path for odd n; moved to known.
- Zhang's version 4 (Zenodo, 28 Dec) proves U_r(T) < W(T) + (1 + √2/2) C(r+2,3) for all trees, with largest excess
  about 0.0327n³, consistent with our path computations.

## Finished 27 December
- Barát–Blázsik–Máčajová–Mazák (arXiv 2612.40746): the ring R₃(B) of three of their s = 4 blocks, a cubic 2-edge-connected graph on 30 vertices, has no connected 9-partition; their construction for s = 9 has at least 198 vertices. Confirmed by three programs ([notes](../../problems/december-2026.md)).
- Jünger–Reinelt–Pulleyblank conjecture: every 3-edge-connected graph with 5 to 10 vertices (5,289,270) has an s-partition for every s ([notes](../../problems/december-2026.md)).
- Multiplicative Merino–Welsh inequality for multigraphs, every multigraph to 7 vertices within the stated multiplicity limits (42,611,751): holds, least ratio 1 ([notes](../../problems/december-2026.md)).
- Erdős–Nešetřil strong edge colouring at maximum degree 4: every connected graph on 14 vertices (646,541,804 with at least 21 edges) is 20-colourable ([notes](../../problems/erdos-149.md)).
- Brankov–Hansen–Stevanović bounds on all 6,800,637 connected graphs with 12 vertices and maximum degree at most 4: bounds 44 and 46 and the 22 proved bounds hold; 27 bounds fail, five of them (2, 3, 17, 28, 32) for the first time ([notes](../../problems/laplacian-radius-bounds.md)).

## Finished 26 December
- Song et al. conjecture on r-dynamic colourings of planar graphs: every connected planar graph to 11 vertices is within the bound for every r ([notes](../../problems/december-2026.md)).
- Dupuis–Wagon conjecture (arXiv 2612.40234): 1,409 vertex-transitive graphs to 306 vertices, 1,360 above the published check of 31; the only failures are the known exceptions, each confirmed by SAT ([notes](../../problems/dupuis-wagon.md)).
- Cops and attacking robbers (arXiv 2612.35905, Question 7.2; both graphs posted first by R. Shankar, RyGuy108/conjecture-lab, 24 Dec 2026, who also shows 13 is least): a C₄-free graph on 13 vertices with c = 2 and cc = 4, one vertex fewer than the paper's example; and no graph on 11 or fewer vertices has cc ≥ 4, so the least order of a graph with cc = 4 is 12 (a cubic graph of girth 5); both checked by two independent solvers ([notes](../../problems/december-2026.md)).
- Snarks (arXiv 2612.37965, Conjecture 2): every snark of girth at least 4 on 22 and 24 vertices (1,448 and 14,059) has a locally irregular 2-colouring ([notes](../../problems/december-2026.md)).
- Universal decomposability of near-regular tournaments (arXiv 2612.36766, Problem 5.1): all 19,434,757 of order 12 against the 1,183 length multisets nearest the known obstruction, and 9.6 million samples of order 14: no counterexample ([notes](../../problems/december-2026.md)).
- OEIS A399658 (a(n) ≥ n² − 5n) to n = 2¹⁹: holds ([notes](../../problems/formal-conjectures-picks.md)).
- Total colouring conjecture on every graph with at most 11 vertices (869,368,023 connected graphs in the open range at n = 11): no counterexample ([notes](../../problems/total-colouring.md)).
- Lew's Conjecture 7.1 and its signless version on every graph with 11 vertices (1,018,997,864): no counterexample; the smallest positive slack fell from 0.0039 at 10 vertices to 0.0027 ([notes](../../problems/lew-brouwer-complexes.md)).
- Wang–Wu Question 4.2 (spanning trees with prescribed odd vertices under Ore's condition) on every graph to 11 vertices (40,466,032 open pairs at n = 11): no counterexample ([notes](../../problems/december-2026.md)).
- Foley–Hoàng–Merkel conjecture, every connected (claw, net)-free graph on 13 vertices (22,882,200): all e-positive ([notes](../../problems/foley-hoang-merkel.md)).
- Grünbaum's conjecture, Γ(12; 2): empty (48,211,095,992 connected graphs on 12 vertices with minimum degree ≥ 4, 16 cloud jobs) ([notes](../../problems/grunbaum-longest-cycles.md)).
- Local irregularity, doubled version, every connected graph on 11 vertices (1,006,700,565): all colourable ([notes](../../problems/local-irregularity.md)).
- D-colouring conjecture, every connected graph on 11 vertices: none needs more than C(Δ+1, 2) colours ([notes](../../problems/d-colouring-diamonds.md)).
- Lew's Conjecture 7.1 and its signless version, every graph on 10 vertices: hold, with 619 and 14 equality cases ([notes](../../problems/lew-brouwer-complexes.md)).
- Five statements picked from google-deepmind/formal-conjectures (A391791, A394752, A399658, Toda primes, the sum S(k)): no counterexample; A391791 was already disproved asymptotically by others ([notes](../../problems/formal-conjectures-picks.md)).
- t̄(n) congruences (arXiv 2612.30124) to 2·10⁷ and KLR graded dimensions (arXiv 2612.40405) to d = 35-40: hold ([notes](../../problems/december-2026.md)).
- Overfull conjecture, every connected graph on 11 vertices (1,006,695,041 with Δ > n/3): holds ([notes](../../problems/overfull.md)).
- Lužar–Soták problems on 2-homogeneous colourings, all 7,319,447 connected cubic graphs on 22 vertices: none needs 5 colours; exactly one bridgeless exception ([notes](../../problems/homogeneous-colouring-cubic.md)).
- Balister–Győri–Schelp conjecture, s = 6 with up to 8 distinct requests, s = 7 with up to 7 and s = 8 with up to 4: no counterexample ([notes](../../problems/balister-gyori-schelp.md)).

## Finished 25 December
- Signless Laplacian Brouwer bound (arXiv 2609.31355), all graphs on 10 and 11 vertices (1,018,997,864 at 11): holds ([notes](../../problems/spectral-sum-bounds.md)).
- Local irregularity conjectures (total version to 9 vertices, doubled version to 10): every connected graph is colourable ([notes](../../problems/local-irregularity.md)).
- λ₂(D) ≤ n/2 − 2 (arXiv 1805.09661, Problem 4): all connected graphs on 10 and 11 vertices, and annealing at 13 to 30 vertices: no violation, equality only at K_{n/2,n/2} ([notes](../../problems/spectral-sum-bounds.md)).
- Lužar–Soták problems on 2-homogeneous colourings, every connected cubic graph to 20 vertices: none needs 5 colours; a new bridgeless exception on 22 vertices ([notes](../../problems/homogeneous-colouring-cubic.md)).
- Grünbaum's conjecture (1974), both versions for k = 2 at their first open orders: Π(10; 2), Γ(11; 2) and Π(11; 2) are empty ([notes](../../problems/grunbaum-longest-cycles.md)).
- Minimally tough chordal graphs (Dallard et al., Conjecture 1.2), every connected chordal graph to 12 vertices: none is minimally t-tough with t > 1/2 ([notes](../../problems/minimally-tough-chordal.md)).
- Laplacian spectral radius Bounds 44 and 46, 90-minute annealing at 14 to 40 vertices on Colab: equality at best, never a violation ([notes](../../problems/laplacian-radius-bounds.md)).
- Aouchiche–Hansen distance Laplacian conjectures, all connected graphs on 10 and 11 vertices: the open parts hold, with unique maximisers ([notes](../../problems/aouchiche-hansen-distance-laplacian.md)).
- Barrett–Evans–Hall–Kempton conjectures on algebraic connectivity (arXiv 2201.04225), every connected graph to 11 vertices: both hold ([notes](../../problems/barrett-evans-hall-kempton.md)).
- Mojallal Laplacian energy claims, all connected graphs on 10 and 11 vertices: hold; the pineapple is the unique maximiser ([notes](../../problems/mojallal-laplacian-energy.md)).
- DeLaViña–Waller annealing at 19 to 41 vertices: nothing above the bound ([notes](../../problems/delavina-waller-wiener.md)).
- The 1/2-conjectures on the domination game (Rall; Bujtás, Iršič, Klavžar), every connected graph to 11 vertices, one order past the source's check: both hold ([notes](../../problems/domination-game-half.md)).
- Forest cut conjecture (arXiv 2409.17724), every graph to 11 vertices with fewer than 3n − 6 edges, and 315,712,480 at 12 (minimum degree ≥ 4, at most 29 edges): all have a forest cut ([notes](../../problems/forest-cuts.md)).
- Laplacian spectral radius bounds, all 1,006,700,565 connected graphs on 11 vertices: Bounds 44 and 46 and the 22 proved bounds hold; bounds 15, 31 and 68 fail first here.
- Thomassen, Harvey and Zhan conjectures on longest cycles and paths, every 2-connected graph to 10 vertices: all hold ([notes](../../problems/thomassen-harvey-zhan.md)).
- TxGraffiti conjectures of arXiv 2507.17780: Conjecture 4 fails first at 9 vertices (the friendship graph F₄), as found earlier by others; the other three are settled too ([notes](../../problems/txgraffiti-2507.17780.md)).
- Dahlberg–She–van Willigenburg conjecture on trees, every tree to 24 vertices (Li checked to 21 in 2025): no tree of maximum degree 4 or more is e-positive ([notes](../../problems/dsw-trees-e-positivity.md)).
- Foley–Hoàng–Merkel conjecture, every connected (claw, net)-free graph to 12 vertices (1,570,272 at 12): all e-positive ([notes](../../problems/foley-hoang-merkel.md)).
- Lin–Das–Wu theorems, all 1,006,700,565 connected graphs on 11 vertices: all hold; the star stays the only exception to the equality clause of Theorem 3.2.
- Laplacian spectral radius bounds, all 11,716,571 connected graphs on 10 vertices: Bounds 44 and 46 and the 22 bounds proved in arXiv 2606.14550 hold; 21 already-refuted bounds fail, giving their smallest counterexamples (10 vertices).
- Laplacian spectral radius Bounds 44 and 46 (Brankov, Hansen, Stevanović 2006; the last two open of 68): hold for all connected graphs to 9 vertices and for every equitable partition with 2 or 3 classes and small entries; the same search rediscovers 30 known refutations.
- DeLaViña–Waller: all 13-vertex graphs with at most 20 edges, and 30-minute annealing at 13, 15 and 17 vertices: nothing above the cycle, nothing closer than the best tree.
- DeLaViña–Waller holds for all 1,006,700,565 connected graphs on 11 vertices; C₁₁ is the unique maximiser.
- Lin–Das–Wu (arXiv 1507.07083, DAM 2016): Theorems 1.1(i), 3.2 and 3.6 hold for all connected graphs to 10 vertices, but the star meets the bound of Theorem 3.2 for every n, against its equality clause (exact proof in the notes).
- DeLaViña–Waller conjecture (open since 2008): holds for all graphs on 7 and 9 vertices (a tree ties the cycle at both), sparse graphs on 11, 13 and 15 vertices, and all trees to 21; the closest miss is a tree at 13 vertices (270 against 273).
- Perfect bases: orders 232, 256 (Z256, Z2 × Z128), 299, 382, 386 and 466 undecided at the 3-hour limit.
- arXiv 2610.29048 (claimed proof of Li–Wang–Guo): the bound and its equality characterisation hold for all graphs to 9 vertices and five values of α.
- Mojallal (arXiv 2609.06442, a claimed proof): the eigenvalue-sum bound and the unique maximality of the pineapple for Laplacian energy hold for all connected graphs to 9 vertices.
- Geneson Question 8.6 (variance of the probabilistic metric dimension): for 9 and 10 vertices the standard-notion maximisers are exactly K_n and the star, as the paper suggests ([notes](../../problems/arxiv-2612.35538-pdim.md)).
- Aouchiche–Hansen Conjecture 5.3 (path maximises ∂ᴸ₂, n ≠ 7): holds for all graphs with 5 to 9 vertices, trees to 20 and unicyclic graphs to 14 (kite parts too), but the equality clause fails at n = 5, where the spider S(1,1,2) ties P5 exactly. At n = 4 the inequality itself fails: the star K1,3 has ∂ᴸ₂ = 7 > 6 (found 27 December; perhaps a misprinted range). Minor.
- Signless Laplacian Brouwer bound (claimed proved in arXiv 2609.31355) and λ₂(D) ≤ n/2 − 2 (arXiv 1805.09661, Problem 4): both hold for all graphs to 9 vertices, with equality exactly where stated.
- Seymour's second neighbourhood conjecture at 60 vertices (1 hour): one tight vertex at best. Aouchiche–Hansen ecc − ρ holds for sparse graphs with 18 vertices (314,209,951).
- Distance signless Laplacian Brouwer conjecture (Alhevaz, Baghipur, Ganie, Pirzada 2021; candidate, unreviewed): fails from 6 vertices for graphs that are not paths, including two trees; exact recheck ([notes](../../problems/distance-laplacian-brouwer.md)).
- Brouwer's Laplacian conjecture, 2-hour annealing at 30 and 40 vertices: best slack 0, no violation. Aouchiche–Hansen ecc − ρ holds for all connected graphs with 11 vertices (1,006,700,565) and sparse ones to 17.
- Distance Laplacian Brouwer analog (candidate, unreviewed): as quoted by three 2026 papers it fails for P4 and many trees and graphs of diameter >= 3; Theorem 3.2 of Alali et al. (AIMS Math. 2026) fails for the 10-vertex comb. Original statement (Zhou, Wang, Chai 2025) still to be read; kept off the README until then ([notes](../../problems/distance-laplacian-brouwer.md)).
- Seymour's second neighbourhood conjecture, 1-hour annealing at 15 to 40 vertices: one tight vertex at best, never a counterexample.
- Aouchiche–Hansen ecc − ρ ≤ (cycle or path value): holds for all connected graphs to 10 vertices and sparse ones to 14; the stated equality case is wrong for odd n (the path, not the cycle). Companion ρ − r conjecture already proved by others.
- New counterexample (candidate, unreviewed): Jia and Song's 2018 conjecture on remoteness plus the second distance eigenvalue fails for the bowtie and two infinite families ([notes](../../problems/jia-song-remoteness.md)).
- Brouwer's conjecture: 2 hours of annealing at 12 vertices, about 8.6 × 10^8 graphs evaluated, best slack exactly 0 (equality, as for threshold graphs); no violation. Same at 13, 14, 16, 18, 20 and 24 vertices. Erdős–Gyárfás annealing at 50 to 120 vertices: no 4- or 8-cycles reached, but at least 26 16-cycles always remained ([notes](../../problems/erdos-64.md)). Overfull conjecture holds for all graphs to 10 vertices. 1-2 conjecture holds for all graphs to 11 vertices ([notes](../../problems/one-two-conjecture.md)); Erdős Problem 149 at Δ = 4 holds to 13 vertices. Total colouring conjecture holds for all graphs to 10 vertices ([notes](../../problems/total-colouring.md)). Forsgård–Shapiro real-zero bounds (arXiv 1503.05295, Conjectures 8 to 10): equality reached, never exceeded ([notes](../../problems/arxiv-1503.05295-polynomials.md)). D-antimagic conjecture holds for all connected graphs on 10 vertices for thirteen distance sets, and on 11 vertices for {0,1} and {1,2}. Erdős Problem 1082 ([notes](../../problems/erdos-1082.md)): concentric-polygon search, nothing below the bound; the published classification of planar k-distance sets shows any counterexample has at least 16 points.
- New sources: AIM problem lists ([notes](../../problems/aim-problem-lists.md)): distance antimagic conjecture holds for all graphs to 11 vertices, 1,018,997,864 at n = 11 (published: 8); Vishnyakova's partial sums screened to n = 30; Fisk's conjecture searched numerically for r = 3, 4, 5 (floating-point hits all false, exact check). Square-energy refinements of arXiv 2506.07264 hold for all connected graphs to 11 vertices (1,006,700,565) and unicyclic graphs to 16 ([notes](../../problems/arxiv-2506.07264-square-energy.md)).
- OEIS: A402360, a(Bell(r)) = r#, holds for r <= 14 (`src/oeis/a402360.py`); A001034 extended (above); A001599 holds for all 10,000 b-file terms; A346607 holds to 2*10^8; A403235 to 10^7, A402918 to n = 600, A403651 to m = 29, A400093 monotone to 10^5. A403966 edit submitted to OEIS by the owner.
- Oriented diameter (arXiv 2612.40225): holds for all 577,076,528 graphs with minimum degree 3 on 11 vertices, 4-regular to 15, 5-regular to 14.
- Cazenave survivors N2, N2b, C21s, CH (arXiv 2611.03879): no violation on all 1,006,700,565 connected graphs with 11 vertices.
- Goswami-Jha-Kim-Osburn Conj. 4.1 (2), (3): all 140 series positive to n = 40 ([notes](../../problems/arxiv-2204.02628-habiro-positivity.md)).
- Oriented diameter at 12 vertices (minimum degree 4) stopped after 4 hours: about 10^11 graphs, out of reach.
- Perfect bases: none in Z176, Z4 x Z44, Z163, Z26, Z42, Z57, Z3 x Z21, Z93, Z130, Z99, Z3 x Z33, Z120, Z2 x Z60, Z2 x Z2 x Z30, order 64 beyond the known two.
- Sullivan's conjecture holds for all oriented graphs on 8 vertices; overpartition Conj. 7.1 and 7.2 (arXiv 2612.27900) hold in every case run; Geneson Conj. 8.1 holds to n = 10; median eigenvalue Conj. 6.4 to 8 vertices; Davila Conj. 24 at n = 16; Liu-Sun-Das Conj. 5.1 for n = 4 to 10; r-good primes for r = 2..5.
- Erdos survey ([notes](../../problems/erdos-falsifiable.md)): the falsifiable problems are already searched far past laptop range. OpenConjecture dataset triaged ([notes](../../problems/openconjecture-triage.md)).
- Dropped because already settled: q,t-Catalan Conj. 5.38, 2603.26379, 2603.27242, 2604.00512, 2605.29166, 2606.10331, slow coloring of Ferrers rook graphs (proved for claw-free graphs by others).
- Reader pages in `notes/`; Lean certificates in `verify/lean/`; repository made public (commit dates record when each result was found).

## Lessons
- Prior work before compute: run `nontheorems priorwork` (arXiv, OEIS, GitHub issues), `gh search code "<arXiv id>"`, and an extended web search for both refutations and proofs ("proof of <names> conjecture", "<names> Lean"), before building anything and again before calling a result new. Every rediscovery so far would have been caught this way.
- Check the registry and `problems/` before starting a target from the scan backlog; the scan index alone does not record everything already handled.
- Fresh arXiv conjectures are crowded and are often settled in their own paper; older and less visible ones, and OEIS claims verified only to small bounds, pay off more.
- Watch memory as well as disk: cap caches and stream large enumerations (an unbounded cache once pushed C: to 0.4 GB free).
- A failure is only a candidate until a second, independent program confirms it.
- Search Zenodo and the works citing the source paper (OpenAlex) before calling a result new. Six results thought
  new had been posted on Zenodo days or weeks earlier (the three Brouwer-type statements, the ecc − ρ equality case,
  Jia–Song and the median conjecture).
- Keep personal paths, emails and other people's addresses out of every commit.
