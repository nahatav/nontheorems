# -c3(G) <= p(G) - n(G) <= c5(G) (Ma, Yang, Li 2013): no counterexample; proof written here, NOT reviewed, and someone else claimed a proof first

## Statement

p, n = numbers of positive and negative adjacency eigenvalues; c3, c5 = numbers of cycles of length 3 and 1 (mod 4).
Source: H. Ma, W. Yang, S. Li, *Positive and negative inertia index of a graph*, Linear Algebra Appl. 438 (2013) 331-341, quoted in arXiv 1310.1003.

### Definitions

Signed simple graph: a + edge has type 1, a - edge type 3; the type of a path or cycle is the sum mod 4.  Its parity is the parity of the number of edges.  *Good*: no cycle of type 1.  So all odd cycles have type 3.
Switching (reversing all signs at a vertex) keeps cycle types.  In a 2-connected non-bipartite good graph the signs are unique up to switching (odd cycles generate the cycle space).

## What is known

### Prior claim

A web search engine has indexed github.com/princeanand099/signedgraphs, described as a Lean 4 formalization of Prince Anand's proof of this conjecture through weighted signed graphs,
a classification of the 3-connected cases and a 2-cut decomposition: the same route as below.  On 24 Dec 2026 that address gives 404, so neither the proof nor its date could be checked.
Do not present the result below as new.  It was found here before that page was seen.  The unsigned form of Lemma L is Lemma 5.4 of Bai, Grzesik, Li, Prorok, arXiv 2511.03085, and the proof below follows its outline.

## What we checked

- `src/signature/goodext.cpp`: complete generation of 2-connected non-bipartite good graphs (ear argument in the header): 1, 2, 4, 14, 40, 185, 661, 3126, 13323, 63711, 295701, 1432211, 6910822 for orders 3 to 15; identical to a filter of all graphs (geng) at orders 8, 9, 10.
  3-connected ones: K4 and Petersen only, through order 16.
- `src/signature/sigsearch.cpp`: p > n never occurs with random weights on any of these graphs to order 13 (order 13: 40 weightings each).
- `verify/check_signature.py`, `verify/check_signature_lemma.py` (exact, separate code): the conjecture and the t1, t3 bounds on 1500 random graphs; the bipartite steps; the K4 step; the path expansion; the triple count and the L = 5 matchings; uniqueness of signs; the Petersen facts.
- Not checked by anyone but the author of this file: the case analysis L1, L2, L4 and the minimality argument.
- An earlier version of Lemma L forgot the Petersen graph and was false.

## Result

### Theorem (P)

A real symmetric matrix whose off-diagonal signs form a good graph and whose diagonal is <= 0 has p <= n.

Consequence: -t3 <= p - n <= t1, where t_i is the fewest vertices meeting all cycles of length i (mod 4); t1 <= c5 and t3 <= c3.
Delete t1 vertices (each changes p - n by at most 1); no cycle of length 1 (mod 4) is left, so (P) applies.  For the lower bound use -A: all edges -, and a cycle of length 3 (mod 4) is what has type 1.

### Lemma L: a 3-connected good graph H is bipartite, K4 or the Petersen graph

(T) If x, y on an even cycle C are joined by a path outside C whose parity differs from that of the two arcs, then path + arc has type 3 for both arcs, so the arcs are congruent mod 4.
This happens exactly when arc parity = h(C), where h(C) = type(C)/2 mod 2.

### L1. An even cycle C1 and an odd cycle C2 are never disjoint

Otherwise choose C1 (C2 fixed) with the component K of H - V(C1) containing C2 as large as possible.
- (a) Two disjoint C1-C2 paths can be joined around C2 with either parity, so by (T) their ends on C1 are at distance = h.  Menger gives three; the three arcs sum to |C1|, so 3h is even and h = 0: ends always lie in one colour class A of C1.
- (b) H - V(C1) = K.  Another component D has three neighbours on C1 and a branch vertex joined to them by disjoint paths in D.  By parity, two of these ends are joined by a path R through D with the parity of their arcs.
  K has at least 3 neighbours on C1, one of them inside an arc; replace that arc by R: an even cycle disjoint from C2 with larger K.
- (c) Hence no even cycle disjoint from C2 has its vertex set strictly inside V(C1): its K would be at least as large, and (b) would leave nothing outside.
- (d) Vertices of the other class B have no neighbour in K: rerouting along the three paths would give two disjoint paths with ends in different classes.  So each has a chord.  A chord from B to A closes an even cycle with an arc, against (c).  So these chords join B to B, with even arcs.
- (e) Two crossing chords with arcs p, q, r, s form an even cycle with p and r, missing vertices inside q: against (c).  So they do not cross, and each arc of a chord contains a chord (perhaps itself) with an arc of length 2.
  If the two sides give different chords, replace both 2-arcs: against (c).  If not, |C1| = 4 and the ends of the chord are cut off from K by the other two vertices: contradiction.

L2. An even cycle C1 and an odd cycle C2 never meet in exactly one vertex u.  Choose C1 with the component K of H - V(C1) containing C2 - u as large as possible; h = h(C1).
- (a) A vertex x of C1 - u with a neighbour in K has paths to u through K and round C2 of both parities, so d(x,u) = h (mod 2).
- (b) H - V(C1) = K.  For another component D: an arc-parity path R through D between two neighbours other than u closes an even cycle avoiding u: against L1.  So D has neighbours u, y1, y2 only and R joins u to some y1.
  K has two neighbours on C1 - u, one inside an arc between u and y1; replace that arc: larger K.
- (c) So no even cycle through u has its vertex set strictly inside V(C1).  A chord xy avoiding u has even arcs (otherwise an even cycle avoiding u, against L1).
- (d) h = 1: a vertex at distance 2 from u has no neighbour in K, so it has a chord, with even arcs; both arcs close odd cycles, so they are congruent by (T), which needs h = 0.  Contradiction.
- (e) h = 0: the set F of vertices at odd distance from u has no neighbour in K.  A chord from F to u closes even cycles, against (c).  So F has chords inside F only.  They do not cross (one of the two even cycles avoids u).
  Let x, y be the two neighbours of u on C1.  If xy is a chord: |C1| = 4 is impossible (the fourth vertex and u cut off {x, y} from K); otherwise the arc avoiding u contains another chord with a 2-arc;
  replacing it and x-u-y gives an even cycle avoiding u, against L1.  If xy is not a chord, the chords at x and at y give two different chords with 2-arcs avoiding u; replacing both contradicts (c).

### L3. Two disjoint odd cycles: H is the Petersen graph

Take them with least total length; they have no chords.  A component outside both has two neighbours on one of them, giving an even cycle disjoint from the other: against L1.
So V(H) = V(C1) + V(C2).  A vertex of one with two neighbours on the other gives an even cycle meeting the first in one vertex: against L2.  So the remaining edges are a perfect matching, |C1| = |C2| = L.
For three matching edges of types p_i (odd): with e_i, f_i the types of the even arcs between the other two ends, p_j + p_k = f_i - e_i = e_i + f_i (mod 4).  Sum: 2(p1+p2+p3) = 2 = sum e + sum f.
On one cycle sum e = 2 if all three arcs are odd and 0 otherwise.  So for every triple exactly one of the two cycles has three odd arcs.  There are L(L^2-1)/24 such triples per cycle, so L(L^2-1)/12 = C(L,3), which gives L = 5.
For L = 5 these are the consecutive triples, so the matching takes consecutive triples to non-consecutive ones, hence the 5-cycle to the pentagram: Petersen.

### L4. No two disjoint odd cycles: H = K4

Let C be a shortest odd cycle; no chords; H - V(C) is a forest by L1.  Leaves of its trees have two neighbours on C.
- |C| = 3, two one-vertex trees: K5 minus an edge, all triangles of type 3, so all + after switching, and it has a 5-cycle: contradiction.  Only one: K4.
- |C| = 3, a tree with leaves t1, t2 joined by P; they share a neighbour c1.  |P| even contradicts L2.  |P| odd: with c2 another neighbour of t2, the odd cycles c1 t1 P t2 c1 and c1 t1 P t2 c2 c3 c1 give
  type(t2c1) = type(t2c2) + type(c2c3) + type(c3c1); with the triangles c1c2c3 and t2c1c2 this gives 2 type(t2c2) = 0: impossible for an odd type.
- |C| >= 5: two neighbours of an outside vertex are at distance exactly 2 on C, so there are at most two, and trees have an edge.  Leaf t1 with neighbours v1, v2 and middle v0; types a1, a2 of v_i t1 and b1, b2 of v_i v0; by the triangle-like rule a1 + a2 = b1 + b2.
  If v3 outside {v0,v1,v2} has a neighbour in the tree, two odd cycles through v3 give 2 a2 = 0 (or 2 a1 = 0): impossible.  So the tree sees only v0, v1, v2, and a second leaf sees v1 and v2.
  The path between the leaves is odd by L2, and the cycles closing it at v1, and at v2 v0 v1, again give twice an odd type = 0: impossible.

### Proof of (P)

Take a counterexample A of least order N.  Write s = p - n.
1. Raising the diagonal to 0 keeps s >= 1.  s(A) <= s(A-v) + 1 <= 1, so s(A) = 1.  A null vector with x_v not 0 would give A - v the same inertia, so A is nonsingular; if A - v were singular it would have s = 1; so all A - v are nonsingular.  N = p + n is odd.
   Now p > n survives small changes, so take the edge weights algebraically independent.
2. G is 2-connected: at a cut vertex both sides have s = 0, the reduced diagonal entry r1 + r2 is positive, so side i plus v with r_i > 0 is a smaller counterexample.
3. Let {u,v} be a 2-cut, I one side (a union of components), I' the other; a real edge uv counts with I'.
   I is not bipartite (with u, v, without the edge uv).  Kernel vectors of A[I] extend by 0 to kernel vectors of A, A - u or A - v when they kill the rows of v, u; these are nonsingular.
   - u, v in different classes: so A[I] is nonsingular, s = 0.  Eliminating I changes only the uv entry, by the sum over u-v paths of (sign of the path) x (a square): if not 0, its sign is that of some path.  Smaller counterexample.
   - Same class: the kernel has dimension d <= 1.  If d = 0, eliminating I changes nothing: smaller.  If d = 1, eliminating I leaves the condition v = -c u, c not 0, and the sign of c is realised by a path (c > 0: type 2, c < 0: type 0).
     Identify u and v: every cycle of the new graph comes from a cycle of G of the same type (through that path if it uses both u and v), an edge uv becomes a negative diagonal entry.  Smaller.  The argument with I = {x} (also when I' is empty) shows that all degrees are >= 3.
4. If G is not 3-connected, take a 2-cut {u,v} and a component I with |I| least.  G[I + u + v] with an edge uv is 3-connected.  By 3, applied to the other side, that side is not bipartite or contains the edge uv, so it has an odd u-v path W;
   give uv the sign of type W.  The result H is good and not bipartite, so by Lemma L it is K4 or Petersen.  |I| = 2 or 8 is even and I has a perfect matching, so A[I] is nonsingular with even s;
   s(I) >= -1, because s(A) <= s(I) + s(I') + 2, so s(I) = 0, and minimality of I + u, I + v makes the reduced diagonal <= 0.
   The reduced uv entry: for K4 (all + after switching) it is negative and u-x-y-v has type 3; for Petersen there are u-v paths of 5 and 7 edges, types 3 and 1, so any sign is realised.  Replace I by that edge: smaller counterexample.
5. If G is 3-connected it is not bipartite (bipartite: s = 0), so it is K4 or Petersen, of even order, against 1.  QED
