# Changelog

## Unreleased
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
