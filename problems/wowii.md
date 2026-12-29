# Written on the Wall II (Graffiti.pc): 40, 84, 133, 189, 199

## Statement

Statements and "open" status: google-deepmind/formal-conjectures, read 2026-12-24. Original list: DeLaVina, WOWII (not yet read directly).
G is a simple connected graph with n > 1.

| # | Statement |
|---|---|
| 40 | largest induced forest >= ceil((path cover number + largest induced bipartite subgraph + 1)/2) |
| 84 | largest induced tree >= 2 rad(G) / min degree |
| 133 | longest induced path (vertices) >= rad(G) + (average of l(v))^c, l(v) = independence number of N(v), c = 1 if G is C4-free, else 0 |
| 189 | if max_v #{vertices at even distance from v, v included} <= 1 + (second smallest degree), then G has a Hamiltonian path |
| 199 | if largest induced tree - 2 <= vertex connectivity, then G has a Hamiltonian path |

## What we checked

### Reductions used

- 40: proved for traceable graphs, so only nontraceable graphs are tested.
- 84: an induced path on 2 rad - 1 vertices always exists (Erdos-Saks-Sos), which settles min degree >= 2. Only graphs with a leaf are tested.
- 133: the case containing a C4 is proved, so only C4-free graphs are tested. There l(v) = deg(v) - triangles(v).

## Result

Prior search found: exhaustive to 9 vertices (leepokai/conjecture-hunt; 133 not run).
- 40, 189, 199: no counterexample, 3-11 vertices (11,716,571 graphs at n = 10; enumeration totals match the known counts).
- 84: since proved by others in Lean (Palomar PALOMAR-2026-11-03-000005, November 2026, after Gebendorfer's manuscript of 28 October 2026); no counterexample to 11 vertices here.
- 133: no counterexample, 4-15 vertices (8,596,844 graphs at n = 14 and 93,762,704 at n = 15).
- At n = 10: 182 graphs meet 84 with equality; 177 miss 199's hypothesis by one and 31 miss 189's by one. 40 is never within one.

Validation: `verify/check_invariants.py` recomputed every invariant from definitions, with 0 mismatches on 283 graphs (40/84/189/199) and 1,013 graphs (133).

Code: `src/wowii/wowii.cpp` (40, 84, 189, 199) and `src/wowii/w133.cpp` (133); `src/tools/setup_and_test.sh` builds
them and runs the cross-check against `verify/check_invariants.py`.
