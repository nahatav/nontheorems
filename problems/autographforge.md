# AutoGraphForge survivors (arXiv 2609.03478)

Machine-generated graph inequalities, published by their authors as surviving conjectures after tests on 348,207 graphs. They are weaker targets than conjectures posed by people, and several people are already refuting them. Results here are unreviewed.

## Result (24 December 2026)

**45 statements refuted, each with a stored graph.** All 45 were confirmed by separately written code (`verify/check_agf.py`, plus `verify/droman.cpp` as a second exact solver for double Roman domination).

No earlier refutation of these 45 was found in: the source repo's issues and refuted lists, `aarushbathula/graph-refutations` (its 1,081 were excluded before searching), `vjdad4m/maths`, `advayc/autographforge-counterexamples`, `AIAYN-creator/graffiti-counterexamples`, five smaller repos, Zenodo and Palomar. That is a limited search, not proof of priority.

Caveats on novelty:
- `8702d99c` follows at once from the cycle blow-up already published for the same bound without "claw-free" (`vjdad4m/maths`, row 418).
- `fed20862`, `7bf9e6f0`, `188cf6d6`, `45b157e7`, `3117e8cc`, `af0e16c1`, `aeab687b`, `dd821cf8`, `4f01ee39` have the same inequality already discussed by others for a different graph class.
- Several statements overlap, so 45 statements are fewer than 45 separate ideas. The witnesses are standard graphs.

## Why they fail

1. **Expanders.** Random cubic and similar graphs have diameter about log n, while zero forcing, well-splitting, domination and clique cover grow linearly. Any bound of the second kind by diameter, radius, triameter, burning, clique or chromatic number fails at large n.
2. **Degree-sequence bounds.** Slater number, residue and sub-total number of a d-regular graph stay near n/d, while domination-type numbers can be larger by a factor of order log d.
3. **Size-limited fits.** Constants fitted to small graphs (such as "double Roman domination of cubic graphs is at most 45").

## Method

- `src/agf/inv.py`, `fam.py`, `hunt.py`: exact values by integer programming on structured graphs with 12-48 vertices; matched brute force on 60 small graphs.
- `src/agf/big.py`: certified lower and upper bounds on larger graphs, so a hit needs lower(LHS) > upper(RHS). Zero forcing uses Z >= Z+ >= treewidth >= (well-splitting - 1), with well-splitting bounded by Haemers' separation inequality. The eigenvalues are floating point with a safety margin; every other step is exact.
- `src/agf/known.py`: index of statements already mentioned in public notes (1,013 of 6,522).
- Only the inequalities were tested. The 3,845 sufficient-condition statements were not. Rainbow, 2-forcing, power and connected/total forcing invariants had no exact solver, only weak or no bounds.

## Refuted statements

Graphs are in `results/agf_witnesses.jsonl` (sparse6). `[a,b]` is a certified interval, `?` an unused bound.

| ID | Statement | n | Graph | Values |
|---|---|---|---|---|
| `8702d99c` | (((claw free)) ∧ (regular)) ⇒ radius ≤ sub total domination | 20 | search hit | sub total domination = 4; radius = 5 |
| `fed20862` | (((K 4 free)) ∧ (regular)) ⇒ radius ≤ sub total domination | 24 | search hit | radius = 9; sub total domination = 8 |
| `7bf9e6f0` | (((planar)) ∧ (regular)) ⇒ radius ≤ sub total domination | 24 | search hit | radius = 9; sub total domination = 8 |
| `188cf6d6` | ((cubic)) ⇒ radius ≤ min maximal matching | 24 | search hit | min maximal matching = 8; radius = 9 |
| `718789c4` | (((bipartite)) ∧ (cubic)) ⇒ vertex clique cover ≤ ((4 · radius) + -5) | 32 | random bipartite 3-regular n=32 seed 1 | vertex clique cover = 16.0; radius = 5.0 |
| `0585b2c9` | (((eulerian)) ∧ (regular)) ⇒ burning ≤ (((2/9) · sub total domination) + (28/9)) | 32 | C16[2K1] | sub total domination = 8.0; burning = [5.0,9.0] |
| `8391bd64` | ((regular)) ⇒ double roman domination ≤ ((3 · slater) + 3) | 35 | search hit | double roman domination = 17; slater = 4 |
| `4351bdef` | (nontrivial) ⇒ double roman domination ≤ (((13/4) · residue) + (5/2)) | 35 | search hit | double roman domination = 17; residue = 4 |
| `7ab7d491` | ((triangle free)) ⇒ double roman domination ≤ (4 · residue) | 36 | search hit | double roman domination = 17; residue = 4 |
| `b87b8f57` | (((bipartite)) ∧ (regular)) ⇒ double roman domination ≤ (4 · slater) | 36 | search hit | double roman domination = 17; slater = 4 |
| `45b157e7` | (((claw free)) ∧ (eulerian)) ⇒ (vertex clique cover + 2) ≤ triameter | 40 | line graph of random 5-regular n=16 seed 1 | triameter = 9.0; vertex clique cover = [8.0,20.0] |
| `f28b8f82` | (((cubic)) ∧ (triangle free)) ⇒ double roman domination ≤ (((16/11) · roman domination) + (15/11)) | 42 | search hit | double roman domination = 35; roman domination = 23 |
| `2a57492e` | (((claw free)) ∧ (subcubic)) ⇒ vertex clique cover ≤ ((3/2) · diameter) | 48 | random cubic n=16 seed 1, vertices to triangles | vertex clique cover = [16.0,24.0]; diameter = 10.0 |
| `f293a8b6` | ((eulerian)) ⇒ (slater + 2) ≤ triameter | 57 | 14 cycles C5 at a hub | triameter = 12.0; slater = 11.0 |
| `649dd4f5` | (((bipartite)) ∧ (cubic)) ⇒ (slater + 4) ≤ triameter | 60 | random bipartite 3-regular n=60 seed 1 | triameter = 18.0; slater = 15.0 |
| `f44a9ac6` | (((bipartite)) ∧ (cubic)) ⇒ (((1/4) · total domination) + (3/2)) ≤ radius | 60 | random bipartite 3-regular n=60 seed 1 | total domination = [20.0,24.0]; radius = 6.0 |
| `87672ba7` | (((bipartite)) ∧ (cubic)) ⇒ vertex clique cover ≤ (((3/2) · triameter) + -5) | 60 | random bipartite 3-regular n=60 seed 1 | vertex clique cover = 30.0; triameter = 18.0 |
| `45ea11cf` | ((cubic)) ⇒ double roman domination ≤ 45 | 64 | prism C32 | double roman domination = [48.0,57.0] |
| `76d36607` | (((claw free)) ∧ (eulerian)) ⇒ double roman domination ≤ (((8/3) · triameter) + -5) | 75 | line graph of random 5-regular n=30 seed 1 | double roman domination = [25.0,36.0]; triameter = 11.0 |
| `961eaa0f` | (((claw free)) ∧ (connected)) ⇒ well splitting ≤ ((2 · chromatic) + -1) | 75 | line graph of random 5-regular n=30 seed 1 | chromatic = 5.0; well splitting = [12.0,75.0] |
| `fd221b69` | (((K 4 free)) ∧ (claw free)) ⇒ outer connected domination ≤ ((2 · diameter) + -1) | 90 | line graph of random cubic n=60 seed 1 | diameter = 9.0; outer connected domination = [18.0,90.0] |
| `f0f4e772` | (((claw free)) ∧ (subcubic)) ⇒ vertex clique cover ≤ (2 · radius) | 90 | random cubic n=30 seed 1, vertices to triangles | vertex clique cover = [30.0,45.0]; radius = 10.0 |
| `aab7de45` | (nontrivial) ⇒ double roman domination ≤ (((21/8) · triameter) + 3) | 100 | random 3-regular n=100 seed 1 | triameter = 23.0; double roman domination = [75.0,93.0] |
| `d97b101f` | ((cubic)) ⇒ double roman domination ≤ (((42/13) · triameter) + (-87/13)) | 100 | random 3-regular n=100 seed 1 | triameter = 23.0; double roman domination = [75.0,93.0] |
| `3117e8cc` | ((regular)) ⇒ (((1/6) · sub total domination) + (5/3)) ≤ burning | 100 | random 7-regular n=100 seed 1 | sub total domination = 15.0; burning = 4.0 |
| `fc4a8c17` | ((regular)) ⇒ outer connected domination ≤ ((4 · radius) + -3) | 100 | random 4-regular n=100 seed 1 | radius = 5.0; outer connected domination = [20.0,100.0] |
| `af0e16c1` | (((eulerian)) ∧ (regular)) ⇒ burning ≤ (((1/7) · radius) + (31/7)) | 100 | torus 10x10 | radius = 10.0; burning = [6.0,11.0] |
| `e40103c6` | (((K 4 free)) ∧ (eulerian)) ⇒ burning ≤ (((1/7) · diameter) + (31/7)) | 100 | torus 10x10 | diameter = 10.0; burning = [6.0,11.0] |
| `7f9a04b3` | (((cubic)) ∧ (triangle free)) ⇒ (((3/16) · min maximal matching) + (23/16)) ≤ radius | 120 | random bipartite 3-regular n=120 seed 1 | radius = 7.0; min maximal matching = [36.0,50.0] |
| `a7d1e383` | (((K 4 free)) ∧ (cubic)) ⇒ (((2/15) · outer connected domination) + (17/15)) ≤ average shortest path length | 120 | random bipartite 3-regular n=120 seed 1 | average shortest path length = 5.1238; outer connected domination = [30.0,120.0] |
| `c9bb8b3a` | (((claw free)) ∧ (eulerian)) ⇒ outer connected domination ≤ (((4/3) · triameter) + -3) | 150 | line graph of random 5-regular n=60 seed 1 | outer connected domination = [17.0,150.0]; triameter = 13.0 |
| `aeab687b` | (((claw free)) ∧ (connected)) ⇒ well splitting ≤ ((3 · clique) + -3) | 150 | line graph of random 5-regular n=60 seed 1 | clique = 5.0; well splitting = [17.0,150.0] |
| `88ea56ad` | (((claw free)) ∧ (connected)) ⇒ zero forcing ≤ (((5/2) · clique) + (-1/2)) | 150 | line graph of random 5-regular n=60 seed 1 | clique = 5.0; zero forcing = [16.0,92.0] |
| `f23dccd4` | (((claw free)) ∧ (subcubic)) ⇒ outer connected domination ≤ ((2 · diameter) + -1) | 180 | random cubic n=60 seed 1, vertices to triangles | diameter = 17.0; outer connected domination = [45.0,180.0] |
| `23622372` | (((eulerian)) ∧ (regular)) ⇒ positive semidefinite zero forcing ≤ ((3 · average degree) + -4) | 200 | random 8-regular n=200 seed 1 | average degree = 8.0; positive semidefinite zero forcing = [40.0,87.0] |
| `dd821cf8` | (((K 4 free)) ∧ (cubic)) ⇒ positive semidefinite zero forcing ≤ (clique + 4) | 240 | random bipartite 3-regular n=240 seed 1 | clique = 2.0; positive semidefinite zero forcing = [7.0,43.0] |
| `8ae42c1e` | ((cubic)) ⇒ positive semidefinite zero forcing ≤ (((3/2) · clique) + 3) | 240 | random bipartite 3-regular n=240 seed 1 | clique = 2.0; positive semidefinite zero forcing = [7.0,43.0] |
| `4f01ee39` | (((connected)) ∧ (subcubic)) ⇒ positive semidefinite zero forcing ≤ (clique + 4) | 240 | random bipartite 3-regular n=240 seed 1 | clique = 2.0; positive semidefinite zero forcing = [7.0,43.0] |
| `b988bdb3` | (((bipartite)) ∧ (cubic)) ⇒ ((1/2) · positive semidefinite zero forcing) ≤ minimum degree | 240 | random bipartite 3-regular n=240 seed 1 | minimum degree = 3.0; positive semidefinite zero forcing = [7.0,43.0] |
| `5882e8a4` | (((bipartite)) ∧ (eulerian)) ⇒ burning ≤ (((1/2) · radius) + (5/2)) | 240 | random bipartite 4-regular n=240 seed 1 | radius = 6.0; burning = [6.0,7.0] |
| `701f86ea` | (((connected)) ∧ (cubic)) ⇒ well splitting ≤ (burning + 2) | 500 | random bipartite 3-regular n=500 seed 1 | well splitting = [14.0,500.0]; burning = [8.0,11.0] |
| `457a3db4` | (((K 4 free)) ∧ (cubic)) ⇒ well splitting ≤ (burning + 2) | 500 | random bipartite 3-regular n=500 seed 1 | well splitting = [14.0,500.0]; burning = [8.0,11.0] |
| `64db1ba9` | ((cubic)) ⇒ positive semidefinite zero forcing ≤ (diameter + 2) | 900 | random 3-regular n=900 seed 1 | positive semidefinite zero forcing = [24.0,900.0]; diameter = 13.0 |
| `8082f1b1` | ((cubic)) ⇒ zero forcing ≤ (diameter + 3) | 900 | random 3-regular n=900 seed 1 | diameter = 13.0; zero forcing = [24.0,900.0] |
| `76cfb8e7` | ((subcubic)) ⇒ zero forcing ≤ (3 · average shortest path length) | 900 | random 3-regular n=900 seed 1 | average shortest path length = 7.9124; zero forcing = [24.0,900.0] |
