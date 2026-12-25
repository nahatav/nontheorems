# Status (24 Dec 2026)

## Counterexamples
| Problem | Result | Novelty | Evidence |
|---|---|---|---|
| WOWII 425e | FALSE: smallest counterexample has 12 vertices (computer-assisted), and an infinite family with unbounded gap | no earlier refutation found | [note and proof](problems/wowii-425e.md), `verify/check_425e.py` |
| Eigenvalues in (-1,0) and n-(G)+n-(co-G), arXiv 1709.04009 | Conjectures already withdrawn by their authors (counterexample on 31 vertices). NEW here: smallest counterexample has 12 vertices, and no constant below the trivial one can work | no earlier source found for either statement; proof not reviewed | [note and proof](problems/inertia-interval.md), `verify/check_inertia_small.py`, `verify/check_planes.py` |
| Borg's star conjectures for partitions (arXiv 1304.6563) | Already refuted by arXiv 2610.01747. NEW here: first failures are (29,8) for fixed length, apart from (8,3), and n = 57 for any length | no earlier statement found | [notes](problems/intersecting-partitions.md), `verify/check_partition_minimality.py` |
| WOWII 154, 267, 281, 287, 308, 399b, 401b, 422c, 425d | FALSE, found again here by hand | already published by others | [table](problems/wowii-rediscovered.md), `verify/wow2_independent.py` (all but 154 and 401b), [154](problems/wowii-leftovers.md) with `verify/check_154.py` |
| AutoGraphForge (arXiv 2609.03478), 158 machine-made statements | FALSE, each with a stored graph | no earlier refutation found, with the caveats listed in the notes; low significance | [notes and tables](problems/autographforge.md), `verify/check_agf.py`, `verify/check_agf2.py` |
| OEIS A403966, "a(n) is squarefree for n >= 7" | FALSE: 1709^2 divides a(1589) | no earlier refutation found; conjecture two days old, low significance | [notes](problems/oeis-conjectures.md), `verify/check_a403966.py` |
| arXiv 1806.01821 Conj. 5.2, unimodal intervals of graphs under induced containment | FALSE for connected graphs (7 vertices, smallest); all graphs fail from 8 vertices | connected case new; the general case follows from Stanton 1987 | [notes](problems/graph-poset-unimodal.md), `src/graphposet/unimodal.cpp`, `verify/check_graph_poset.py` |
| OEIS A083020, 3^(3^n) + 2 squarefree | FALSE: 31^2 divides it for n = 18 (mod 60) | already published by others | [notes](problems/oeis-conjectures.md), `src/oeis/a083020.cpp` |
| Eight OEIS cellular automaton formulas (A267514, A28174x, A28594x and others) | FALSE, found again here | already published by others | [notes](problems/oeis-conjectures.md), `verify/check_oeis_ca.py` |
| Oboudi's two tree ordering conjectures (arXiv 1303.3222) | FALSE (orders 8 and 10), found again here | already published by others | [notes](problems/tree-ordering.md), `verify/check_spiders.py` |
| Pandey's parity conjecture (arXiv 2601.03293); real-rooted ordinary descents on skew tableaux | FALSE, found here by independent reasoning | already published by others, some only days earlier | [notes](problems/real-roots.md), `verify/check_skew.py` |

## Exhaustive searches with no counterexample
| Problem | Range |
|---|---|
| WOWII 40, 84, 189, 199 | all connected graphs, 3 to 11 vertices |
| Cazenave survivors N2, N2b, C21s, CH (arXiv 2611.03879) | all connected graphs to 11 vertices: [notes](problems/arxiv-2611.03879-survivors.md) |
| WOWII 232, 325 | all connected graphs, 4 to 10 vertices: [notes](problems/wowii-leftovers-2.md) |
| Ehrhart roots of hypersimplices (arXiv 1304.7587) | all n <= 66, exact: [scan notes](problems/arxiv-scan.md) |
| Averaged matching polynomial real-rooted (arXiv 2612.29742) | all connected graphs, 4 to 9 vertices: [scan notes](problems/arxiv-scan.md) |
| Some missing edge raises the mean subtree order (arXiv 1911.05794) | all connected graphs, 4 to 9 vertices: [scan notes](problems/arxiv-scan.md) |
| Small counterexample to Zaker's greedy colouring conjecture (refuted by others for large degree) | 154 million clique blow-ups, plane graphs, cages: [notes](problems/grundy-c4-free.md) |
| Number of semicharacters divisible by the group order (arXiv 1112.6125) | about 13,000 random p-groups and 43,000 glued cases; proved here for class at most 2: [notes](problems/semicharacters.md) |
| Even perfect numbers as sums of three cubes (arXiv 1504.07322) | exponents 3 to 31, complete; half of all exponents proved, already known: [scan notes](problems/arxiv-scan.md) |
| Moebius values on path and house intervals (arXiv 1806.01821 Conj. 4.16, 4.17) | 4.16 for all n <= 9, 4.17 for n <= 8: [notes](problems/graph-poset-unimodal.md) |
| Oriented diameter of Hamiltonian graphs, od <= floor(3n/(delta+1)) (arXiv 2612.40225, Section 6) | all graphs with minimum degree >= 3, n <= 10: [notes](problems/arxiv-2612.40225-oriented-diameter.md) |
| q,t-Catalan flat middle (arXiv 2605.13003 Conj. 5.38; proved since, arXiv 2609.21403) | all n <= 20: [triage](problems/openconjecture-triage.md) |
| Numerical semigroups, s_m >= c + d - e (arXiv 1002.1744 Conj. 3.5) | all 21.3 million semigroups of genus <= 31: [scan notes](problems/arxiv-scan.md) |
| Largest permanent of a bipartite tournament, odd n (arXiv 1310.5634 Conj. 11) | annealing meets the conjectured value exactly at n = 9 and 11: [scan notes](problems/arxiv-scan.md) |
| Least sum-Balaban index; unimodal overpartition binomials; Wiener index minus eccentricity | ranges in the [scan notes](problems/arxiv-scan.md) |
| WOWII 133 | all connected C4-free graphs, 4 to 15 vertices |
| Integral Cayley graphs, minimal forts n/3, primes ax+by, Laplacian energy N2b | see [recent papers](problems/recent-papers.md) |
| Fewest connected induced subgraphs with c cut vertices (arXiv 2612.00029) | all cactus graphs to 34 vertices |
| Five real-rootedness and extremal conjectures (cube slices, set partitions, unit interval orders, circulant energy, Glasby-Paseman) | see [real roots](problems/real-roots.md) |
| X-rays of permutations, arXiv 2606.21532 Conj. 4.17 (implies two 2005 conjectures) | 52.5 million sequences to n = 20, and all n for small excess: [notes](problems/xrays.md) |
| Stern Hankel determinants, arXiv 2612.26228 Conj. 5.1-5.3 | n <= 8000, shifts to 2^11: [notes](problems/december-2026.md) |
| Toric line conjecture, arXiv 2612.21013 Conj. 1.3 | 10.2 million random overlays, 3-6 matchings: [notes](problems/december-2026.md) |
| Sunflowers are optimal, arXiv 2612.27023 Conj. VII.14 | heuristic search, 238 parameter pairs: [notes](problems/december-2026.md) |
| Non-negative eigenvalues of G and its complement, product >= n, arXiv 2505.07305 Conj. 4.3 | complete to 18 vertices; argument for all large n (smaller count >= 5 by hand, 2-4 numerically): [notes](problems/inertia-product.md) |
| Strong Target Conjecture (graph pebbling), arXiv 2112.09753 | all connected graphs to 8 vertices with 2 pebbles wanted, 7 with 3 or 4, a few skipped; n = 9 about 80 percent: [notes](problems/pebbling-target.md) |
| Expected chromatic number of random subgraphs, arXiv 1811.02018 Conj. 2 | edge-critical graphs: k = 4 to 11 vertices, k = 5 to 10, k = 6 to 9, plus sparse larger ones: [notes](problems/random-subgraph-chromatic.md) |
| Edge-magic maximal outerplanar graphs, arXiv 1207.2977 | all graphs of order 11 and 13, 40 of order 17: [notes](problems/edge-magic-outerplanar.md) |
| Triangular grid acquisition, arXiv 2612.32412 Conj. 5.21 | FALSE, already refuted by others (23 December); rediscovered here at n = 23: [notes](problems/triangular-acquisition.md) |
| OEIS formulas checked by machine; A403965, A403235, A394038, A346607, A210186, A050498, A011774, A182510, A100113, A352187, A332665 | 4,190 formulas agree with longer b-files, 1,680 with our own automaton runs (the two sets overlap): [notes](problems/oeis-conjectures.md) |
| Erdos 699 | to 2*10^6 (others reached 2*10^10); retired |

## Shown true here (not reviewed by anyone else)
- OEIS A072041 (all conjectural "-1" values are right; complete description of attained counts), A394407, A256386: short proofs in the [notes](problems/oeis-conjectures.md), `verify/check_oeis_proved.py`.
- Signature against cycles mod 4, -c3 <= p - n <= c5 (Ma, Yang, Li 2013): full proof written, unreviewed. **Another person claimed a proof first** (repository no longer reachable): [notes](problems/signature-cycles.md).
- WOWII 397c, 412b, 412d, 418b and 436c (hand proofs, all still listed open): [notes](problems/wowii-leftovers-2.md)
- WOWII 318 (hand proof) and 343 (computer-assisted, all trees): [notes](problems/wowii-leftovers.md)

## Next
- OEIS: more uncovered claims where a heuristic predicts failure (squarefree, "always prime", "never zero"), see [notes](problems/oeis-conjectures.md).
- Signature proof: an independent line-by-line check of L1, L2, L4 (see [notes](problems/signature-cycles.md)).
- Product conjecture 2505.07305 Conj. 4.3: finish the proof ([what is missing](problems/inertia-product.md)).
- Inertia note: orders 15, 17, 19 undecided.
- Method worth reusing: realise an integer symmetric matrix M as almost the whole spectrum of a graph (affine-plane blocks). Aim it at other conjectures about inertia or eigenvalue counts.
0. Older conjectures (2008-2024) that no automated project covers. Filter by arXiv id against the file lists of lefttosolve2/open-math-agents, oneski/left-to-solve-dossiers, Javiops/open-lemma and kolinhuang0427/open-math-results, then code search. Dropped this way: 2010.11112 (monomial graphs, already disproved); 1711.10033 (proof claimed, jaredec/todayinai issue 170); 1309.0949 (1337isnot1337/solved-conjectures); 1709.06187 (partial proofs by njallskarp). December 2026 papers only as a last resort.
1. Tree conjectures from recent papers: decide them for all sizes with the dynamic program of `src/local/tree343.py`.
2. Conjectures whose authors tested only small cases AND whose claim is about large n (exhaustive search to 10 rarely breaks the others).
3. Remaining rows of Table 1 in arXiv 2611.03879 at orders above 400.
4. Erdos 151, 488, 617, 149.

## Already settled by others, dropped 24 December
- Defective colouring of clique blow-ups (2411.06941): refuted in 2504.01548; best constant is exactly 2, claimed in 2609.17557.
- Perfect matching scheme, second eigenvalue (2510.17135): proofs claimed in lefttosolve2/open-math-agents and others.

## Running (25 December 2026)
- 05:30 (WSL `~/hunt/out/runq.sh`, jobs in `jobs.txt`, started ones in `jobs.started`; a job starts when fewer than 8 run):
  - pdim variance (arXiv 2612.35538, Question 8.6) on all connected graphs n = 9, 10 (`pdimv*.txt`, `src/pdim/pdim.c`); n = 4–8: the standard-variance maximum is attained by exactly two graphs (K_n and the star), as the paper suggests.
  - perfect bases (`pb_*.txt`): Q10 at s = 4 (the 20 abelian groups of order 256 other than Z2^8 and Z2^6 x Z4, m = 9), Q11 orders 232 (three groups), 299, Q7/Q11 order 562.
  - A402360 (`src/oeis/a402360.py`, Windows, `scans/a402360.txt`): a(Bell(r)) = r# holds for r <= 12; running to r = 14.
- 03:50 queue (WSL, `~/hunt/out`): `pbq` (Z163 s=4 m=8; order 176 s=3 m=10, five groups) and `q515` (Z219 s=5 m=8, Z247 s=6 m=8, Z382 s=5 m=9, Z386 s=4 m=10, Z466 s=6 m=9; oriented diameter on all graphs with δ ≥ 4 on 12 vertices, `od12d4_*.txt`). Done markers `pbq.done`, `q515.done`. Finished so far: no perfect basis in Z93, Z130, Z99, Z3×Z33, Z120, Z2×Z60, Z2×Z2×Z30. A403966 edit submitted to OEIS by the user. Timers removed at the user's request.
- 04:00: Goswami–Jha–Kim–Osburn Conjecture 4.1 (2), (3): all 140 series positive to n = 40 ([notes](../problems/arxiv-2204.02628-habiro-positivity.md)); the paper's Table 7 is inconsistent with its Table 8. A403966 recheck passed again; the user is submitting the OEIS edit.
- 03:40: oriented diameter holds for all 577,076,528 graphs with δ ≥ 3 on 11 vertices, 4-regular to 15 and 5-regular to 14. New target: perfect restricted s-bases (Bajnok–Berson–Just, Questions 6, 7, 10, 11); small cases all negative so far, `pbq` (4 workers, WSL, `~/hunt/out/pb_*.txt`, done marker `pbq.done`) running the larger orders. 15-minute timer stopped at the user's request; one timer set for 04:10. C: 18 GB free.
- Erdős survey: [problems/erdos-falsifiable.md](../problems/erdos-falsifiable.md). The 29 problems tagged falsifiable are already searched far past laptop range; four weak targets listed. OEIS recent-entry harvest (`src/oeis/recent.py`) was refused by OEIS (HTTP 403) even with backoff; paused.
- 03:00: `caz11` finished, no violation of N2, N2b, C21s or CH on any of the 1,006,700,565 connected graphs with 11 vertices (N2, N2b, C21s tight). Oriented diameter: 4-regular graphs to n = 14 and 5-regular to n = 12 all fine; `od11` (4 workers), `odr4` n = 15 and `odr5` n = 14 running. Reader pages now share one template. C: 24 GB free.
- 02:46: new target, arXiv 2612.40225 Section 6 (oriented diameter of Hamiltonian graphs, od <= floor(3n/(delta+1))). Holds for all graphs with delta >= 3 to n = 10; `od11` (4 workers) running. `caz11`: shards 0, 2, 4 done with no violation (minimum slack N2 0.198, N2b 0.925, C21s 2.053, CH 0.356); shards 1 and 3 still running. C: 25 GB free.
- 02:37: q,t-Catalan Conj. 5.38 (arXiv 2605.13003) holds for n <= 20, but it is proved (arXiv 2609.21403), so dropped. Reader page for intersecting partitions; its two minimality checks rerun and pass. Round-2 AutoGraphForge graphs rechecked from the stored file, 113 of 113. `caz11` still running (about 2 h), no output. C: 16 GB free (the user's own jobs).
- 02:20: Sullivan holds for all oriented graphs on 8 vertices (575,016,219). `rop72` done, Conj. 7.2 holds (k = 4..8). Still running, `caz11` (5 workers, 101 min). C: down to 18 GB free; the growth is from the user's own training jobs, not this project (WSL image unchanged at 14.5 GB).
- 02:05: `rop71` finished, Conj. 7.1 holds in every case run (k = 4, n <= 174; k = 5, n <= 12; k = 6, n = 0). `rop72` and `caz11` still running. 2605.29166 dropped (proved in the paper).
- Check at 01:50: `rop` at 78 min and `caz11` at 71 min, still without output. 2604.00512 dropped (Conj. 5.1 proved in arXiv 2607.23081; Conj. 5.2 is asymptotic). C: 31 GB free.
- Check at 01:35: `rop` runs at 63 min and `caz11` at 56 min, both still without output. Triage: 2603.26379 dropped (proof announced), 2606.10331 dropped (searched to 10^12), 2603.27242 dropped (refuted in its own paper); next is 2604.00512.
  A failure is a candidate: recompute that coefficient with a second method before believing it.
- Cazenave survivors N2, N2b, C21s, CH on all connected 11-vertex graphs: WSL `~/hunt/out/caz11_{0..4}.txt` (HIT lines are candidates).
- Check at 01:20, 25 December: both `rop` runs still building the series after 50 min (no lines yet); `caz11` workers at 43 min CPU each, no output yet. C: has 25 GB free; this project's WSL files total 177 MB.

## Done 25 December (later)
- Reader pages in `notes/`: one short page per emailed result, with a picture, the values and the rerun command.
- OpenConjecture dataset triaged: [problems/openconjecture-triage.md](../problems/openconjecture-triage.md).
- Caporossi–Hansen bound: no violation among 14,109 structured-family graphs up to 260 vertices.
- Median eigenvalue Conj. 6.4 (arXiv 2603.27434) holds for every graph whose components have at most 8 vertices.
- Geneson Conj. 8.1 (arXiv 2612.35538) holds for all connected graphs with n <= 10; C_10 is the unique minimiser.
- Minimality step for arXiv 1709.04009 rechecked with exact nullities: confirmed.

## Repository made public, 25 December
The owner made the repository public so that commit dates record when each result was found. Before that: commit
authors use the GitHub no-reply address; author email addresses were scrubbed from scan files, and the scanner now strips them.
Keep personal paths, emails and other people's addresses out of every commit from now on.

## Done 25 December
- r-good primes (2612.35186 Conj. 2.5): no exception for r = 2..5, primes 61..397.
- Davila Conj. 24 holds at n = 16: all 3,874 bridgeless cubic graphs have zombie damage n.
- A400093 monotone for n <= 100,000. Kashima (2-connected subgraphs): studied, open; small n covered by known theorems, ring constructions ruled out (problems/kashima-2connected.md).
- Liu–Sun–Das Conj. 5.1 holds, unique minimizer, for n = 4, 6, 8, 10.
- Lean certificates (`lean/`) for WOWII 425e and the connected case of 1806.01821 Conj. 5.2.
- Prior work rechecked for every result (GitHub code and issues, the large refutation repositories). 425e is corroborated: graffiti-lean found nothing up to 11 vertices.
- Outreach drafts kept outside the repository (local folder outreach-drafts, next to it) for the owner to review. Nothing sent.
- OEIS new entries: A403235 holds to 10^7, A402918 to n = 600, A403651 to m = 29 (entry: 23).

## Lesson from 25 December: prior work before compute
Davila's Conjecture 22 (claw-free zombie damage) took an exact solver and an hour to refute, and had been refuted nine days
earlier on GitHub (the-omega-institute/trureturing). Run `nontheorems priorwork` including GitHub issues first. See notebook/plan.md.

## Lesson from 25 December: watch memory, not just disk
A Python Moebius run with an unbounded cache reached about 6 GB; Windows grew the page file by 5 GB and C: fell to 0.4 GB free. Cap caches, prefer streaming, and check free memory when a run passes a few minutes.

## Lesson from 24 December: search GitHub CODE too
`gh search code "<arXiv id>"` finds repositories that issue search misses. The triangular grid conjecture was refuted publicly a day before our own counterexample;
one code search would have shown it before anything was built. Run it first, every time. Fresh arXiv conjectures are crowded: prefer older, less visible ones.

## Lesson from 24 December, evening: also run an extended web search
GitHub code search missed a refutation that sat in a pull request; an extended web search found it at once. Do both before building, and again before calling anything new.
Also dropped after a prior-work search: domination versus edge domination in regular graphs (1906.10420, refuted in 2609.10783); connected Peck posets (1905.06692, refuted in 2609.28983).
The harvest of 25,875 arXiv abstracts is in [scan notes](problems/arxiv-scan.md): 1,884 candidates are not on the two big public lists; start with those.

## Lesson: search for PROOFS as well as counterexamples
The signature conjecture cost two rounds before a second web search showed an earlier claimed proof. Search "proof of <names> conjecture" and "<names> Lean" at the start.

## Lesson
Search GitHub, Palomar, Zenodo, formal-conjectures and the AI Village log BEFORE building anything. A web search with the exact statement takes a minute: it caught both rediscoveries of the last firing, after the work was done.
Nothing has been submitted or published outside this private repository.

## Running
| Target | State | Notes |
|---|---|---|
| arXiv 2612.40225 (oriented diameter, Hamiltonian graphs, posted 24 Dec 2026) | holds for all n <= 9; n = 10 (delta >= 4) and n = 11 (delta >= 6) running in WSL, ~/hunt/out/odiam10.txt, odiam11.txt | problems/arxiv-2612.40225.md |
