# Changelog

## Unreleased
- Paper and site: a new method figure (Figure 1, `docs/figures/framework.svg`, drawn by `docs/figures/draw_framework.py`; the
  palette draws on Chen Liu's figures4papers) with a new caption, replacing the detailed figure, which is kept as
  `docs/figures/framework-detailed-light.png` and `-dark.png` (`draw_framework_detailed.py`). The paper's header follows the
  COLM author block, with Code, Dataset and Website lines below it.
- Citation: the project page carries Google Scholar `citation_*` tags (title, author, affiliation, date, PDF) and
  serves as the paper's landing page; `/paper/` stays a redirect to the PDF. `CITATION.cff` gives `@misc` in GitHub's
  "Cite this repository", matching the README. Every citation (README, site, CITATION.cff, the dataset card) now
  links to the project page rather than straight to the PDF. The paper's header links the dataset beside the code. Package version 0.2.0 as in `pyproject.toml`.
- Registry at 138 entries (35 false, 5 proved, 76 open, 22 dropped). New refutation: Theorem 5.8 of Alali, Rani, Mir
  and Nisar (AIMS Math. 2026), λ₂/λ₁ → 1 for uniform caterpillars, is false: λ₂/λ₁ < 95/98 for every P_m ∘ K̄_ℓ with
  m ≥ 5 and ℓ ≥ 1 (section 6 of `notes/caterpillar-brouwer.md`, `verify/recheck_caterpillar_58.py`, section 7 of
  `verify/check_dl_brouwer.py`, RESULTS.md section 14, a site row). Nothing earlier found.
- New open entry: the Bailey–Stevens conjecture on uncoverings by spanning trees (arXiv 1012.2928) holds for every
  graph with λ ≥ 2 on at most 7 vertices and for the Petersen, cube and Wagner graphs (`src/ubb/search.py`).
- Tang–Wang Conjecture 1.6: 1,230 seeded restarts through the Euclidean form of Proposition 4.3 for s ≤ 10, no
  violation (`src/lorentzian/euclidean_search.py`, `euclidean_table.py` and its log).
- Multiplicative Merino–Welsh: the 8-vertex run is complete (35,101,299 multigraphs), and 2,807 unicyclic-based
  8-vertex multigraphs outside Chen's theorem with 5 or 6 extra edges hold (`src/merinowelsh/unicyclic8.py`).
- Credits: others' work on A245211 and A245212 (`problems/oeis-conjectures.md`); the table row of arXiv 1009.5970 in
  `problems/arxiv-scan.md` no longer runs into the proof below it.
- Sweep of 30 Dec 2026 recorded in the registry (136 entries: 34 false, 5 proved, 75 open, 22 dropped). The generalized
  Kriesell conjecture (Conjecture B of arXiv 2612.38255) is refuted, found first by Zheng and Sun; new page
  `problems/generalized-kriesell.md`, check `verify/check_generalized_kriesell.py`, and a site row for the three
  5-regular minimally 2-tough graphs on 12 vertices. Five open entries with their checked ranges (arXiv 2612.27709
  Question 8.7, 2612.24444 Conj. 1.6, 2612.45132 Conj. 1.1, 2612.43547 Conj. 1.2, 2612.35997 Conj. 2) and one dropped,
  2612.08962 Conj. 5.5, proved by others. README and paper counts updated.
- README rewritten in a plain research-repository layout (links, intro, getting started, structure, citation,
  license), without the header image, image buttons or figure; the unused images and their drawing code removed.
- Site: a drawing for every result row (25 added): the counterexample where there is one, otherwise the object the
  result is about. The Caporossi and Belhaiza rows now show Pending, as the registry already did.
- Paper: 33 conjectures false, 27 of them refuted first by others.
- Cameron–Mol note: the rings R(6,3), R(5,4), R(4,5) and R(7,3) rechecked by the separate matrix-tree program, which
  agrees exactly; the acknowledgement now says which values rest on one program.
- Cameron and Mol's Conjecture 1.2 (arXiv 1911.05794): a 4-regular counterexample on 15 vertices, three copies of K_5
  minus an edge joined in a ring, against 22 for Nistal's square of the 22-cycle. New note
  `notes/cameron-mol-necklace.md` and check `verify/check_cameron_mol_necklace.py` (two exact methods); rings of K_m
  minus an edge are counterexamples of degrees 3 to 6, and the squares of cycles for every n from 22 to 70
  (`src/subtree/frontier.py`). The entry is refuted again, as the smallest known.
- Dahlberg–She–van Willigenburg trees: the published check went to 21 vertices (Li, 2025), not 12; corrected
  everywhere. VNS 17 Theorem 2.3: a 2023 paper writes the comb index with the n + 2 value, now cited.
- Credit corrections from a prior-work audit (see docs/corrections.md): cops and attacking robbers, the VNS17 α + λ₁
  equality case, semicharacters of class at most 2, the OEIS A394407 proof, AutoGraphForge 45b157e7 and the (29, 8)
  partition family. Earlier claims cited on the BHS bounds 44 and 46, 3-dynamic colouring and Dupuis–Wagon pages.
- Site: byline with the author and affiliation; buttons Code, Dataset (Hugging Face), Paper (in progress) and
  Contribute; the paper's abstract below the figure; the captions at the ends of sections and the lead paragraph removed.
- The registry is also a Hugging Face dataset, vnahata/open-search-counterexamples (129 conjectures with status,
  credit, searched ranges, witnesses and check commands).
- Cameron and Mol's conjecture (arXiv 1911.05794, Conjecture 1.2, open here) was disproved by J. Nistal on 29 Dec 2026:
  in the square of the 22-cycle every added edge lowers the mean subtree order. A separately written matrix-tree count
  (`src/subtree/cycle_square.cpp`) reproduces every count in that note; no circulant to 18 vertices is a
  counterexample (`src/subtree/circulants.cpp`). The entry is now dropped as settled by others.
- Project page: results that others also published are marked "Also found by others", and the rows no longer carry
  the tag saying what each result rests on (the status line of each note still says it).
- Project page rows carry no type labels (proof, smaller example, wrong equality case, range checked and the rest);
  the tabs already sort them. Left: "Also found by others", "Partly implied by other work" and "Withdrawn by its authors".
- Project page wording: the caption and the trust section now say that some results were also found by others, who
  are credited wherever the result appears, instead of saying who was first.
- Graffiti.pc 436c was proved first by Gemini 4 Argon (AI Village extremal-combinatorics-lab, 1 Dec 2026), found by
  rechecking that site after DeLaVina's pointer; now marked proved first by others, so none of our seven Graffiti.pc
  proofs is first. CCF Conjectures 3 and 6 hold on all 1,006,700,565 connected graphs with 11 vertices (log).
- How far to trust the results, shown everywhere: a new page `docs/trust.md` (what the checks cover, what they cannot
  rule out, how corrections work) and a public `docs/corrections.md` listing every change of credit with its date and
  who pointed it out. Each result on the project page now has a tag saying what it rests on (Lean, hand proof,
  computation, or an uncertified solver), from the new `registry/checks.yaml`; each note opens with a generated status
  line (review, what it rests on, earlier work and when it was last searched). The project page has a new section,
  the README and the notes index link to the page, and the paper's closing section says that the checking code was
  written with AI help, that most refutations proved to have been published first, and that corrections are public.
- Paper: counts updated to 129 conjectures examined, 32 false, 26 of them refuted first by others.
- WOWII 425e is already known: E. DeLaVina, who maintains the list, confirmed our counterexample and family on 29 Dec
  2026 and pointed to Gemini 4 Argon (AI Village extremal-combinatorics-lab, 7 Dec 2026), who found the minimum order
  12 first with an isomorphic graph. Novelty, note (abstract, new section 4, reference 2), problem page, RESULTS,
  site row (pill, Confirmed), findings row, STATUS updated; the headline stays.
- Gao (MATCH 93, 2025) Conjecture 4.1, on a topological index plus its reciprocal over trees: refuted first by
  richcfno1 (GitHub formal-math-studies, 20 Dec 2026, Lean). Added as already-known with `problems/gao-reciprocal-index.md`
  and `verify/check_gao_reciprocal.py`: the ABC index satisfies the hypothesis at every order from 5 to 9 and breaks
  the conclusion (14/sqrt 3 < 6 sqrt 2 at n = 5).
- Two AutoGraphiX results are already known: the AI Village project (gitlab.com/ai-village-agents/village/
  graffiti-verification) refuted VNS 19 Conjecture 4 (R * a, double comets; 9 Sep 2026) and the three Table 8 rows
  of the 2013 survey (radius over remoteness, radius and Randic index; thesis Conjectures A.355, A.361, A.363; 15-16
  Sep 2026) first, with the same graphs. Moved from the headline results to the findings and credited in the notes;
  our tree search to 29 vertices for R * a stays as a record. The bound on average distance (Conjecture 3.3) is
  unaffected.
- Distance energy (CCF Conjecture 5) is already known: Omar (GitHub omar7550/ml-optimization-frontiers, 7 Dec 2026)
  refuted it first with the same graphs. Moved from the headline results to the findings, credited in the note; our
  exhaustive search to 11 vertices stays as a record.
- A refutation of Conjecture 5 of Caporossi, Chasset and Furtula (distance energy, GERAD G-2009-64): the upper bound
  4n(n^2 - 2m - n)/(n^2 - 2m) for (n-2)(n-3)/2 <= m <= n(n-3)/2 fails at every order from 5 to 10, e.g. a clique K6
  with a vertex joined to four of its vertices and a two-edge tail has ED = 28.67 > 360/13 on 9 vertices and 21
  edges. Exhaustive to 10 vertices; exact check. Note `notes/ccf-distance-energy.md`, check
  `verify/check_ccf_distance_energy.py`.
- Jovovic-Koledin-Stanic tree spectral gap conjecture: now settled by others (Cai, Chen and Zhang, arXiv 2610.02913,
  n >= 200; J. Nistal, conjecture-lab, 21 <= n <= 199, unrefereed); our check to 26 vertices stays as a record.
- Table 9 of the 2013 AutoGraphiX survey: the kites named as maximisers of q1/a and q1 * rho are wrong (Ki(9, 5) beats
  Ki(9, 4) for q1/a, exact), but Zixuan He and J. Nistal refuted both first; marked already-known. The q1 * pi entry
  now credits Nistal for the maximiser clause of Hansen-Lucas Conjecture 22; our 10-vertex graph remains the smallest
  counterexample to its finite-order inequality.
- A refutation of Conjecture 4 of Aouchiche, Hansen and Zheng (VNS for extremal graphs 19, MATCH 2007), that R * a
  (Randic index times algebraic connectivity) is least for a balanced double comet from 10 vertices. On 37 vertices
  the double comet DC(8, 7) has 0.1221867, below every balanced double comet (best 0.1222091) and the path; also at
  48 and 55 vertices. For 10 to 13 vertices the path is below every balanced double comet, and at 10 vertices it is
  the only minimiser over all connected graphs. Note `notes/vns19-randic-algebraic-connectivity.md`, check
  `verify/check_vns19_randic.py`, search `src/agx/`.
- Theorem 2.2 of VNS 17 (Aouchiche et al., 2009), repeated as Theorem 4.8 of the 2013 survey: the bound on
  alpha + lambda1 holds, but for every n = 3k + 2 two complete split graphs attain it, S(n, 2k+1) and S(n, 2k+2), both
  with value 4k + 2; the theorem names one. Record `problems/vns17-theorems.md`, check
  `verify/check_vns17_alpha_index.py`. Theorem 2.3 of the same paper (lambda1 - beta) is attained by no graph as
  printed; with 2 pi/(n + 2) in place of 2 pi/(n + 1) the comb attains it, the unique minimiser up to 8 vertices.
- The Table 9 bound q1 * pi <= 2n - 2 of the 2013 AutoGraphiX survey (Hansen and Lucas) fails first at 10 vertices
  (ICQRDitlW, q1 * pi = 18.017 > 18), and holds to 9. Zixuan He refuted it first (Zenodo 10.5281/zenodo.25039169,
  Ki(13, 6)); marked already-known. Check `verify/check_agx_q1_proximity.py`, record `problems/agx-survey-2013.md`.
- A refutation of Conjecture 1.1 of Belhaiza, de Abreu, Hansen and Oliveira (VNS for extremal graphs XI, 2005): the
  graphs of least algebraic connectivity for given order and size are not all path-complete. For 7 vertices and 8
  edges, two triangles joined through a middle vertex have 2 − √3 ≈ 0.2679, against 0.2765 for the only
  path-complete graph. All graphs to 10 vertices give 10 failing pairs (n, m) and 5 ties. The case m = n + 1, n ≥ 9
  already follows from Shao, Guo and Shan (2008), so the result is marked smallest-known. Note
  `notes/belhaiza-algebraic-connectivity.md`, record `problems/belhaiza-algebraic-connectivity.md`, check
  `verify/check_belhaiza.py`, search `src/algcon/`.
- Graffiti.pc proofs: 343, 397c and 412b were proved first by others (Gebendorfer, filed with formal-conjectures in
  October 2026; levzzz5154 in November), and 412d was proved first by Gebendorfer, not on Palomar. Of our seven
  proofs only 436c is new; the rows on the site and in RESULTS.md now say so. 232 and 325 (no counterexample from us)
  were proved by vjdad4m in November.
- Two new refutations of conjectures listed as open in the 2013 AutoGraphiX survey (Aouchiche, Caporossi, Hansen and
  Lucas, GERAD G-2013-12), with a note (`notes/autographix-survey.md`), a search record
  (`problems/agx-survey-2013.md`) and a check (`verify/check_agx_survey.py`). Conjecture 3.3, an upper bound on average
  distance in terms of order and minimum degree, fails for every minimum degree from 6: two copies of K7 joined by an
  edge have average distance 25/13 > 171/91, and the survey's own extremal graph exceeds the bound from degree 6. In
  Table 8, the odd-order bound r/rho <= 2 - 4/(n+1) fails at 9 vertices (12/7 > 8/5) and for an infinite family, and
  the odd-order bounds on radius minus and over the Randic index fail for every odd n >= 5. Totals: 25 refuted, 8 new.
- Theorem 5.6 of Alali, Rani, Mir and Nisar: A. Kolumum Raja (hexagonmath 2612.10704, 29 December) refuted it
  independently about 15 hours after our note; credited in the note, problem page and registry.
- AutoGraphForge: 19 of our 158 refuted statements, all from the second round, had been refuted first by M. Llorens
  Giménez (graffiti-counterexamples, Zenodo 10.5281/zenodo.24862411, early December 2026). The earlier search compared
  statement identifiers, which that release computes differently; comparing the statements found them. They are marked
  † in the note and the search record. The other 139 have no earlier refutation that we know of.
- Staleness audit of every public page against the registry: corrected ranges and counts on the project page, README
  and RESULTS.md; settled entries are no longer called open; partial results by others added to eight problem pages.
- Two refutations listed as new were found first by others, so they are now marked refuted first by others, with
  credit on the notes, problem pages, registry, RESULTS.md and the project page: Jia and Song's remoteness conjecture
  (Gebendorfer, Zenodo, 22 August 2026; Martin Venti, Zenodo, 8 September 2026) and Conjecture 6.4 of Acharya, Jiang
  and Zhang (Hu, Zenodo, 11 December 2026). Hu also has a connected counterexample on 16 vertices, checked here from its
  characteristic polynomial; the median note no longer says the connected case is open. Totals: 23 refuted, 6 new.
- Graffiti.pc 318, 412d and 418b were proved by others before our proofs; they now have their own row, marked proved
  first by others. Ireland's hexagon preprint 2612.07619 (25 December) found our smallest unimodality counterexamples
  independently a day later and claims proofs of Conjectures 4.16 and 4.17 of Smith, which are no longer listed as open.
- A recheck of every open entry against hexagonmath.org, the Palomar registry, lean4human, open-math-agents and
  solved-conjectures found 14 settled by others since we listed them, among them Seymour's second neighbourhood
  conjecture (proved) and the Jünger–Reinelt–Pulleyblank conjecture (disproved for s >= 53868). They are dropped, each
  with the credit on its problem page. Nine more are partly settled; their prior work now says what remains.
  Registry: 23 refuted, 5 proved, 67 open, 19 dropped.
- Erdős Problem 149 page: it no longer says no exhaustive small-graph check was published. James-Software/erdos-149
  (November 2026) excludes minimal counterexamples on at most 17 vertices; the page credits it and adds our checks of
  all connected 4-regular graphs on 15, 16 and 17 vertices.
- The Strong Target Conjecture for graph pebbling (arXiv 2112.09753) is no longer listed as open. William Lundberg
  disproved it in December 2026 with a 92-vertex graph and a Lean 4 proof (hexagonmath.org/2612.08613), as reported in
  issue 1. The registry entry is now dropped with his result, and the problem page credits him.
- The Erdős research log records the #699 search to n = 10^9, the exact Erdős–Sárközy SAT checks, the F_k climbs and
  the #137 search.
- The paper says which existing tools the framework is built from. The paper's web address now opens the PDF directly.
- The paper is now the COLM preprint version: the same text in the COLM template, with the framework figure and
  author-year citations (`paper/nontheorems.tex`, `references.bib`, `preprint.sty`, `preprint.bst`, `paper/figures/`).
- The project page's buttons are now Code, Paper and Contribute; Notes and Conjectures are gone.
- The overview paper cites OpenProblemBench: Counterexample (arXiv 2612.38824). The Paper button on the project
  page now opens the PDF.
- The project is now called "An Open Search for Counterexamples with AI", the paper's title, instead of Nontheorems:
  on the project page, the README header, CITATION.cff and the link preview. The repository, its address and the
  Python package keep the name `nontheorems`.
- A new logo: the project page and the paper page use it as their tab icon and phone icon (`docs/figures/logo.png`,
  turned into the page icons by `docs/figures/make_favicon.py`).
- Each counterexample that others found first now has its own picture on the project page (the graph, the cellular
  automaton, the tableau shape or the sequence), drawn from `site/data.js` through a `pic:` field in `registry/findings.yaml`.
- Every result that others refuted or proved first is now listed: on the project page, under its tab and marked
  "Refuted first by others" (or "Found first by others", "Proved first by others"), and in a generated "Found first by
  others" table in RESULTS.md, which replaces the hand-written one. The rows come from `registry/findings.yaml`
  (`first: true`; `site: false` where the page already has a hand-written row).
- A new review status, Not contacted, for results whose authors nobody has written to; Pending now means the authors
  have been written to and have not answered.
- The README no longer has a results table; it links to the project page, which holds the full list.
- Prior work found on Zenodo (28 December): the caterpillar theorem (Alali, Rani, Mir and Nisar, Theorem 3.2), the
  distance signless Laplacian conjecture (Alhevaz, Baghipur, Ganie and Pirzada) and the distance Laplacian analog of
  Zhou, Wang and Chai had all been refuted in Zenodo preprints by Zhang, Eriksson, Barlas and Besevic, posted 28
  November to 8 December 2026. The three are now listed as refuted first by others, with credit in the notes, the
  problem page, the registry, RESULTS.md, the README and the project page. The triage playbook now searches Zenodo
  and the works citing each source paper.
- New: Theorem 5.6 of the same caterpillar paper, a bound λ₁ ≤ cn with c < 2.2, is false. The 10-vertex comb has
  λ₁ ≥ 33 > 22, and combs on n vertices have λ₁ ≥ n²/4 + n − 2 (`verify/check_dl_brouwer.py`, section 5 of
  `notes/caterpillar-brouwer.md`, RESULTS.md section 11). Theorem 5.8 (λ₂/λ₁ → 1) disagrees with computation; Table 1
  of the paper uses (r+2)/3 for the binomial coefficient.
- Totals then 114 entries and 23 refutations, 8 of them new (now 6; see the first item); the overview paper says so.
- OEIS A403966: S. Kapre posted the same witness on Zenodo on 26 December, two days after ours; noted in the registry.
- An overview paper, *An Open Search for Counterexamples with AI* (`paper/`), with a page on the project site. The README, the project page and CITATION.cff now ask readers to cite it.
- New introductions on the project page and in the README, and a shorter repository description.
- Review statuses carry a coloured symbol: a clock for Pending, a green check for Confirmed, a blue check for
  Acknowledged.
- A Review column in the README, RESULTS.md and project-page tables and on the certificate pages: Pending, or what
  an author has said (the caterpillar theorem is confirmed by its authors; the r-good extension is acknowledged). It
  comes from a `review` field on each headline entry and findings row. On the project page, What we found now shows
  only the short mathematical statement (a new `val` field for the findings rows).
- Second distance eigenvalue (arXiv 1805.09661, Problem 4): the odd-order near misses are K_{a,a+1}, which has
  diameter 2; graphs of diameter at least 3 near complete bipartite graphs stay below the bound
  (`src/remoteness/d2_families.py`).
- The project page has a tab icon, a small graph in white on blue (`docs/figures/make_favicon.py`).
- Every note, the notes index and the README end with a line asking readers to star the repository; `validate` checks that each note keeps the line. The author responses now also appear in the
  README results table and on the project page.
- Author responses: Alali, Rani, Mir and Nisar confirmed the caterpillar counterexample and have submitted a
  corrigendum, tracing the error to a result from Zhou, Wang and Chai (2025); Maji, Chahal and Patel plan to acknowledge
  the r-good primes extension. Recorded in the notes, the problem pages, the registry and RESULTS.md.
- Cazenave's C21s (energy at least n - 1 + minimum degree for non-singular graphs): K_n minus every graph with at most
  8 edges up to 40 vertices, complements of unions of small graphs, and annealing (`src/spectral/c21s_structured.py`).
  Only K_n reaches equality.
- Liu, Sun and Das, Conjecture 5.1: even orders 12 to 20 by joins of cliques, every one- and two-edge change of the
  conjectured graph, and annealing (`src/spectral/ng_sum_structured.py`). Nothing below the conjectured value.
- Oriented diameter of Hamiltonian graphs (arXiv 2612.40225): exact values for chains of near-cliques to 26 vertices and
  for every degree-preserving edge switch of the tight ones (`src/orientdiam/families.py`). No counterexample.
- Barrett, Evans, Hall and Kempton, Conjecture 1: twin blow-ups of every 4- to 7-vertex template, up to 200 vertices,
  with random and locally optimised class sizes (`src/laplacian/bekh_blowup.py`). No violation.
- The median-eigenvalue verify script has a second exact check that builds both graphs by hand and uses no graph library.
- A note for the median-eigenvalue counterexample, written like the others (`notes/median-eigenvalues.md`, figure from
  `notes/figures/draw_median.py`), and a row for it in the results tables and on the project page. The links from the
  results table and the certificates to sections of RESULTS.md now use GitHub's actual heading ids, and `validate`
  checks them.
- Mean subtree order (arXiv 1911.05794, Conjecture 1.2): K_n minus a perfect matching, the closest graph at small n,
  and ten other near-complete families checked to 16 vertices (`src/subtree/near_complete.py`). Some edge always
  raises the mean; the best gain shrinks smoothly (0.0034 at 16 vertices). No counterexample.
- Correction: Aouchiche–Hansen Conjecture 5.3(b) fails at n = 4, where the star K1,3 has second largest distance
  Laplacian eigenvalue 7 and the path 6. The note and the problem page said the inequality holds from n = 4; the search
  output had shown the star, and we misread it. It holds from 5 to 11 vertices. `verify/check_ah_dl2.py` checks n = 4.
- New counterexample: Conjecture 6.4 of Acharya, Jiang and Zhang (arXiv 2603.27434), median eigenvalues under an
  average-degree bound, fails for 63/13 <= d < 5. The disjoint union of the Petersen graph and the 4 x 4 rook's graph
  has 26 vertices, average degree 63/13 and lower median eigenvalue -2, beyond sqrt(50/13). Copies of the two graphs
  give a family. `verify/check_median_union.py` (exact).
- A library of 124,240 structured graphs up to 120 vertices (`src/structured/library.py`: the House of Graphs
  collection to 18 vertices, families, products, coronas and derived graphs) and a screen of 24 open spectral and
  distance conjectures on it (`src/structured/screen.py`). Monte Carlo estimates of pdim_m for
  families up to 100 vertices (`src/pdim/pdim_mc.py`): the cycle stays the smallest.
- All searches stopped on 27 December for a pause, and recorded as far as they got: near-regular tournaments of order
  12, 76 of 128 parts, all decomposable; Merino–Welsh multigraphs on 8 vertices, 3 of 4 parts, no violation; the
  cubic graphs on 24 vertices, the Wenger SAT search and the Lorentzian searches for s = 3 and 4 ended without a
  result. Brankov–Hansen–Stevanović bounds on every connected graph with 12 vertices and maximum degree at most 4:
  bounds 44 and 46 hold, and 27 bounds fail there, five of them for the first time.
- Dahlberg–She–van Willigenburg conjecture: every tree with 24 vertices is checked as well (13,224,666 with maximum
  degree 4); none with maximum degree 4 or more is e-positive.
- Five new notes, written as short papers like the first nine: the 30-vertex cubic graph without a 9-partition, the
  13-vertex graph for Cops and Attacking Robbers, the r-good primes from 61 to 397, the two Aouchiche–Hansen equality
  cases, and the star in Theorem 3.2 of Lin, Das and Wu. The other findings now link to them. Figures from
  `notes/figures/draw_round2.py`. `src/spartition/spart.c` builds with `-DWIDE` for graphs with up to 127 edges.
- A shorter README: the introduction, the results table, one command to check them, and a map of the folders. The
  methods and the command line moved to `docs/methods.md`, the other findings to RESULTS.md only. Short guides for
  `problems/`, `registry/` and `src/`.
- New smaller example: a cubic 2-edge-connected graph on 30 vertices with no partition of its edges into connected
  9-edge pieces, the ring of three blocks from Barát, Blázsik, Máčajová and Mazák (arXiv 2612.40746), whose own
  construction for 9 has at least 198 vertices. `src/spartition/` (three programs) and `verify/check_spartition.py`.
- New checks without a counterexample: the Jünger–Reinelt–Pulleyblank conjecture on every 3-edge-connected graph to
  10 vertices; the multiplicative Merino–Welsh inequality on multigraphs to 7 vertices (`src/merinowelsh/`); Erdős
  Problem 149 now complete at 14 vertices (646,541,804 graphs).
- Project page redone in its original style: one Results table with tabs (counterexamples, smaller examples, equality
  cases, proofs, checks taken further) generated by `python -m nontheorems tables`, a shorter introduction, captions
  under each section, and no footer. No icon. A new link preview, drawn by `docs/figures/make_preview.py`. Phones show
  the desktop page scaled to the screen width, with no separate phone layout.
- Progress, all without a counterexample: Erdős Problem 149 at 14 vertices, 6 of 8 parts (481,927,985 graphs); near-regular
  tournaments of order 12, 35 of 128 parts; the Lorentzian search for s = 2 tops out at R = 3.667 against the bound 4;
  the 1,448 snarks on 22 vertices recounted through nauty's own filters.
- New target: Tang and Wang's Conjecture 1.6 on bounded ratios of Lorentzian matrices (arXiv 2612.38194), through
  their equivalent form C(u_s) = 2^s. `src/lorentzian/search.py` reaches 2 from below for s = 1.
- Results standardized. The non-counterexample findings live in `registry/findings.yaml`, and `python -m nontheorems
  tables` writes them into README.md, RESULTS.md and the project page, so the three cannot drift apart. RESULTS.md has
  one structure: Counterexamples, Other findings, Refuted first by others, Searched without success, Claimed proofs
  tested, each a table where the content is a list.
- Snarks of girth ≥ 4 to 24 vertices; new target, the Song et al. conjecture on r-dynamic colourings of planar graphs
  (all planar graphs to 11 vertices). RESULTS.md lists the new named searches and the cops result; the project page's
  counts updated (109 conjectures tracked, 76 open beyond those listed).
- Cops and attacking robbers (arXiv 2612.35905, Question 7.2): a 13-vertex graph with c = 2 and cc = 4, one vertex fewer
  than the paper's example; no graph on 11 or fewer vertices has cc ≥ 4, so cc = 4 first occurs at 12 vertices. Exact
  solvers in src/cops/, each value confirmed by an independent second solver.
- New targets in December arXiv papers: the Dupuis–Wagon conjecture on Hamilton paths in vertex-transitive graphs
  (problems/dupuis-wagon.md, 1,409 graphs to 306 vertices, a SAT second proof for every failure) and locally irregular
  colourings of snarks (all snarks of girth ≥ 4 to 24 vertices). DSvW trees to 23 vertices.
- Issue forms for suggesting a conjecture and for checking or disputing a result, a "Check a result" section at the
  top of CONTRIBUTING.md, and four more repository topics.
- Grünbaum Γ(12; 2) empty; local irregularity (doubled) and the D-colouring conjecture hold on every connected graph
  with 11 vertices; Lew's Conjecture 7.1 holds on every graph with 10 vertices.
- New page problems/formal-conjectures-picks.md: five open statements from google-deepmind/formal-conjectures, with
  exact searches in src/formalconj/. New sections for arXiv 2612.30124 and 2612.40405 in problems/december-2026.md.
- The project page (site/index.html) rebuilt: the goal, how the framework works, all results together, the conjectures
  still open with the range checked, how to run it, and how to contribute. Its graphs come from
  docs/figures/make_site_data.py.
- Lew's extensions of Brouwer's conjecture: no counterexample on every complex with 6 vertices (r = 2, 3), every graph
  with 9 vertices, or every cograph to 16 vertices. The 10-vertex graphs are queued.
- All nine notes rewritten as short papers: a title naming the counterexample, an abstract with the numbers, the
  conjecture as a numbered display, Proposition 1 with a proof (by hand for eight of the nine), verification in an
  appendix, acknowledgements, and references in AMS style from the publishers' records. The validator now enforces
  this layout. Consolidation: loose search code grouped into folders, every search and check linked from its page,
  RESULTS.md in the front page's order, contributor docs moved to .github/ and the verify guide to docs/. A project
  page in site/index.html.
- Caterpillar and Jia-Song pages rewritten as short papers (abstract, numbered sections, Proposition 1 with an exact
  proof, verification in an appendix, acknowledgements). Local queue: order-256 perfect-basis cases parked (all
  earlier ones timed out); Lew's searches moved from Colab to the local queue.
- All nine reader pages now share the caterpillar layout: the result in the opening lines, a captioned figure, a
  numbered claim with its values on one displayed line, centred tables, a short tested check script, and references.
  The 425e page now says its K_{m,m,m} family fails for m >= 5. Template and AGENTS.md rule 8 updated.
- Lew's Conjecture 7.1 holds on every cograph to 13 vertices (exact integer spectra), the class that contains
  all its equality cases on 8 vertices.
- New target: Lew's extensions of Brouwer's conjecture (arXiv 2508.04209), Conjecture 1.5 for simplicial complexes and
  Conjecture 7.1 for graphs. No counterexample on 5-vertex complexes, graphs to 8 vertices or threshold graphs to 18.
- AutoGraphForge check: the page now gives the command that builds the exact double Roman domination solver, and
  without it the script lists the five statements that need it instead of reporting them as failures (all 45 confirm
  with the solver).
- Lužar–Soták 2-homogeneous colourings: all 7,319,447 connected cubic graphs on 22 vertices; none needs 5 colours,
  and exactly one bridgeless graph has no such colouring (the K₄ construction).
- Balister–Győri–Schelp: s = 6 with 8 distinct values, s = 7 with 4 to 7 and s = 8 with 3 and 4, no request list without a matching.
- Foley–Hoàng–Merkel: a quarter of the connected (claw, net)-free graphs on 13 vertices, all e-positive.
- D-colouring: the Python recheck agrees on all 11,117 connected graphs on 8 vertices; `dcol` now reports a graph
  whose search passes the node limit as UNDECIDED instead of stopping the run.
- Overfull conjecture: holds for every connected graph on 11 vertices (1,006,695,041 with Δ > n/3; each one either
  has an overfull subgraph or is Δ-edge-colourable).
- Laplacian radius bounds 44 and 46 hold on all 4-class path and star equitable partitions with entries ≤ 8 (1.7 × 10⁹
  each); no proved bound is violated. D-colouring holds to 10 vertices; the total local irregularity conjecture to 10.
- N2b (LE ≥ 2(n − α), arXiv 2611.03879) studied in depth: clique chains are safe by Ky Fan's inequality, all threshold
  graphs to 20 vertices and complete multipartite graphs to 60 hold, and every 1- or 2-edge edit of an equality graph
  raises the slack by at least 1.2. Overfull conjecture: half of 11 vertices clean.
- Balister–Győri–Schelp conjecture (`src/bgs/bgs.c`): every request list with at most 7 distinct values at s = 6
  (one per GL(6, 2)-orbit) and at most 3 at s = 7 has a matching; this is a range where the known bound on distinct requests says nothing.
- No counterexamples in new runs: DSvW trees to 22 vertices; forest cuts at 12 vertices (minimum degree ≥ 4, at most
  29 edges, 315,712,480 graphs); domination game 1/2-conjectures on every graph to 11 vertices (one order past the source).
- D-colouring conjecture (arXiv 2606.06831, rainbow diamonds, `src/colouring/dcol.c`): holds for every connected
  graph to 9 vertices; exact index cross-checked by a second program; 10 and 11 queued.
- Homogeneous colourings of cubic graphs (Lužar–Soták 5.1, 5.2): to 20 vertices none needs 5 colours. A new bridgeless
  exception was found on 22 vertices and confirmed by a second program. The 10-, 16- and 22-vertex exceptions with a
  2-edge cut are explained: they are K₄ with 1–3 triangle edges replaced by a prism gadget that forces its ends apart.
  Chaining and nesting the gadget do not give an infinite family (`verify/homogeneous_gadget.py`).
- λ₂(D) ≤ n/2 − 2 holds on all 1,006,700,565 graphs on 11 vertices, and the signless Laplacian Brouwer bound on all
  1,018,997,864 graphs on 11 vertices; Grünbaum Π(11; 2) is empty; no minimally tough
  chordal graph on 12 vertices.
- Domination game 1/2-conjectures (`src/domgame/gamedom.c`): exact minimax, reproducing the source's equality counts; both hold to 9 vertices.
- Local irregularity conjectures, total and doubled (`src/colouring/liri.c`): hold for every connected graph to 9 and 10 vertices.
- Lužar–Soták problems on 2-homogeneous colourings of cubic graphs (`src/colouring/homcol.c`): least colours or none, for every connected cubic graph to 16 vertices; none needs 5.
- Grünbaum's conjecture on longest cycles and paths (`src/longpath/grunbaum.c`): Π(10; 2) and Γ(11; 2), the first open orders for k = 2, are empty; the k = 1 control finds the Petersen graph.
- Minimally tough chordal graphs (`src/tough/`): a chordal graph generator, checked against OEIS A058862, and exact toughness; no counterexample to Conjecture 1.2 of arXiv 2210.00383 to 11 vertices.
- Barrett–Evans–Hall–Kempton conjectures on algebraic connectivity (`src/laplacian/bekh.c`): both hold for every connected graph to 11 vertices.
- Forest cut conjecture of arXiv 2409.17724 (`src/forestcut/fcut.c`): every connected graph to 10 vertices with fewer than 3n − 6 edges has a forest cut.
- Thomassen's chord conjecture, Harvey's conjecture and Zhan's conjecture (`src/longpath/zhan.c`): a subset dynamic program over path vertex sets; all hold for every 2-connected graph to 9 vertices.
- The four open TxGraffiti conjectures of arXiv 2507.17780 (`src/txgraffiti/txg.c`): exhaustive search rediscovers the friendship graph F₄ against Conjecture 4; all four turned out to be settled by others already.
- Dahlberg–She–van Willigenburg conjecture on trees: exact e-expansions by counting cuts with a tree dynamic program (`src/chromsym/treepos.c`); no tree of maximum degree 4 is e-positive to 17 vertices (12 in 2020).
- Foley–Hoàng–Merkel conjecture: a generator for connected (claw, net)-free graphs and exact e-expansions of chromatic symmetric functions (`src/chromsym/epos.c`); all e-positive to 11 vertices, two beyond the 2019 check.
- Laplacian spectral radius from local degrees: the two still-open bounds of Brankov, Hansen and Stevanović (2006),
  with an exhaustive checker for all 68 (`src/laplacian/bhs.c`) and an equitable-partition search (`src/laplacian/eqp.c`)
  that rediscovers 30 known refutations as a control.
- `nontheorems/worker.py`: a folder-queue worker (standard library only) that runs shell jobs dropped into a shared
  folder, such as a Google Drive folder mounted in Colab, and copies their output back. Extra capacity beside the local
  queue.
- New counterexample candidates (exact checks, unreviewed): Jia and Song's 2018 Conjecture 3.8 (remoteness plus the second
  distance eigenvalue) fails from 5 vertices and for two infinite families; the Brouwer-type conjecture for the distance
  signless Laplacian (Alhevaz, Baghipur, Ganie, Pirzada 2021) fails from 6 vertices; Theorem 3.2 of Alali, Rani, Mir and
  Nisar (AIMS Math. 2026) fails for the 10-vertex comb; the distance Laplacian Brouwer analog fails for P4 as quoted.
- Equality cases misstated: Aouchiche–Hansen ecc − ρ (path, not cycle, for odd n), Conjecture 5.3 of their distance
  Laplacian paper (a spider ties P5), and Theorem 3.2 of Lin, Das and Wu (the star meets the bound).
- Searches with no counterexample: Brouwer's conjecture (annealing to 40 vertices), Seymour's second neighbourhood
  conjecture (annealing to 60), the 1-2 conjecture (11 vertices), total colouring and overfull (10), Erdős Problem 149 at
  Δ = 4 (13), the distance antimagic and square-energy conjectures (11), Erdős 64 and 1082 small cases, Forsgård–Shapiro,
  A402360 (r ≤ 14), the signless Laplacian Brouwer bound of arXiv 2609.31355 and arXiv 1805.09661 Problem 4 (9 vertices),
  Mojallal's eigenvalue-sum bound and the pineapple (arXiv 2609.06442, 9 vertices), the induced-subgraph bound of
  arXiv 2610.29048 with its equality cases (8 vertices), Geneson Question 8.6 (10 vertices).
- New target: the DeLaViña–Waller conjecture (2008) on Wiener index and diameter; holds on all graphs with 7 and 9
  vertices, all graphs on 11, sparse graphs to 15 and all trees to 21 (`src/wiener/`).
- Perfect restricted s-bases: many more groups settled negatively; several order-256 cases undecided at 3 hours.
- README table and RESULTS.md now include the caterpillar theorem and the distance signless Laplacian conjecture
  (sections 8 and 9), the misstated equality cases, all 26 results others published first, and a table of named
  conjectures searched. The Zhou–Wang–Chai entry is kept separate until the original paper is read.
- Reader pages for the new results (`notes/`); the README uses the redrawn framework figure; CI retries the Lean download.
- Oriented diameter conjecture (arXiv 2612.40225) holds for all graphs with minimum degree at least 3 on 11 vertices.
- New target: perfect restricted s-bases (arXiv 2211.13675). Questions 6, 7 and 10 settled negatively in their smallest open cases.
- Survey of the Erdős problems tagged falsifiable (problems/erdos-falsifiable.md).
- The four Cazenave survivors (arXiv 2611.03879) hold on all 1,006,700,565 connected graphs with 11 vertices.
- Reader pages rewritten to one template: source, status, counterexample, smallest case, checks, data.
- New target: oriented diameter of Hamiltonian graphs (arXiv 2612.40225, Section 6). It holds for every graph with
  minimum degree at least 3 on at most 10 vertices (`src/orientdiam/`, local search plus an exact SAT check).
- Reader pages: a new page for intersecting partitions, plain-sentence statements on the AutoGraphForge page, and clearer
  statements on the WOWII and eigenvalue pages. `verify/check_agf2.py` now rechecks the stored round-2 graphs directly
  (113 of 113 confirmed).
- arXiv 2605.13003 Conj. 5.38 (q,t-Catalan flat middle) holds for all n <= 20, but it was already proved (arXiv 2609.21403).
- New target: Sullivan's second neighbourhood conjecture. It holds for every oriented graph on at most 7 vertices
  (`src/sullivan/`, with a brute-force cross-check and a false-variant control), and on 8 vertices (575,016,219 graphs).
- Alanazi–Saikia Conjecture 7.1 (arXiv 2612.27900) holds past the authors' range: k = 4 for n <= 174, k = 5 for n <= 12,
  and k = 6 at n = 0. Conjecture 7.2 holds for k = 4 to 8 well past the authors' range (k = 4, n <= 2497; k = 8, n = 0).
- Reader pages in `notes/`, one per emailed result; the README results table links to them.
- Every headline result rechecked on 25 December 2026: all checks rerun from a fresh clone, the original wording reread
  at the source, a new independent check written for each (`verify/recheck_*.py`, now run in CI), and a new prior-work search.
  All results stand. The verify runner now forces UTF-8 output, which two checks needed on Windows.
- Geneson's conjecture on the probabilistic mixed metric dimension (arXiv 2612.35538) holds for all connected graphs on
  10 vertices (paper: up to 9). The minimality proof for arXiv 1709.04009 no longer relies on a floating-point threshold.
- `graphcheck --families N`: tests a relation on structured families (trees, spiders, brooms, lollipops, dumbbells, grids,
  hypercubes, split graphs) up to N vertices; new invariants R (Randic), E (energy), LE (Laplacian energy), mu1.
- Related work: survey of working systems (Monte Carlo search, the Cazenave campaign, OEIS Open, count-ex-machina,
  OpenConjecture, SAT-then-simplify) and what we borrow from each; playbooks gained a statement-versus-request test, a
  fidelity check, conjecture datasets as a source, false-control calibration and the families sweep.
- New targets: the four survivors of the Cazenave campaign (none fail on connected graphs with 10 vertices) and Conjecture 6.4
  of arXiv 2603.27434 (median eigenvalues; holds on all graphs with up to 9 vertices, and on every graph whose
  components have at most 8 vertices).
- `graphcheck` comparisons involving approximate invariants allow a relative tolerance of 1e-9, so equality cases (for
  example even paths for the Caporossi–Hansen bound) are not reported as violations.
- Playbooks updated: where to collect (new OEIS entries, finite claims in passing), prior work in code repositories first,
  Lean and minimality certificates, recheck before outreach.

## 0.2.0, 25 December 2026
**Results**
- Lean proofs, checked by the kernel with the core library only, for the 12-vertex counterexample to WOWII 425e and for the
  7-vertex connected counterexample to arXiv 1806.01821 Conjecture 5.2 (`verify/lean/`).
- New ranges with no counterexample: Davila's zombie damage Conjecture 24 (all bridgeless cubic graphs to 16 vertices),
  Liu–Sun–Das Conjecture 5.1 (n = 4 to 10), the oriented diameter conjecture of arXiv 2612.40225 (n ≤ 9, and n = 10, 11
  for high minimum degree), r-good primes (arXiv 2612.35186, primes to 397 for r = 2 to 5), and the OEIS conjectures in
  A400093, A402918, A403235 and A403651.
- Davila's Conjecture 22 refuted at 9 vertices; an earlier refutation exists and is credited.

**Framework**
- Prior-work search now covers GitHub issues and the repositories of other refutation projects, and runs before any computing.
- New solvers: exact zombie damage, slow colouring game, r-good primes.
- Scanner strips email addresses; only an index of scanned statements is published (`research/scans/index.csv`).
- README results table gains a "Checked by" column; citation file and BibTeX entry.
- Working notes moved to `research/notebook/`; one generated certificate page per result (`verify/certificates/`).
- `make` builds every C++ program; CI builds them, checks the Lean certificates, and runs more tests against known answers.

## 0.1.0, 24 December 2026
First version: registry and schema, verification harness, playbooks for the seven stages, graph search over nauty, SAT
encoding, invariant library, squarefree scans, annealing, arXiv scanner, rediscovery benchmark, and the first results
(WOWII 425e, arXiv 1709.04009, arXiv 1304.6563, OEIS A403966, AutoGraphForge statements, arXiv 1806.01821).
