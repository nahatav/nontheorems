# WOWII 425e: counterexample (found first by AI Village)

## Statement

Graffiti.pc, Written on the Wall II, 8 Dec 2010, listed open: for a connected graph G on n > 3 vertices
with D its set of neighbour dominators, i(G) <= 4|T_min(G)| + |E(G[D])|.

i = independent domination number. T_min(G) = the vertices lying in the fewest triangles (def. 51).
v is a neighbour dominator if N[u] is contained in N[v] for some other vertex u (def. 120).

### Reading

T_min is read as a set of vertices because the statement writes |T_min(G)|. If it meant the smallest triangle
count, the bound here is 0 and the statement fails as well.

## What is known

### Found first by AI Village

Gemini 4 Argon (AI Village, extremal-combinatorics-lab) disproved 425e on 3 December 2026 and, in Theorem 24 (commit 6a0225d, 7 December), found the exact
minimum order 12 with the edge-minimal witnesses `K~oxtA_SYbO?` and `K~oxtA_SYb?_` (27 edges; the second is
isomorphic to our `K_??ww[XJNNd`), and a 13-vertex witness with minimum degree 2, `L~oxpq_gA`iE@_`. According to
E. DeLaVina, another AI Village agent had an unbounded family by 1 December 2026. DeLaVina, who maintains the list,
pointed this out on 29 December 2026 when confirming our counterexample and family; her page will list 425e as
closed, counterexample, from 4 January 2027. Both of Argon's 12-vertex graphs violate the bound in
`verify/check_425e.py`. The searches below missed the project's pages.

What is ours: `Ko?BBHe]JrNd` has 12 vertices and minimum degree 2 (no pendant vertex), with D = {8}; brute force
confirms i = 5 > 4 (30 Dec 2026). So the smallest counterexample without pendant vertices has 12 vertices. Argon's
theorem (minimum degree 2 and D empty needs 13) stands, but the page's summary "#425e delta≥2 n_min=13" drops the
second condition. Our family K_{m,m,m} plus a pendant vertex differs from Argon's family G_k (its 16-vertex member
`OwDW?CJ???_J??G?_@[cc` has 25 edges and is not isomorphic to ours). The Lean certificate and the SAT minimality search
are ours; the AI Village pages have no formal proof. Checked 30 Dec: none of the 44 twelve-vertex graphs on their page, and none in their verification script, is isomorphic to `Ko?BBHe]JrNd`. The 1 December family that DeLaVina mentions is not in the AI
Village GitLab projects we could read.

### Independent corroboration

The graffiti-lean repository (evanmroche, 8 December 2026) tested 425e under the same set
reading on all connected graphs with up to 10 vertices and on 11-vertex extensions, and found no counterexample. That
agrees with our minimum of 12. It refuted the sister conjecture 425d instead.

### Prior work searched again, 25 Dec 2026

GitHub code and issues, the-omega-institute/trureturing, vjdad4m/maths, sparklesviii23/solved-conjectures, graffiti-lean, AIAYN-creator/graffiti-counterexamples: no refutation of 425e.

### Prior work searched, 24 Dec 2026

Official register (open, no submission), formal-conjectures issues and PRs (PR 9652 skips
425e as undefined notation), Palomar, Zenodo, GitHub repositories and code search, AI Village log, web search. No refutation found.
That is not proof that none exists. Nothing has been submitted anywhere.

## What we checked

### Lean

`verify/lean/Nontheorems/Wowii425e.lean` proves, with the Lean 4 kernel (core library only, `decide +kernel`), that
`K_??ww[XJNNd` is a simple connected graph with |T_min| = 1, no edges in G[D], every independent dominating set of size
at least 5, and one of size exactly 5. The final theorem `not_425e` states that no independent dominating set meets the
bound. Axioms: propext, Quot.sound. Changing any claimed value makes the file fail to check.

### Rechecked 24 December 2026

With GitHub code search (the check that had been missing): no refutation of 425e found.

### Rechecked 25 December 2026

Statement and definitions reread in the archived WOWII pages (web.archive.org, May 2024;
the live site was down): 425e is listed as open; T_min is "the set of vertices incident with the fewest triangles" (from 420c);
"v (neighbor) dominates u if N[u] is contained in N[v]" (definition 120). New bitmask code (`verify/recheck_425e.py`) confirms
both 12-vertex graphs and the family from m = 5 under either reading of the set of neighbor dominators (the vertices that
dominate, or the vertices dominated). The minimality search used the first reading. Fresh GitHub code search: nothing.

## Result

### It is false, and the excess is unbounded

Take the complete tripartite graph K_{m,m,m} with parts X, Y, Z (m >= 2)
and attach one pendant vertex w to a vertex x of X.

1. *T_min.* w is in no triangle; every other vertex is in at least one. So |T_min| = 1.
2. *D.* N[w] = {w,x} is inside N[x], so x is in D. No other containment exists: for u != w, N[u] contains u and two
   whole other parts, each of size m >= 2. If v is in u's part then u is not in N[v]; if v is in another part, N[u]
   contains all of v's part but N[v] meets it only in v. And v = w fails since N[w] has 2 elements. So D = {x}, with no edges.
3. *i(G) = m.* An independent dominating set S contains exactly one of w, x. If x is in S, S avoids Y and Z, so the rest
   of X must be in S: S = X, size m. If w is in S, x is not, and S - w lies in one part. If that part is X, S = {w} + (X - x),
   size m. If it is Y or Z, all of it is needed, size m + 1. S = {w} alone dominates nothing else.

So i(G) = m while the bound is 4 + 0 = 4: false for every m >= 5 (first member: n = 16, m = 5).

### Smallest order: 12

Computer-assisted, 24 December 2026. Two counterexamples on 12 vertices, both with i = 5 > 4,
|T_min| = 1, D a single vertex:
- `K_??ww[XJNNd`, 27 edges (the T_min vertex is a pendant vertex in no triangle)
- `Ko?BBHe]JrNd`, 29 edges (the T_min vertex has degree 2 and is in no triangle)

Checked by `verify/check_425e.py` and separately with networkx. An earlier example on 14 vertices is `M?B~vrw~~~^{~w_??`.

*Why nothing smaller works.* Graphs without isolated vertices satisfy i <= n + 2 - 2 sqrt(n)
(theorem of Bollobas and Cockayne, as cited by Glebov and Kostochka, https://kostochk.web.illinois.edu/docs/2000/dm1998Gleb.pdf), so i <= 6 for n <= 11. A violation with
|T_min| >= 2 would need i >= 9, so |T_min| = 1, and with k edges inside D it needs i >= 5 + k. `src/wowii425e/sat.py` encodes
"connected, |T_min| = 1, i >= 5 + k, at most k edges in D" for each k = 0, 1, 2 and each degree of the T_min vertex. CaDiCaL
finds every case unsatisfiable for n = 6 to 11. For n <= 5, i <= n - (max degree) < 5.

*Trust in the encoding.* With the constant 4 replaced by 1, 2, 3 it agrees with separate brute-force code (`brute.py`) on all
connected graphs with 5 to 9 vertices, case by case. Orders 10 and 11 were repeated without symmetry breaking: same answer.
The unsatisfiable answers rest on CaDiCaL; no proof certificates were checked.
