# Changelog

## Unreleased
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
  7-vertex connected counterexample to arXiv 1806.01821 Conjecture 5.2 (`lean/`).
- New ranges with no counterexample: Davila's zombie damage Conjecture 24 (all bridgeless cubic graphs to 16 vertices),
  Liu–Sun–Das Conjecture 5.1 (n = 4 to 10), the oriented diameter conjecture of arXiv 2612.40225 (n ≤ 9, and n = 10, 11
  for high minimum degree), r-good primes (arXiv 2612.35186, primes to 397 for r = 2 to 5), and the OEIS conjectures in
  A400093, A402918, A403235 and A403651.
- Davila's Conjecture 22 refuted at 9 vertices; an earlier refutation exists and is credited.

**Framework**
- Prior-work search now covers GitHub issues and the repositories of other refutation projects, and runs before any computing.
- New solvers: exact zombie damage, slow colouring game, r-good primes.
- Scanner strips email addresses; only an index of scanned statements is published (`scans/index.csv`).
- README results table gains a "Checked by" column; citation file and BibTeX entry.
- Working notes moved to `notebook/`; one generated certificate page per result (`certificates/`).
- `make` builds every C++ program; CI builds them, checks the Lean certificates, and runs more tests against known answers.

## 0.1.0, 24 December 2026
First version: registry and schema, verification harness, playbooks for the seven stages, graph search over nauty, SAT
encoding, invariant library, squarefree scans, annealing, arXiv scanner, rediscovery benchmark, and the first results
(WOWII 425e, arXiv 1709.04009, arXiv 1304.6563, OEIS A403966, AutoGraphForge statements, arXiv 1806.01821).
