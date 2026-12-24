# Status (24 Dec 2026)

## Counterexamples
| Problem | Result | Novelty | Evidence |
|---|---|---|---|
| WOWII 425e | FALSE: 14 vertices, and an infinite family with unbounded gap | no earlier refutation found | [note and proof](problems/wowii-425e.md), `verify/check_425e.py` |
| WOWII 267, 281, 287, 308, 399b, 401b, 422c, 425d | FALSE, found again here by hand | already published by others | [table](problems/wowii-rediscovered.md), `verify/wow2_independent.py` (all but 401b) |

## Exhaustive searches with no counterexample
| Problem | Range |
|---|---|
| WOWII 40, 84, 189, 199 | all connected graphs, 3 to 11 vertices |
| WOWII 133 | all connected C4-free graphs, 4 to 15 vertices |
| Erdos 699 | to 2*10^6 (others reached 2*10^10); retired |

## Shown true here (not reviewed by anyone else)
WOWII 318 (hand proof) and 343 (computer-assisted, all trees): [notes](problems/wowii-leftovers.md)

## Next
1. New source outside WOWII, which is now heavily worked by others: choose one with a prior-work check first.
2. Smallest order for 425e (12 or 13 possible?).
3. Reuse the tree dynamic program of 343 on other open tree conjectures: it settles all sizes at once.
4. WOWII 154; Erdos 151, 488, 617, 149.

## Lesson
Search GitHub, Palomar, Zenodo, formal-conjectures and the AI Village log BEFORE building anything.
Nothing has been submitted or published outside this private repository.
