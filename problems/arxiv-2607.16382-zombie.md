# Zombie damage conjectures (Davila, Theo-Conjecture)

## Statement

### Source

Randy Davila, *The Zombie Damage Number of a Graph*, arXiv 2607.16382v1 (17 July 2026), Section 7:
Conjecture 21 (chordal: dmg = zdmg ≤ ⌊γ_c/2⌋), Conjecture 22 (claw-free: zdmg ≤ 4 dmg), Conjecture 24 (bridgeless cubic,
n ≥ 10: zdmg = n). All three were produced by an automated conjecturing loop.

## What is known

Checked 28 December 2026: Proved by others before our search: L. Rudolph, Palomar registry PALOMAR-2026-09-10-000001 (September 2026), in Lean. Every connected bridgeless cubic graph other than K4, K3,3, the triangular prism and the cube has full zombie damage, so Conjecture 24 holds for every n ≥ 10.

### Prior work

Found *after* our searches (25 December 2026): Conjecture 22 was refuted on 16 December 2026 in
[the-omega-institute/trureturing](https://github.com/the-omega-institute/trureturing) (`DavilaClawFreeRefutation`, a 15-vertex
graph with zdmg = 15 and dmg ≤ 3, checked in Lean), with a parallel entry at Lean4Human. Conjecture 21 was refuted there too,
and by a 12-vertex chordal graph in pranprann/g12-chordal-counterexample. Both refutations are theirs.

## What we checked

### Tools

`src/damage/damage.cpp` solves both games exactly by retrograde analysis over (pursuer, robber, damaged set). It reproduces
every value the paper proves: zdmg(C_n) = n for n ≥ 5, zdmg(K_{a,b,...}) = a + b − 2, dmg = zdmg on paths, and full damage on
Petersen but not on K4, K3,3, the prism or the cube. `verify/check_zombie_damage.py` is an independent Python solver (explicit
two-phase states, global value iteration, networkx for claw-freeness).

| Conjecture | Range | Result |
|---|---|---|
| 22 (claw-free) | all connected claw-free graphs, n ≤ 9 | **fails first at n = 9**: 151 graphs with dmg = 2, zdmg = 9 (`research/data/zombie/clawfree9_counterexamples.txt`); none with n ≤ 8. Both solvers agree on the two checked. |
| 22, families | C_m plus a triangle on one edge plus a path of p vertices at its apex, n ≤ 16 | ratio up to 5 (C6, p = 3, n = 10: dmg 2, zdmg 10) |
| 21 (chordal) | all connected chordal graphs, n ≤ 9 (13,947) | holds; consistent with the published 12-vertex counterexample |
| 24 (bridgeless cubic) | all, n = 10, 12, 14 (579 graphs) | holds |
| 24 | n = 16, all 3,874 bridgeless cubic graphs (count matches nauty + bridge filter) | zdmg = n for every graph |

The smallest 9-vertex example with fewest edges, `H?bB@`S`: a 6-cycle 1-6-2-7-3-8, a triangle 1-8-5 on one of its edges, and the
path 5-0-4.

## Result

Conjecture 22: refuted by others first; our addition is that the smallest counterexamples have 9 vertices (151 of them).
Conjecture 21: refuted by others; holds for n ≤ 9. Conjecture 24: proved by others (L. Rudolph, Palomar PALOMAR-2026-09-10-000001, September 2026, Lean); our search agrees for n = 10 to 16.

### Lesson

Run `nontheorems priorwork` with the conjecture's key phrase, *including GitHub issues*, before writing a solver.
Here it would have shown the refutation in a minute.
