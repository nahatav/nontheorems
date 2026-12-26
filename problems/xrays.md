# X-rays of permutations and tournament scores

## Statement

Status: no counterexample. Open as far as I could find (24 December 2026).

Davis and Schroeder, "Relating tournaments and permutations with xrays", arXiv 2606.21532, Conjecture 4.17.
A sequence s_0 <= ... <= s_{n-1} is admissible if s_0+...+s_{t-1} >= t(t-1) for all t, with equality at t = n.
Its shape is the partition of n formed by the multiplicities of its values. A shape is complete if every admissible
sequence of that shape is {x + phi(x)} for some permutation phi of {0..n-1}.
The conjecture lists the complete shapes. The infinite families include {1^a,2^b}, {1^a,2^b,3}, {1^a,4}, {1^a,5}, {2^a,4}.
Being incomplete outside the list is proved in the paper. Being complete on the list is the open half.
It implies two 2005 conjectures of Bebeacua, Mansour, Postnikov and Severini: all values distinct (1^n), all values doubled (2^n).
The first is also Nordh's Conjecture 10 on extremal Skolem sets.

Published checks: all {1^a,2^b,3^e} to n = 13; {1^a,4}, {1^a,5} to a = 7; {2^a,4} to a = 5. Nordh reports his more general Conjecture 8 for sets of size <= 20.
Prior-work search: web, GitHub, Zenodo, arXiv. No refutation or proof found.

## What we checked

1. `src/xray/xray.cpp`: exact search for phi. Agrees with all n! permutations for n = 5-9 on every shape (no errors), and reproduces
   the paper's counts 14630, 27480 and 13910 and its known failure {2^4,5}.
   About 52.5 million sequences beyond the published range, all realised. Only sequences with no earlier equality are listed, since the others split into smaller cases.

| Shape | Checked |
|---|---|
| {1^a,4} | a = 10 (all sequences), 11, 12 (n = 16) |
| {1^a,5} | a = 8-11 (n = 16) |
| {2^a} | a = 8, 9, 10 (n = 20) |
| {2^a,4} | a = 6 (all sequences), 7, 8 (n = 20) |
| {2^a,3} | a = 5-8 (n = 19) |
| {1,2^a,3} | a = 5-7 (n = 18) |
| {1^2,2^a,3} | a = 5, 6 (n = 17) |
| {1^2,2^6}, {1,2^7} | n = 14, 15 |

2. `src/xray/auto.cpp`: all n at once. Let the excess be e_t = s_0+...+s_{t-1} - t(t-1). When all values up to v are placed, the used rows
   and used columns are each {0..t-1} up to a displacement, which is a pair of partitions of total size e_t. So with excess <= K there are finitely
   many sets of partial solutions, and a finite graph search settles every n. It finds the known failures (3:3)(7:3) and
   (6:2)(7:2)(8:2)(16:5)(17:2) by itself, the second only once K reaches 16 (K = 12 is clean, 13-15 were not run).

| Parts allowed | No failure for any n while the excess stays <= |
|---|---|
| 1s only | 16 |
| 2s only | 12 |
| 1s and 2s | 10 |
| 1s, 2s and one 3 | 10 |
| 2s and one 3 | 12 |
| 2s and one 4 | 12 |
| 1s and one 4 | 12 |
| 1s and one 4 or 5 | 8 |
| 1s and one 5 | 12 |

   This is a computer result, unreviewed. States are compared by 64-bit hashes, so a collision could in principle hide a state.
   Runs that did not finish: 2s at K = 16 and 18, 2s with a 4 at K = 14, 2s with a 3 at K = 14.
3. `src/xray/best.cpp`: best-first to K = 26 with at most 300 partial solutions per state. No failure, but it skips states, so it proves nothing.

4. Two-cluster sequences (`src/xray/cluster.cpp`): the near-failures are values forming a few runs of consecutive integers, e.g. (8:2)(9:2)(10:2)(11:2)(19:2)(20:2)(21:2)(22:2),
   which has excess 24 and exactly one solution (`src/xray/margin.cpp`). Up to two runs: {2^a} to n = 32, {2^a,4} to n = 26, {2^a,3} to n = 25, {1,2^a,3} to n = 24,
   {1^a,5} to n = 23, {1^a,4} to n = 22. Up to three runs: {2^8,4}, {2^9,4}. No failure. The cases that hit the step cap were passed on:
   10 of them (n = 22-26) were realised by `restart.cpp`, and all 24 for {2^14}, {2^15}, {2^16} by SAT (`sat.py`, CaDiCaL; every model is checked directly, and it proves the known failures impossible).
   One more, for {1,2^10,3}, was realised by SAT, so every capped case is settled.
   Random SAT sweep of clustered sequences with n = 24-40 (`sweep.py`): 34,908 tested, 34,902 realised at once. The other 6 (5 different sequences,
   n = 38-40) hit the time limit and were all realised with a longer one. Exhaustive runs: {2^9,3} (n = 21, 13.7 million sequences) complete, all realised.
   {1,2^8,3} (n = 20): one part of five finished (15.4 million sequences, all realised), four timed out, so that shape is not settled.

### Worth knowing

With all values doubled, some sequence has exactly one realisation at every size tried, n = 6 to 16, for example (2,5,9,13,17,21,25,28).
Its excess stays at 2. So this case is always one step from failing (`src/xray/fewest.cpp`).

## Result

### Next

Low priority: the weakest-looking family passes easily by SAT up to n = 32. Larger K with subset pruning would be the next step.
