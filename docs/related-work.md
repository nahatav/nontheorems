# Related work, and what this framework borrows

Many groups search for counterexamples and constructions by computer, increasingly with AI. This page lists the approaches
we learned from, what each does well, and what we took. Corrections are welcome.

## Searching for counterexamples and constructions

| Work | Idea | What we borrowed |
|---|---|---|
| Wagner, *Constructions in combinatorics via neural networks* (arXiv 2104.14516) | Score each graph by how badly it violates a conjectured inequality, and optimise that score; refuted several published graph conjectures | `graphcheck --optimise`: anneal over graphs to maximise the violation margin when exhaustive search runs out |
| AutoGraphiX (Caporossi and Hansen) | Variable neighbourhood search over graphs to find extremal graphs and refute conjectures between invariants | The invariant library and the idea of a single command for "test this relation" |
| PatternBoost (Charton, Ellenberg, Wagner, Williamson, arXiv 2411.00566) | Alternate local search with a model trained on the best objects found so far | Planned: seed annealing from patterns in small counterexamples |
| FunSearch and AlphaEvolve (Google DeepMind), OpenEvolve | A language model evolves programs that build objects, scored by an evaluator | The evaluator-first discipline: every search here starts from an exact scoring function |
| SAT-based mathematics (Heule and others) | Encode a finite question as clauses; publish proof certificates | `nontheorems.sat`, and the rule that minimality claims need DRAT certificates |
| Graffiti, TxGraffiti, AutoGraphForge | Generate conjectures automatically from data | A target source: generated conjectures are numerous and lightly tested |
| Monte Carlo search (Roucairol and Cazenave, arXiv 2207.03343, 2409.18626) | Nested Monte Carlo search and NRPA build graphs edge by edge; refute in seconds what reinforcement learning refutes in hours | Planned: a nested Monte Carlo option beside annealing in `graphcheck` |
| Cazenave, *Lemmas and Conjectures in Spectral Graph Theory* (arXiv 2611.03879) | 305,755 generated conjectures attacked by annealing, an SMT prover and a ladder of language models; "interest" measured by resistance to all three, calibrated by a known-false control statement | `graphcheck --families`: test structured families far beyond exhaustive range, since 2,480 of 16,630 prover survivors failed only on large structured graphs; calibrate every heuristic search on a false control |
| SAT counterexamples simplified by hand (EFX, arXiv 2604.18216) | Find a counterexample with a solver, then use an SMT solver to extract the pattern behind it and write a short human version | After a hit, look for the family it belongs to and the smallest readable version |
| *Anatomy of AI-assisted counterexample discovery* (arXiv 2611.23244, on the Dinitz–Garg–Goemans counterexample) | Explain why a found counterexample works and build a family forward from it | Same: a result page should say why the object works, not only that it does |
| PatternBoost applied to trees (Ramos and Sun, arXiv 2510.18826) | Tens of thousands of non-log-concave trees on 27 to 101 vertices, far beyond exhaustive reach | Evidence that learned local search reaches sizes where counting fails; candidate for our large-order searches |

## Tracking open problems and results

| Work | Idea | What we borrowed |
|---|---|---|
| Erdős problems database (teorth/erdosproblems) | One structured file with a schema; status per problem, generated statistics | `registry/conjectures.yaml` with `registry/schema.json`, and generated tables |
| Formal Conjectures (google-deepmind/formal-conjectures) | Precise statements in Lean, with agent instructions and a dev container | `AGENTS.md`, the dev container; planned: Lean statements for our refutations |
| Left to Solve / Open Math Agents | Public registry with a "verify it yourself" guide and machine-readable verdicts | [`docs/verify.md`](verify.md), JSON verdicts from `nontheorems verify --json` |
| OEIS counterexample collections | Each disproof shipped with a checking program and, often, a Lean proof | Independent `verify/` programs for every refutation |
| OEIS Open (Adamczewski, Epoch AI, arXiv 2608.11941) | 492 OEIS conjectures in Lean, 147 settled by language models at $50 each; corpus of 2,649 OEIS conjectures | A prior-work source to check before claiming an OEIS result (our A403966 and A083020 are not in it), and a target list |
| count-ex-machina (arXiv 2608.29595) | An open archive of AI-found counterexamples with strict admission rules: the item must be a statement, not a request, and must come with a checkable certificate | The statement-versus-request test in triage; a possible place to deposit our results once reviewed |
| OpenConjecture (arXiv 2610.40382) | Models propose resolutions for about 60% of randomly sampled recent conjectures, some outside the authors' intent (the trivial group as a counterexample) | A fidelity check before outreach: does the object respect what the authors meant, not only what they wrote |

## Others doing the same thing

Several groups now run the same loop: harvest conjectures, attack them by computer, verify exactly. The broken-conjectures
repository (AI agents; arXiv papers from 26 Oct to 25 Nov 2026), the Omega Institute's trureturing and Lean4Human
(refutations proved in Lean), repositories working through the Cazenave spectral corpus, and the OpenConjecture and
OpenProblemBench benchmarks (arXiv 2610.40382, 2612.38824), which find counterexamples for roughly a third of randomly
sampled recent conjectures. Public lists of AI-assisted results (the AIMath list cited in arXiv 2608.29595 counted 506 by
August 2026) and catalogues such as mathconjectures.com are now part of every prior-work search.

A GitHub search on 26 December found 497 repositories created since September 2026 that describe counterexamples,
disproofs or refutations, 368 of them in December alone; about 150 mention Lean. Most hold a single result for a single
recent paper. A few run continuously over shared target lists: lefttosolve2/open-math-agents (agent-written proofs and
disproofs, reviewed through pull requests), shaivsaga/formal-math-shelf and yinxu25/lts-watch both work through the
open statements of google-deepmind/formal-conjectures, and the Omega Institute's trureturing proves its refutations in
Lean. Because several groups mine the same formal-conjectures entries, an OEIS or Wikipedia statement from that list is
often settled elsewhere within days, so the prior-work search there includes these repositories and their pull
requests. [the plan](../research/notebook/plan.md) describes how we position against them.

Zenodo has become a second channel. A search on 28 December 2026 found refutations posted there that arXiv and
Google Scholar do not index: four preprints on the distance Laplacian analog of Brouwer's conjecture (Zhang,
Eriksson, Barlas and Besevic, 28 November to 8 December 2026), which between them refute three statements we had
listed as new; AutoGraphForge refutations by several authors; a square divisor in OEIS A403966 found independently
two days after ours (Kapre, 26 December); and a refutation of a spectral clique conjecture of Elphick, Linz and
Wocjan (Hu, 13 December). Many say they were written with AI models. The citing works of a source paper, listed by
OpenAlex, found the four Brouwer-type preprints when keyword searches had not, so the prior-work search now includes
both.

A second pass on 28 December 2026 over every registry entry, adding hexagonmath.org (a preprint server started in
December 2026), the Palomar registry and GitHub collections such as solved-conjectures, found more. Two refutations we
had listed as new were on Zenodo months or weeks before ours: Jia and Song's remoteness conjecture (Gebendorfer,
22 August; Martin Venti, 8 September) and the median eigenvalue Conjecture 6.4 of Acharya, Jiang and Zhang (Hu,
11 December, also with a connected counterexample). Three of our seven Graffiti.pc proofs had been posted before
ours, and the Strong Target Conjecture for graph pebbling, which we listed as open, had been disproved by Lundberg on
a 92-vertex graph. Ireland found our smallest unimodality counterexamples one day after we posted them.

## Where this framework differs

- Targets. It looks for lightly tested conjectures across the literature (full texts, not just abstracts; sequence databases;
  generated conjectures), rather than one curated list.
- Aim from failed proofs. The prove step turns the first unjustified step of a proof attempt into the shape of a counterexample.
- Estimate before searching. A search range is chosen so that finding nothing would mean something.
- Honest status. Every result is a computer-checked candidate until experts review it; earlier work is credited even when it
  appeared during our search.
