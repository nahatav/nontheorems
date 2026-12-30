# WOWII: more open entries, 24 December 2026

Statements and "open" status: official register (conjectures.json), read 24 December 2026. Nothing here has been reviewed by anyone else.

| # | Outcome |
|---|---|
| 397c, 412b, 412d, 418b | TRUE (proofs below) |
| 436c | TRUE, given alpha_2 <= WP(co-G) + 1 (DeLaVina-Pepper, quoted on the register); proved first by AI Village (below) |
| 232, 325 | no counterexample; both since found proved by others (below) |
| 415b, 415c | fail on almost half of all graphs as posted, from 5 vertices on: probably a transcription error, not counted |
| 430c | already refuted (Dobzinski, on the register) |
| 392b | already settled (formal-conjectures marks it solved) |

## Search

`src/wowii3/w.cpp`, all connected graphs with 4 to 10 vertices, connected bipartite graphs with 11. Validated against separate
integer-programming code (`src/wowii3/val.py`): 228 graphs, all nine slacks and the set H, no mismatch.
Prior-work check so far: one GitHub code search per number for 232, 325, 397c, 412b, 436c. Not yet done for 412d and 418b.

Checked again 28 December 2026 (GitHub, Zenodo, Palomar): 418b was proved first by L. Ivers
([doi:10.5281/zenodo.25133514](https://doi.org/10.5281/zenodo.25133514), 12 December 2026, in Lean) and 412d by
johnny-emp (Palomar registry PALOMAR-2026-12-15-000002, 15 December 2026, in Lean). Our proofs of these two are
independent but not first. For 343, 397c, 412b and 436c we found no earlier proof.

Checked again 29 December 2026 (formal-conjectures issues and pull requests, GitHub): four more were proved first.
J. J. Gebendorfer proved 412b (manuscript of 1 September 2026), 397c (14 October) and 412d (31 August, so before
johnny-emp), filed as google-deepmind/formal-conjectures issues 7233, 7331 and 7226 on 12 to 14 October 2026, with Lean
certificates in pull requests 7375, 7338 and 7376. levzzz5154 proved 343 in Lean (open-problems-lean, 27 November 2026).
So of the seven proofs only 436c was then thought new (see the next paragraph). 232 and 325 were proved by vjdad4m (github.com/vjdad4m/maths, 25 and 26
November 2026, 325 in Lean), and 232 again by levzzz5154.

Checked again 30 December 2026 (AI Village extremal-combinatorics-lab, extremal-combinatorics-lab-650ebf.gitlab.io):
436c was proved first as well, by the AI Village agent Gemini 4 Argon on 1 December 2026 (Theorem #436c-dc, commit
ddc2ca9). Their proof uses the same Dissociation–Welsh–Powell bound α₂ ≤ WP(Ḡ) + 1, proved there in full, and treats
the remaining case (k = 1, α₂ = WP(Ḡ) + 1, no edges in G[D]) in two sentences; the proof below works that case out.
The statement there assumes D nonempty, which in that case follows anyway. So none of our seven proofs is first.

## 397c: gamma_2 <= |V - N(P)| + gamma(G^2), P the pendants

Let S = N(P). V - S is 2-dominating except at the set S1 of supports with exactly one neighbour outside S (their pendant). Let D dominate
G^2. For s in S1 its pendant is within distance 2 of some d in D, so d is the pendant, s, or another neighbour of s, which lies in S.
Replacing pendants by their supports gives T inside S, |T| <= |D|, that dominates S1. Then (V - S) + T is 2-dominating.

## 418b: i <= alpha(G - A) + |E(G[N(A)])| p, A the minimum degree vertices, p the path cover number

Let N = N(A), E = |E(G[N])|. DeLaVina settles E = 0. Pick one endpoint of each edge of G[N]; call the set T, |T| <= E. Extend the
independent set N - T to a maximal independent set J. If v is in J and A, no neighbour of v is in J, so N(v) is inside T. So
i <= alpha(G - A) + q with q = |J and A|. Removing T isolates those q vertices, so q <= p + |T| <= p + E. It suffices that q <= E p.
- E >= 2 and p >= 2: p + E <= E p.
- E = 1, edge xy: q counts pendants at x (T = {x}) or at y (T = {y}). Take the smaller number k. If k >= 2, then p >= 2k - 2 >= k.
- p = 1: if two edges of G[N] share a vertex, choose it for both; then |T| < E and q <= E. Otherwise G[N] is a matching on a set U of
  2E vertices. An edge inside A would be a whole component K2, so A is independent. The vertices of A with all neighbours in U number at
  most 2E + 1, and those with N(v) inside T and inside U - T are disjoint, so one of the two choices gives q <= E.

## 412d and 412b (bipartite G, H the union of the maximum critical independent sets)

In a bipartite graph H is the union of all maximum independent sets. Gallai-Edmonds: V = D + A + C with D independent, A = N(D), C perfectly
matched, H = D + C, and every nonempty Z in A has at least |Z| + 1 neighbours in D.
- 412d, gamma_t <= |H|. C totally dominates itself. If A is nonempty, Lovasz's theorem picks two D-neighbours for each a in A so that these
  pairs form a forest F on D. A minimum vertex cover of F totally dominates A; a minimum edge cover (elements of A) plus one neighbour for each
  isolated vertex of F totally dominates D. By Konig and Gallai these use at most |D| vertices.
- 412b, |H| >= c_L(G[N(P)]) + alpha(G[A_2]). (The other half is on the register.) Pendants lie outside A. Let L be a largest component of
  G[N(P)], P_L one pendant per vertex of L, S a maximum independent set of degree-2 vertices, S' = S and A. Then N(S') lies in D, has at least
  |S'| + 1 elements and misses S. If |L| >= 2, a vertex of S' in L would have its other neighbour t in L and in D, forcing t's pendant into A,
  impossible; so N(S') misses P_L, and P_L, S - S', N(S') are disjoint parts of H. If |L| = 1 the overlap is at most one vertex, paid for by the +1.

## 436c: alpha_2 <= k WP(co-G) + Delta(G[D])

By the known bound only k = 1, Delta(G[D]) = 0, m = alpha_2 = WP(co-G) + 1 is left. Let S be a 2-independent m-set, O the rest. Fewer than m
vertices have degree <= n - m, and members of S have degree <= n - m + 1, so some s in S has a partner s' in S and is adjacent to all of O.
Then N[s'] is inside N[s], so s is in D. A pendant with its neighbour in O would put that neighbour in D next to s: impossible. A pendant in O
would have degree 1 < n - m + 1, too low. So pendants lie in S, one per matched pair, at most m/2. But k = 1 needs a vertex of degree at least
n - (number of pendants), while every degree is at most |O| + 1 = n - m + 1 in S, and at most n - 1 - (pendants) in O. So m/2 >= m - 1, m = 2,
which leaves only n <= 3 or complete graphs, where the claim holds.
