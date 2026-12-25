# Timer check-ins

Job 3e740848 fires every 15 minutes while the session is open and idle.

| Time (EST) | What happened |
|---|---|
| 2026-12-24 05:50 | Setup by hand; waiting for the first automatic firing |
- 2026-12-24: eight hand-built refutations checked against prior work (seven already known plus 401b); 425e has no known earlier refutation. w133 n=15 finished.
- 2026-12-24 06:19 EST: timer fired (first confirmed firing). Looking for new sources outside WOWII.
  - Result of the 06:19 firing: four conjectures from recent papers tested, no counterexample (problems/recent-papers.md).
- 2026-12-24 06:27 EST: timer fired. Target: conjectures tested only at small sizes that could fail at large sizes.
  - Result of the 06:27 firing: cactus search to 34 vertices, no counterexample; 45 AutoGraphForge inequalities refuted and rechecked (problems/autographforge.md).
- 2026-12-24 06:47 EST: timer fired. Target: AutoGraphForge sufficient-condition statements and forcing-type invariants.
  - Result: 113 more AutoGraphForge statements refuted and rechecked. Stopped the stalled setup job b43onnd9i. Next: back to conjectures posed by people.
- 2026-12-24 06:56 EST: timer fired. Target: conjectures posed by people, tested only on small cases.
  - Result: two conjectures refuted here, both already refuted publicly; six others extended beyond their published ranges, no counterexample (problems/real-roots.md).
- 2026-12-24 07:09 EST: timer fired. Target: least-tested open problems on the real-rootedness page, prior work first.
  - Result: polymatroid conjecture already reported false by others. X-ray conjecture (June 2026) tested far past its published range, no counterexample; {1,2^8,3} and {2^9,3} still running (problems/xrays.md).
- 2026-12-24 07:24 EST: timer fired. Target: X-ray conjecture where it is closest to failing.
  - Result: X-ray conjecture survives where it looked weakest (n to 32 by SAT). Stern Hankel conjectures extended to n = 8000. No counterexample.
- 2026-12-24 07:38 EST: timer fired. Target: queued December 2026 conjectures, prior work first.
  - Result: toric line conjecture and sunflower optimality both survive; X-ray SAT sweep finished, every sequence realised. No counterexample.
- 2026-12-24 12:59 EST: timer fired. Target: bonsai tree conjectures (arXiv 2612.18870), collisions beyond 28 vertices.
  - Result: triangular grid conjecture: open case n = 13 decided (26, as conjectured; second check running). Sides cost nothing, so large n stays suspicious. No counterexample.
- 2026-12-24 13:18 EST: timer fired. Target: triangular grid acquisition for large n.
  - Result: found a verified counterexample to the triangular grid formula (n = 23, 73 stacks against 74), then found it was published by others on 23 December. Rediscovery. Code search by arXiv id is now the first step.
- 2026-12-24 08:34 EST: timer fired. Target: older, less visible conjectures; code search first.
  - Result: Strong Target Conjecture (pebbling) holds for all connected graphs to 8 vertices with 2 pebbles wanted (31 skipped cases); n = 9 running. No counterexample. Prior-work filter against four automated projects set up.
- 2026-12-24 08:44 EST: timer fired. Collect pebbling runs; next older conjecture.
  - Result: no counterexample. Random-subgraph chromatic conjecture (1811.02018) holds on all small critical graphs; edge-magic outerplanar conjecture (1207.2977) holds at orders 11 and 13; pebbling n = 7 with 4 wanted finished clean. Three unimodality conjectures dropped (handled by others). Fixed the 08:34 entry, which was labelled 13:34.
- 2026-12-24 08:54 EST: timer fired. Target: eigenvalues in (-1,0), arXiv 1709.04009.
  - Result: conjectures of 1709.04009 were already withdrawn (31-vertex counterexample). New here: a 12-vertex counterexample, proved smallest, and a proof that the trivial bounds are asymptotically sharp. No earlier source found. Pebbling n = 9 still running.
- 2026-12-24 09:09 EST: timer fired. Targets: inertia counterexamples at every order >= 12; other inertia conjectures.
  - Result: product conjecture of 2505.07305 (Conj. 4.3) has no counterexample to 15 vertices, and an integrality argument proves it for large n when the smaller count is >= 5. Violations of the withdrawn interval conjecture found at orders 14, 16, 23; none at 13. A bug in the first generator was caught by the exact recheck and fixed.
- 2026-12-24 09:24 EST: timer fired. Collect classes (3,5), (4,4); next eigenvalue conjecture.
  - Result: product conjecture now checked to 18 vertices. Two targets dropped (settled by others). Ma-Yang-Li signature conjecture (2013): no counterexample; reduced to one lemma. First version of the lemma was wrong (Petersen graph), corrected.
- 2026-12-24 09:47 EST: timer fired. Signed lemma for the signature conjecture: complete generation beyond 10 vertices, and proof.
  - Result: signed lemma proved by hand and confirmed by complete generation to order 16; the Ma-Yang-Li conjecture is then proved (unreviewed). A second literature search found an earlier claimed proof by someone else, page now 404. No counterexample.
- 2026-12-24 10:03 EST: timer fired. New source: conjecture comments in OEIS entries.
  - Result: OEIS A403966 ("always squarefree") is false, 1709^2 divides a(1589); no earlier refutation found. Eight cellular automaton formulas also fail, all already known. 4,190 formulas agree with longer b-files.
- 2026-12-24 15:23 EST: timer fired. Uncovered OEIS claims that a heuristic says should fail.
  - Result: no new counterexample. Three OEIS claims settled as true with short proofs (A072041, A394407, A256386). A346607 holds to 3*10^7, A210186 for n < 4699. First sieve run stopped (its output was buffered); restarted to 3*10^10.
- 2026-12-24 15:39 EST: timer fired. Sieve results; rest of the uncovered OEIS claims.
  - Result: no new counterexample. Read the rest of the uncovered OEIS claims and made a shortlist. A215926 reduced to the open almost-perfect-number problem. Sieve still running, no hit so far.
- 2026-12-24 16:24 EST: timer fired (three queued firings handled as one). Finished sieve for A050498 and A011774.
  - Result: sieve finished to 3*10^10. A050498 (20,256 cases) and A011774 (44 cases) both hold. No new search started; the shortlist is untouched.
- 2026-12-24 16:54 EST: timer fired (two queued firings handled as one). No background jobs. Literature check for A166944.
- 2026-12-24 20:39 EST: timer fired (fifteen queued firings handled as one). A182510.
  - Result: A182510 still has exactly 8 zeros up to n = 10^10. A166944: nothing new in the literature. No counterexample.
- 2026-12-24 20:54 EST: timer fired. Greedy sequences A100113 and A352187.
  - Result: A100113 holds for 1,090,523 primes (only the trivial omission p = 3), A352187 claims 2 and 3 hold for 300,000 terms. No counterexample.
- 2026-12-24 21:09 EST: timer fired. Permanents A403328 and A403329.
- 2026-12-24 21:24 EST: timer fired. A402420 closed; A332665 beyond 4*10^9.
  - Result: A332665, all 26 listed values hold to 1.8*10^10. A402420 not extended. A403328 and A403329 already proved by others. No counterexample.
- 2026-12-24 21:38 EST: timer fired. WOWII 425e: smallest order.
  - Result: WOWII 425e has counterexamples on 12 vertices and none on 11 or fewer (SAT, encoding validated against brute force). No earlier refutation found on a fresh GitHub search.
- 2026-12-24 21:53 EST: timer fired. Favaron's bound; WOWII 154 with the SAT method.
  - Result: WOWII 154 is false (24-vertex graph built by hand), but others published a 15-vertex example on 28 November. The bound used for 425e is confirmed; credit corrected to Bollobas and Cockayne.
- 2026-12-24 22:05 EST: user asked to keep working. Next targets for exact search.
  - Result: five open WOWII entries (397c, 412b, 412d, 418b, 436c) look true, short unreviewed proofs written; 232 and 325 hold to 10 vertices. No counterexample. arXiv harvest running.
- 2026-12-24 22:14 EST: timer fired. Filtering the arXiv harvest.
  - Result: arXiv harvest finished (25,875 abstracts). Two refutations of Oboudi's tree conjectures found, both already published. README rewritten, repository renamed finite-witnesses.
- 2026-12-24 17:23 EST: timer fired. Next batch of arXiv abstracts.
  - Result: first failures of Borg's partition conjectures found: (29,8) and n = 57 (the refutation itself is others'). Spanning-tree conjecture true (already proved). Hypersimplex and averaged-matching conjectures survive.
  - Clock note: entries before the 17:23 one that are marked EST were written in UTC, five hours ahead.
- 2026-12-24 17:42 EST: timer fired. Next batch of uncovered conjectures.
  - Result: no new counterexample. Palindrome conjecture proved (others were first); mean subtree conjecture holds to 9 vertices; no small counterexample to Zaker's greedy colouring conjecture.
- 2026-12-24 17:53 EST: timer fired. Next batch of unlisted conjectures.
  - Result: no new counterexample. README rebuilt as a project page. Semicharacter conjecture proved for class at most 2, searched beyond; five other conjectures tested.
- 2026-12-24 18:12 EST: timer fired. Rest of the third batch of unlisted conjectures.
- 2026-12-24 18:39 EST: timer fired. README rebuilt around the framework; next candidates.
  - Result: framework figure and step table removed at the user's request; README rewritten as a short research note.
- 2026-12-24 19:41 EST: timer fired. Project page around the framework, then the perfect-number conjecture (arXiv 1504.07322).
  Result: README rebuilt as a landing page with a data-drawn framework figure (light and dark) and a methods section, at the user's request. The perfect-number test (arXiv 1504.07322) was not started; it is next.
- 2026-12-24 19:57 EST: timer fired. README framework without examples (user request), and the perfect-number conjecture (arXiv 1504.07322).
  Result: README framework and methods now without examples. Perfect numbers as three cubes: holds for p = 31 (8 representations); poor target beyond that, dropped. C: down to 5.7 GB free, page file at 15.9 GB.
- 2026-12-24 20:01 EST: continued at the user's request. Next batch of fetched, untested conjectures.
  Result (20:40): middle panel of the framework figure realigned. Semigroups (1002.1744) hold to genus 31; permanents (1310.5634) match the conjecture at n = 9, 11; A083020 refuted again (31^2 at n = 18) but others were first; heights (1009.5970) crowded, dropped.
- 2026-12-24 20:54 EST: timer fired. Recording permanent n = 13 and the A083020 sweep; next batch of uncovered arXiv conjectures.
- 2026-12-24 21:10 EST: timer fired. Disk check; permanent n = 13 final; next uncovered arXiv batch.
  Result (21:16): arXiv 1806.01821 Conj. 5.2 FALSE for connected graphs (7 vertices, smallest; appears new); general case fails from 8 vertices but already follows from Stanton 1987. Framework figure: middle panel 'tightened' version chosen by the user. 9-vertex scan running.
- 2026-12-24 21:24 EST: timer fired. Graph-poset 9-vertex scan; Smith Conj. 4.16/4.17 (Moebius on path intervals).
  Result (21:28): graph-poset scan to 9 vertices (12 more connected counterexamples, none for all graphs at n = 9). Smith Conj. 4.16 holds for n <= 8 and 4.17 for n <= 6; runs to n = 9 continue.
  21:41: framework restructured for outside use (registry + schema, nontheorems package and CLI, playbooks, AGENTS.md, CI, Docker, licenses, benchmark).
- 2026-12-24 21:44 EST: timer fired. Moebius runs to n = 9; next conjecture via the framework tools.
  Result (22:00): Moebius 4.16 holds to n = 9, 4.17 to n = 8 (n = 9 stopped for memory). A358354 dropped (terms too large for a repeat). New tools: scan/rank (full-text conjecture harvest), graphcheck with exact invariants and --optimise. 300-paper scan running.
  22:11: scanner run on 200 math.CO + 100 math.NT papers; first harvested target (2612.40225, oriented diameter) holds for n <= 9; n = 10, 11 running.
  22:28: Sarmah-Kalita Conj. 6.12 holds n <= 52 (was 30); FKK holds n <= 10; oriented diameter n = 10 (delta >= 4) holds; scanner keeps < in formulas and flags statements the paper settles.
  22:41: README consolidated; survey of competing pipelines -> docs/plan.md; Davila Conj. 22 refuted (smallest 9 vertices) but already refuted by others 16 Dec; Conj. 24 holds n <= 14; oriented diameter n = 11 (delta >= 6) holds.
- 2026-12-24 22:41 timer: collect zd16 and scans; next target with prior work first
  22:43: 2612.32121 Conj. 5.1 holds uniquely n = 4, 6, 8; n = 10 launched. Wenger SAT 124-128 ended without output (stopped). zd16 at 635 graphs, all full.
  23:15: prior-work recheck of six results (no new prior refutations; 425e corroborated by graffiti-lean to n <= 11); Lean certificates for 425e and 1806.01821; outreach drafts (not sent); Liu-Sun-Das holds n = 10; r-good primes search launched.
  23:22: slow-coloring 2612.32287 (proved by others, our check agrees); r-good primes to ~200 no exception; OEIS keyword:new sweep (40 entries): A403235 holds to 1e6, A402918 to n=45; plan updated (fresh arXiv saturated; OEIS-new and speculations next).
- 2026-12-24 23:23 timer: collect r-good, A403235, zd16, scans; next OEIS lead
  23:24: A403235 holds to 1e7; A403651 count formula holds m <= 29 (entry 23), independent check to 16; r-good no exception to p ~ 283 (r=2).
- 2026-12-24 23:40 timer
- 2026-12-25 00:22 timer
- 2026-12-25 00:43 timer
- 2026-12-25 00:57 timer
- 2026-12-25 01:14 EST timer
- 2026-12-25 01:27 EST timer
- 2026-12-25 01:42 EST timer
- 2026-12-25 01:57 EST timer
- 2026-12-25 02:12 EST timer
- 2026-12-25 02:27 EST timer
- 2026-12-25 02:42 EST timer
- 2026-12-25 02:58 EST timer
- 2026-12-25 03:12
