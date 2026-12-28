# Where to aim next (25 to 28 December 2026)

## What the landscape looks like now

A survey of who else refutes conjectures by computer, and how:

| Group | Method | What it means for us |
|---|---|---|
| OpenConjecture (arXiv 2610.40382) | 200 conjectures sampled from recent arXiv preprints, one per paper; models proposed counterexamples for 70 | About a third of fresh arXiv conjectures are false, often through edge cases or gaps in the hypotheses. Cheap first attacks pay. |
| OpenProblemBench (arXiv 2612.38824) | Single-attempt counterexample construction; the best model refuted 31 of 100 random open conjectures | Same message: breadth beats depth on fresh statements. |
| broken-conjectures (GitHub) | Two agents: a list hunter (WOWII, TxGraffiti, AutoGraphiX surveys, Cazenave corpus) and an arXiv reader covering every math.CO, math.NT, cs.DM and math.PR paper from 26 Oct to 25 Nov 2026 | That window is taken. Their pipeline is the same as ours, so dedupe against their table. |
| the-omega-institute/trureturing, Lean4Human | Mass "preregister then refute" issues, refutations proved in Lean, usually within days of a paper | Fresh conjectures from automated-conjecturing papers get picked over within a week. Always check their issues first. |
| Cazenave-corpus repos (farfuad, gurarmaan123, nulliuslabs, hexagonmath) | Structured families (Turán, cocktail party, rook graphs, cliques with pendants) against 16,630 open machine-generated inequalities | Structured extremal families are the cheapest way past "checked on all graphs up to 11 vertices". |
| GPT counterexample reports (arXiv 2608.29595, 2611.23244) | Long reasoning on one famous problem, small explicit constructions (the unsplittable-flow conjecture: 7 vertices) | Famous problems can have tiny counterexamples; reasoning about construction beats enumeration there. |
| PatternBoost, Wagner RL, AMCS (arXiv 2306.07956) | Local search plus learned generators; adaptive Monte Carlo search refutes graph inequalities in minutes | Our `--optimise` is the weakest of these. Seeding from structured families is the fix. |

Where we stand: our refutations so far are real, but the last day showed that the obvious targets, meaning fresh arXiv
conjectures and machine-generated lists, are contested, sometimes within days. We lose those races when we compute before
checking prior work.

## What to change

1. Prior work before compute, always. Run `priorwork` (now including GitHub issues and the trureturing problem slugs) the
   moment a target is picked, and again before recording. Add the known competitor repositories as a dedupe list.
2. Breadth first. For every harvested statement, a 15-minute first attack: read the hypotheses for degenerate cases
   (empty, n = 1, disconnected, equality cases), brute force the smallest sizes, and try the obvious extremal families.
   Only then decide on deep compute.
3. Play where bots are weak. The LLM-first pipelines win on cheap constructions. We have an edge on
   - exhaustive searches that need custom exact solvers (the damage-game solver, SAT with position encodings, quadratic sieves);
   - minimality: "smallest counterexample" with exhaustive certificates, which nobody else reports;
   - conjectures that need exact computation at scale (q-series to 10⁶ terms, factoring sieves, group enumeration);
   - older literature (pre-2020 papers whose "verified for n ≤ 10" was never revisited), which the arXiv-window readers skip.
4. Structured families as a library. Add generators for Turán, cocktail party, rook, Kneser, circulant, Paley, generalized
   Petersen, clique-with-pendants, cycle-with-attachments, and their joins and coronas to `nontheorems.graphs`, so that
   `graphcheck` tests every family to n ≈ 100 before annealing.
5. Better optimisation. Seed annealing from the family library and from near-extremal small graphs (what found the
   spectral and damage cases), PatternBoost-style: keep the best 1% and mutate.
6. Time windows nobody covers. Papers from 26 November 2026 onward (after broken-conjectures' window), scanned daily,
   with prior work checked the same day.
7. Certificates. For minimality claims, save DRAT proofs (SAT) and generation counts (nauty). For each refutation, a Lean
   statement of the counterexample when the invariants are decidable, as the others do.

## Update, 25 December (evening)

Fresh arXiv conjectures are now attacked within one or two days by several groups. Three more examples this evening:
Mahoney–Rose IV (2612.32287, proved in Lean by alvinhhh/solved-conjectures the day after posting), Davila 22 (refuted
nine days before us), and the Liu–Sun–Das and Mubayi–Verstraëte statements (proved, or holding, in the papers themselves).
What still pays:

- New OEIS entries. Our only new refutation of the week (A403966) came from a two-day-old entry, and the large OEIS
  efforts work through older conjectures. Sweep `keyword:new` daily.
- Speculations beside conjectures. "We speculate that 5 is the only non-2-good prime" (2612.35186) is a finite claim
  checked to 59, sitting next to a non-finite conjecture that readers skip.
- Exact searches past the authors' bound, where the bound comes from Mathematica or Sage scripts. The authors' own
  ranges are usually short.
- Older conjecture lists with weak checking (WOWII-style), deduplicated against graffiti-lean and vjdad4m/maths.
- Prior-work check in the first minute, now including alvinhhh/solved-conjectures, sparklesviii23/solved-conjectures,
  the-omega-institute/trureturing, Lean4Human and graffiti-lean.

## Next targets

- The 26 Nov – 24 Dec 2026 window in math.CO, math.NT, cs.DM, math.PR: about 3,000 papers; scan, then first attacks in score order.
- Pre-2020 "verified for small n" conjectures: harvest with the `small_evidence` feature over older listings (`--start` paging).
- Open items in the registry that only need more compute: Davila Conjecture 24 at n = 16, 18; Wenger W₂(4) half-lengths 62, 63
  (SAT with symmetry breaking).

## Sources and methods added 25 December (from other projects)
- AIM problem lists (aimpl.org, 164 lists): lesser-known named problems with precise statements. 19 combinatorics and
  polynomial lists harvested; continue with the rest (probability, analysis, number theory lists have finite cases too).
- count-ex-machina (Sra, arXiv 2608.29595) and the AIMath list of AI proofs and disproofs: prior-work indexes to check
  before calling anything new. Their cases show where counterexamples are falling now: matrix inequalities, real-stable and
  real-rooted polynomials, Schur positivity, determinantal processes. These are continuous problems: search numerically
  (random restarts plus hill climbing on parameters), then certify with exact rational arithmetic or interval bounds.
  Floating point alone gives false hits on ill-conditioned inputs (Fisk search, 25 December), so the exact step is mandatory.
- Local search past the exhaustive range (Wagner 2021, PatternBoost): for conjectures that hold to 10 or 11 vertices,
  anneal over larger graphs with the conjectured inequality as the objective (Brouwer, square energy 9.1 so far). Watch the
  trend of the smallest margin with n: a margin that shrinks toward zero is the signal to push harder or find the family.
- Structured families after local search: read the extremal graphs the search finds, guess the family, and compute that
  family at much larger n directly (square energy: cycles with hanging paths up to 300 vertices).

## Leads, 25 December (night)
- google-deepmind/formal-conjectures as a target list and a prior-work check. Its files tag each statement
  `research open` or `research solved`, with links to disproofs. All four TxGraffiti conjectures of arXiv 2507.17780 were
  settled there before we looked. Next: list the `research open` files under `FormalConjectures/Arxiv/` and
  `FormalConjectures/Wikipedia/` that are finite graph or integer statements, and check each against the registry first.
- Equitable partitions as a search space (`src/laplacian/eqp.c`). For any bound built from local degree data, the
  quotient matrix of an equitable partition gives a sound lower bound for the spectral side and the exact value of the
  local side, over graphs of every size at once. It rediscovered 30 known refutations of the Brankov–Hansen–Stevanović
  list in seconds. Reuse it on other automatically generated local-degree bounds: signless Laplacian index bounds
  (AutoGraphiX, Hansen and Lucas 2010) and the adjacency and distance analogues. Hansen and Lucas (Linear Algebra Appl. 432
  (2010)) left 18 of 152 cases open (q₁ against clique, chromatic, independence, domination and matching numbers, girth,
  diameter, radius, Randić index, distances). The GERAD preprint PDF is gone (404), so rebuild the open list from citing
  papers on arXiv (Abreu–Nikiforov 1209.3214 proved one, Alencar–Lima refuted two, Ning–Peng 1601.03511 on Randić).
- Graffiti spectral conjectures left open by Monte Carlo search ([arXiv 2409.18626](https://arxiv.org/abs/2409.18626),
  Table 1): 290, 284, 195, 21, 39, 143, 154, 20, 40, 254, 262, 712, 198, 714, 219, 322, 292, 295, 129, 698, 252, searched
  only by tree search up to 50 or 100 vertices, never exhaustively at small n. Two cautions before any run: the list is
  out of date (Kumar and Pragada, [arXiv 2607.19817](https://arxiv.org/abs/2607.19817), resolve 20 and 21), and the
  coded statements in their repository (RoucairolMilo/refutationGBR) are not all faithful (their 262 can never fail and
  their 698 uses negative Laplacian eigenvalues). Take each statement from *Written on the Wall* itself and check its
  status first.

## Landscape and lessons, 26 December
- Hundreds of repositories now publish one-off refutations of recent arXiv conjectures, and the shared target lists
  (formal-conjectures, OEIS conjectures) are mined by several groups at once. Two picks from formal-conjectures turned
  out to be settled or nearly settled elsewhere the same week (A391791, the 2501.03234 reduction).
- What others rarely do is exhaustive enumeration at the edge of feasibility: all graphs on 11 vertices (about 10⁹),
  structured classes at 12 and 13 vertices, all near-regular tournaments of order 12. These runs give statements that stay
  useful whatever the outcome, and they are where the local machine and the cloud bridge add the most.
- Fresh papers from the last week (math.CO, math.NT) still give the best chance of a counterexample, especially open
  questions stated at the end of AI-assisted papers, where the authors' own checks are often small.
- Watch shrinking margins. Lew's Conjecture 7.1 had its smallest slack fall from 0.0039 at 10 vertices to 0.0027 at 11;
  following the extremal family showed a positive slack of order n⁻³, so that lead is closed.

## 28 December: Zenodo, and what to do next

- Zenodo is now a main channel for refutations, many written with AI models, and arXiv and Scholar searches miss it.
  Three of our results had been posted there first (the Brouwer-type distance Laplacian statements). The citing works
  of a source paper (OpenAlex) found them when keyword searches had not; the triage playbook now asks for both.
- Of the 23 refutations, 8 are new as far as we know. The most useful thing next is to read the papers we refute in
  full, as with the caterpillar paper, where a second theorem (5.6) also failed. Papers with one error often have
  more, and nobody else had looked past Theorem 3.2.
- Next: Theorem 5.8 of the same paper (λ₂/λ₁ → 1) needs a proof or a clear counterexample family; the median
  eigenvalue conjecture needs a connected counterexample; the open searches stopped on 27 December can resume if
  the user wants them.
