# Status (2026-12-24 05:50 EST)

**Confirmed new counterexamples: 0**

## Running
| Job | Scope | Output (Ubuntu) |
|---|---|---|
| wowii11 | WOWII 40, 84, 189, 199 on all 1,006,700,565 connected graphs with 11 vertices | `~/hunt/out/wowii11` |
| w133_15 | WOWII 133 on all connected C4-free graphs with 15 vertices | `~/hunt/out/w133_15` |

## Results
| Conjecture | Range finished | Hits | Prior range found |
|---|---|---|---|
| [WOWII 40, 84, 189, 199](problems/wowii.md) | all connected graphs, 3-10 vertices | 0 | up to 9 |
| [WOWII 133](problems/wowii.md) (C4-free case) | all connected C4-free graphs, 4-14 vertices | 0 | not run |
| [Erdos 699](problems/erdos-699.md) | retired: others reached 2e10 | 0 | 2e10 |

## Dropped after status check
| Conjecture | Why |
|---|---|
| TxGraffiti 3 (i <= mu*, regular graphs) | refuted, 50-vertex cubic graph (see arXiv:2609.10783) |
| TxGraffiti 1, 2, 4 | proved / refuted / refuted in 2026 |
| WOWII 72 | refuted, 17 vertices (doi 10.5281/zenodo.24662163) |
| WOWII 61, 96 | listed as proved (Palomar registry) |

## Next
1. Domination vs edge domination for regular graphs of degree 4, 5, 6: cubic is refuted and degree >= 7 proved; no result found for 4-6. Recheck, then search.
2. WOWII 189 and 199: larger structured graphs (clique/independent blow-ups of small graphs).
3. WOWII 84 on 12+ vertices: only graphs with a leaf matter.
4. Status and prior-range check: Erdos 151, 488, 617, 149.
5. Read the current official WOWII PDF for open conjectures missing from formal-conjectures.
6. OEIS conjectures left unsolved by the 2026 benchmark runs.
