# AutoGraphForge survivors (arXiv 2609.03478)

## Statement

Machine-generated graph inequalities, published by their authors as surviving conjectures after tests on 348,207 graphs. They are weaker targets than conjectures posed by people, and several people are already refuting them. Results here are unreviewed.

## What we checked

### Method

- `src/agf/inv.py`, `fam.py`, `hunt.py`: exact values by integer programming on structured graphs with 12-48 vertices; matched brute force on 60 small graphs.
- `src/agf/big.py`: certified lower and upper bounds on larger graphs, so a hit needs lower(LHS) > upper(RHS). Zero forcing uses Z >= Z+ >= treewidth >= (well-splitting - 1), with well-splitting bounded by Haemers' separation inequality. The eigenvalues are floating point with a safety margin; every other step is exact.
- `src/agf/known.py`: index of statements already mentioned in public notes (1,013 of 6,522).
- Round 1 covered inequalities only. Round 2 (below) covers every statement form and the forcing-type invariants.

### Round 2 (24 December 2026): 113 more

98 sufficient-condition statements ("relation => class") and 15 inequalities, on 58 distinct graphs. All confirmed by `verify/check_agf2.py`, which has its own parser and bounds, with `verify/exact.cpp` as a second exact solver for graphs of at most 34 vertices (266 of 266 values agreed with the first solver on 14 random graphs).

- These are the weakest targets so far. Many conditions only describe the size of the authors' test graphs, for example "87 <= size => not a tree".
- 10 statements use rainbow domination in the source library's form, where a vertex gets at most one colour. The textbook definition allows sets of colours, so these refutations apply to the library's version only.
- `bd307603` (Eulerian regular => annihilation = matching) was found again here, but `aarushbathula/graph-refutations` already reports it. It is not counted.
- Checked 28 December 2026: 19 of these 113, marked † in the table, had been refuted earlier by M. Llorens Giménez, graffiti-counterexamples v1.0.0 (Zenodo, [doi:10.5281/zenodo.24862411](https://doi.org/10.5281/zenodo.24862411), 5 December 2026; files dated 4 and 5 December; GitHub AIAYN-creator/graffiti-counterexamples), in its file `candidates/agf_rev_refuted.json` (18) and `agf_small_refuted.json` (1). Its identifiers are computed differently, so the earlier search by identifier missed them; the overlap was found by comparing the statements. None of round 1 overlaps. So 139 of our 158 have no earlier refutation that we know of.
- One candidate was dropped as unconfirmed: "23/12 two-rainbow + 1/6 < three-rainbow => not a tree". Another, "K4-free claw-free => three-rainbow <= 4 radius", is also unconfirmed. The second solver hit its limit on both.
- Search: 5 workers for 7 minutes on graphs with 12-32 vertices, plus the large-graph pool with certified bounds. 3,910 statements were open at the start.
- SciPy's solver crashes at random on some inputs. Workers restart with a new seed, and nothing rests on its values alone.

Graphs are in `verify/results/agf_witnesses2.jsonl`. `[a,b]` is a certified interval.

| ID | Statement | n | Values |
|---|---|---|---|
| `bbbbd9fc` | ((((15/4) · sub total domination) + (-3/2)) < triameter) ⇒ ¬regular | 12 | sub total domination = 3; triameter = 10 |
| `fc298cc2` | (((K 4 free)) ∧ (chordal)) ⇒ connected zero forcing ≤ (2 · vertex clique cover) | 12 | connected zero forcing = 9; vertex clique cover = 4 |
| `94a61388` | (((K 4 free)) ∧ (claw free)) ⇒ connected zero forcing ≤ (2 · independence) | 12 | connected zero forcing = 9; independence = 4 |
| `bc7b388a` | (((K 4 free)) ∧ (planar)) ⇒ connected zero forcing ≤ (2 · independence) | 12 | connected zero forcing = 9; independence = 4 |
| `1ca97c15` | (((K 4 free)) ∧ (subcubic)) ⇒ connected zero forcing ≤ (2 · independence) | 12 | connected zero forcing = 9; independence = 4 |
| `75520410` | (((K 4 free)) ∧ (subcubic)) ⇒ connected zero forcing ≤ (2 · vertex clique cover) | 12 | connected zero forcing = 9; vertex clique cover = 4 |
| `41fedb83` | (((claw free)) ∧ (subcubic)) ⇒ connected zero forcing ≤ (2 · sub total domination) | 12 | connected zero forcing = 9; sub total domination = 4 |
| `94cfa6f1` | (((claw free)) ∧ (eulerian)) ⇒ two forcing ≤ (largest laplacian eigenvalue + -2) | 15 | largest laplacian eigenvalue = [10.854091966249682,10.854…; two forcing = 9 |
| `e7bfe25e` | (smallest adjacency eigenvalue ≤ ((-3/2) · residue)) ⇒ ¬chordal | 15 | residue = 2; smallest adjacency eigenvalue = [-3.3740004359483393,-3.37… |
| `1f738762` | (positive semidefinite zero forcing ≤ (((1/17) · residue) + (16/17))) ⇒ connected & triangle free | 20 | positive semidefinite zero forcing = 2; residue = 18 |
| `18daf2cb`† | (positive semidefinite zero forcing ≤ (((1/17) · residue) + (16/17))) ⇒ planar & triangle free | 20 | positive semidefinite zero forcing = 2; residue = 18 |
| `fb0a2f18` | (positive semidefinite zero forcing ≤ (((1/17) · residue) + (16/17))) ⇒ triangle free | 20 | positive semidefinite zero forcing = 2; residue = 18 |
| `7d33b243` | (radius < (((1/6) · three rainbow domination) + (1/2))) ⇒ ¬regular | 20 | radius = 2; three rainbow domination = 10 |
| `fe47c4e2` | (radius ≤ ((1/5) · three rainbow domination)) ⇒ ¬regular | 20 | radius = 2; three rainbow domination = 10 |
| `0bda6975` | (((K 4 free)) ∧ (eulerian)) ⇒ two forcing ≤ (largest laplacian eigenvalue + -2) | 22 | largest laplacian eigenvalue = [6.907117095152983,6.90713…; two forcing = 5 |
| `d852c954` | (((eulerian)) ∧ (regular)) ⇒ double roman domination ≤ (((3/2) · roman domination) + (1/2)) | 22 | double roman domination = 16; roman domination = 10 |
| `e10a8cda` | ((((7/8) · roman domination) + (3/2)) ≤ two rainbow domination) ⇒ ¬cubic | 24 | roman domination = 12; two rainbow domination = 12 |
| `b112d4be` | (((3/2) · slater) = chromatic) ⇒ K 4 free | 24 | chromatic = 6; slater = 4 |
| `28eee0c2` | (((claw free)) ∧ (cubic)) ⇒ positive semidefinite zero forcing ≤ (((2/3) · diameter) + (7/3)) | 24 | diameter = 5; positive semidefinite zero forcing = 6 |
| `4b1f3a5c` | (((claw free)) ∧ (cubic)) ⇒ two rainbow domination ≤ ((4 · burning) + -6) | 24 | burning = 4; two rainbow domination = 12 |
| `da5c399e` | (clique = ((3/2) · slater)) ⇒ K 4 free | 24 | clique = 6; slater = 4 |
| `81e12502` | (slater = (((3/4) · residue) + (-5/4))) ⇒ ¬claw free | 24 | residue = 7; slater = 4 |
| `b3f205da` | (well splitting = (((1/4) · domination) + (1/2))) ⇒ ¬cubic | 24 | domination = 6; well splitting = 2 |
| `7327277f` | (well splitting = (((1/4) · slater) + (1/2))) ⇒ ¬cubic | 24 | slater = 6; well splitting = 2 |
| `cf067e13` | (((eulerian)) ∧ (regular)) ⇒ three rainbow domination ≤ ((4/3) · triameter) | 25 | three rainbow domination = 13; triameter = 9 |
| `0ff1d429` | ((4 · radius) = annihilation) ⇒ ¬subcubic | 26 | annihilation = 16; radius = 4 |
| `a31b7d0b` | (((eulerian)) ∧ (planar)) ⇒ two rainbow domination ≤ (2 · residue) | 27 | residue = 8; two rainbow domination = 18 |
| `5f02a52f` | (((4 · radius) + -2) ≤ vertex clique cover) ⇒ ¬cubic | 28 | radius = 4; vertex clique cover = 14 |
| `6a4b2cdd` | (((cubic)) ∧ (triangle free)) ⇒ two rainbow domination ≤ (((7/2) · radius) + -2) | 28 | radius = 4; two rainbow domination = 13 |
| `f63e0022`† | ((4 · well splitting) < burning) ⇒ ¬eulerian | 28 | burning = 5; well splitting = 1 |
| `cedc82fd` | (average shortest path length < (((1/6) · vertex clique cover) + (5/6))) ⇒ ¬cubic | 28 | average shortest path length = 383/126; vertex clique cover = 14 |
| `d420d373`† | (burning < (((1/7) · two rainbow domination) + (12/7))) ⇒ ¬regular | 28 | burning = 3; two rainbow domination = 10 |
| `09227000` | (minimum degree ≤ ((2/9) · vertex clique cover)) ⇒ ¬cubic | 28 | minimum degree = 3; vertex clique cover = 14 |
| `adf1e30c` | (second largest adjacency eigenvalue < (((6/19) · vertex clique cover) + (-25/19))) ⇒ ¬cubic | 28 | second largest adjacency eigenvalue = [2.610891062284566,2.61091…; vertex clique cover = 14 |
| `713e4e72` | ((((1/2) · total zero forcing) + (5/2)) ≤ average degree) ⇒ ¬triangle free | 29 | average degree = 150/29; total zero forcing = 5 |
| `2873d93f` | ((((11/18) · zero forcing) + (37/18)) ≤ average degree) ⇒ ¬triangle free | 29 | average degree = 150/29; zero forcing = 5 |
| `b40de688`† | (((3/2) · average shortest path length) ≤ radius) ⇒ ¬tree | 29 | average shortest path length = 1040/203; radius = 8 |
| `222a6739` | ((2 · average degree) ≤ clique) ⇒ ¬eulerian | 29 | average degree = 90/29; clique = 7 |
| `bf21af7d`† | (burning = (((1/7) · edge cover) + (10/7))) ⇒ ¬subcubic | 29 | burning = 4; edge cover = 18 |
| `d2e9e1a8` | (positive semidefinite zero forcing ≤ (((1/16) · restrained domination) + (7/8))) ⇒ connected & triangle free | 29 | positive semidefinite zero forcing = 2; restrained domination = 18 |
| `5fb39670` | (positive semidefinite zero forcing ≤ (((1/16) · restrained domination) + (7/8))) ⇒ planar & triangle free | 29 | positive semidefinite zero forcing = 2; restrained domination = 18 |
| `2fda64c9` | (positive semidefinite zero forcing ≤ (((1/16) · restrained domination) + (7/8))) ⇒ triangle free | 29 | positive semidefinite zero forcing = 2; restrained domination = 18 |
| `e23e0b6b`† | (vertex clique cover = (((5/4) · min maximal matching) + (5/2))) ⇒ ¬regular | 29 | min maximal matching = 10; vertex clique cover = 15 |
| `5f0f29c5` | ((((25/16) · clique) + (-9/8)) ≤ second largest adjacency eigenvalue) ⇒ K 4 free | 30 | clique = 4; second largest adjacency eigenvalue = [5.541445244171317,5.54146… |
| `81873c16` | (((K 4 free)) ∧ (cubic)) ⇒ two rainbow domination ≤ ((4 · radius) + -3) | 30 | radius = 4; two rainbow domination = 14 |
| `2828dd22` | (radius < (((3/11) · two rainbow domination) + (5/11))) ⇒ ¬cubic | 30 | radius = 4; two rainbow domination = 14 |
| `b8b2870f` | (slater ≤ (((3/7) · vertex cover) + (-1/7))) ⇒ ¬tree | 30 | slater = 5; vertex cover = 12 |
| `b01e6bf5` | ((chromatic + 2) < slater) ⇒ K 4 free | 31 | chromatic = 4; slater = 7 |
| `491ae489` | (radius = ((1/4) · edge cover)) ⇒ ¬subcubic | 31 | edge cover = 16; radius = 4 |
| `1d8d4fb7` | ((((2/3) · size) + 1) ≤ annihilation) ⇒ planar | 32 | annihilation = 26; size = 37 |
| `c8a21b53` | (radius = ((1/4) · edge cover)) ⇒ ¬cubic | 32 | edge cover = 16; radius = 4 |
| `63506bb1` | ((2 · positive semidefinite zero forcing) ≤ diameter) ⇒ ¬cubic | 36 | diameter = 10; positive semidefinite zero forcing = [3,4] |
| `a4fb9596` | ((2 · positive semidefinite zero forcing) ≤ restrained domination) ⇒ ¬cubic | 36 | positive semidefinite zero forcing = [3,4]; restrained domination = [9,36] |
| `7eb2537e` | (radius = (((2/7) · edge cover) + (-1/7))) ⇒ ¬cubic | 36 | edge cover = 18; radius = 5 |
| `38681967` | (total domination = (((5/7) · matching) + (-6/7))) ⇒ ¬subcubic | 36 | matching = 18; total domination = 12 |
| `6739d9c4` | (largest laplacian eigenvalue < (((1/9) · diameter) + (35/9))) ⇒ connected & planar | 42 | diameter = 11; largest laplacian eigenvalue = [4.999990000000002,5.00001… |
| `125f92ec` | ((((7/6) · slater) + (11/3)) < residue) ⇒ ¬subcubic | 44 | residue = 17; slater = 11 |
| `b1810681` | (positive semidefinite zero forcing ≤ ((2/3) · average shortest path length)) ⇒ connected & planar | 44 | average shortest path length = 263/43; positive semidefinite zero forcing = [3,4] |
| `24a8d82c`† | (average degree < (((1/17) · slater) + (16/17))) ⇒ ¬connected | 52 | average degree = 51/26; slater = 18 |
| `b5f20c3f`† | (average degree < (((1/17) · domination) + (16/17))) ⇒ ¬eulerian | 55 | average degree = 2; domination = [19,20] |
| `21853858` | (radius < (((2/7) · residue) + (5/7))) ⇒ ¬regular | 60 | radius = 4; residue = 12 |
| `2f809ff4`† | (spectral radius < (((1/17) · zero adjacency eigenvalues count) + (32/17))) ⇒ ¬eulerian | 80 | spectral radius = [3.9999899999999946,4.0000…; zero adjacency eigenvalues count = 42 |
| `45545c9a` | (largest laplacian eigenvalue < (((1/14) · residue) + (55/14))) ⇒ planar | 90 | largest laplacian eigenvalue = [4.999990000000012,5.00001…; residue = 23 |
| `3c5a74cb` | (largest laplacian eigenvalue < (((1/14) · residue) + (55/14))) ⇒ planar & subcubic | 90 | largest laplacian eigenvalue = [4.999990000000012,5.00001…; residue = 23 |
| `20097c97` | (largest laplacian eigenvalue < (((1/17) · independence) + (65/17))) ⇒ ¬cubic | 90 | independence = [30,36]; largest laplacian eigenvalue = [4.999990000000012,5.00001… |
| `1f845bd7` | ((((10/3) · radius) + (-1/3)) < residue) ⇒ ¬subcubic | 100 | radius = 7; residue = 25 |
| `d4a9c073` | ((((15/4) · radius) + (-11/4)) < independent domination) ⇒ ¬cubic | 100 | independent domination = [25,34]; radius = 7 |
| `876d6cb8` | ((((15/4) · radius) + (-11/4)) < independent domination) ⇒ ¬subcubic | 100 | independent domination = [25,34]; radius = 7 |
| `36ceea9d` | (((2 · minimum degree) + 1) ≤ well splitting) ⇒ ¬regular | 100 | minimum degree = 6; well splitting = [15,100] |
| `da209e95` | (((4 · radius) + -3) < outer connected domination) ⇒ ¬regular | 100 | outer connected domination = [15,100]; radius = 4 |
| `6485afbe` | ((2 · minimum degree) < well splitting) ⇒ ¬regular | 100 | minimum degree = 6; well splitting = [15,100] |
| `73476071`† | (87 ≤ size) ⇒ ¬tree | 100 | size = 99 |
| `ef1ec915` | (average shortest path length < (((2/19) · independence) + (17/19))) ⇒ ¬cubic | 100 | average shortest path length = 23909/4950; independence = [45,48] |
| `54391c4e` | (average shortest path length < (((2/19) · independence) + (17/19))) ⇒ ¬subcubic | 100 | average shortest path length = 23909/4950; independence = [45,48] |
| `a0bd3ab4` | (average shortest path length ≤ (((1/5) · harmonic index) + (3/5))) ⇒ ¬tree | 100 | average shortest path length = 147/25; harmonic index = 4887/140 |
| `7083f7be`† | (burning < (((2/9) · residue) + (14/9))) ⇒ ¬regular | 100 | burning = 4; residue = 13 |
| `ad0b028c` | (diameter < (((1/3) · residue) + (2/3))) ⇒ ¬regular | 100 | diameter = 8; residue = 25 |
| `6f33b56d` | (diameter < (((1/3) · vertex cover) + (2/3))) ⇒ ¬tree | 100 | diameter = 8; vertex cover = 26 |
| `aab66a4c` | (diameter < (((1/5) · independence) + (4/5))) ⇒ ¬cubic | 100 | diameter = 8; independence = [45,48] |
| `595c06b2` | (diameter < (((1/6) · vertex cover) + (1/2))) ⇒ ¬cubic | 100 | diameter = 8; vertex cover = [52,55] |
| `6438a5bb` | (diameter < (((1/6) · vertex cover) + (1/2))) ⇒ ¬subcubic | 100 | diameter = 8; vertex cover = [52,55] |
| `2e13a625` | (diameter < (((5/14) · residue) + (9/14))) ⇒ ¬subcubic | 100 | diameter = 8; residue = 25 |
| `b672acef` | (diameter ≤ ((1/3) · harmonic index)) ⇒ ¬tree | 100 | diameter = 8; harmonic index = 4887/140 |
| `1a5c65f1` | (radius < (((2/13) · annihilation) + (7/13))) ⇒ ¬subcubic | 100 | annihilation = 50; radius = 7 |
| `201b0a5a` | (radius < (((2/15) · vertex cover) + (3/5))) ⇒ ¬cubic | 100 | radius = 7; vertex cover = [52,55] |
| `cef1d00d` | (radius < (((2/15) · vertex cover) + (3/5))) ⇒ ¬subcubic | 100 | radius = 7; vertex cover = [52,55] |
| `fd66323d` | (radius < ((1/3) · residue)) ⇒ ¬regular | 100 | radius = 7; residue = 25 |
| `1a65c66b` | (radius ≤ ((1/5) · vertex cover)) ⇒ ¬tree | 100 | radius = 4; vertex cover = 26 |
| `91357758` | ((((18/5) · average degree) + (-17/5)) ≤ burning) ⇒ ¬cubic | 120 | average degree = 3; burning = [9,32] |
| `5dda9813` | ((((5/13) · vertex cover) + (48/13)) < independent domination) ⇒ ¬cubic | 120 | independent domination = [30,40]; vertex cover = 60 |
| `23709162` | (burning < (((1/4) · outer connected domination) + (3/2))) ⇒ ¬cubic | 120 | burning = [6,8]; outer connected domination = [30,120] |
| `f83066b2`† | (burning < (((1/9) · matching) + (16/9))) ⇒ ¬subcubic | 120 | burning = [6,8]; matching = 60 |
| `8868ad92`† | (burning ≤ (((2/17) · edge cover) + (26/17))) ⇒ ¬subcubic | 120 | burning = [6,8]; edge cover = 60 |
| `c9821133` | ((((25/13) · sub total domination) + (15/13)) ≤ edge cover) ⇒ ¬subcubic | 127 | edge cover = 85; sub total domination = 43 |
| `01fe8b6b` | ((((9/11) · total domination) + (26/11)) < residue) ⇒ ¬subcubic | 127 | residue = 48; total domination = [43,52] |
| `f97e1945`† | (burning ≤ ((1/6) · vertex cover)) ⇒ ¬tree | 127 | burning = [6,7]; vertex cover = 42 |
| `21b55cc8`† | ((3 · burning) ≤ residue) ⇒ ¬claw free | 150 | burning = [4,5]; residue = 17 |
| `404a95ee`† | (burning ≤ ((4/11) · residue)) ⇒ ¬claw free | 150 | burning = [4,5]; residue = 17 |
| `86cd3e5f` | (diameter ≤ ((2/5) · residue)) ⇒ ¬claw free | 150 | diameter = 5; residue = 17 |
| `42af6599` | ((((2/3) · sub total domination) + (11/3)) ≤ independent domination) ⇒ ¬cubic | 180 | independent domination = [45,56]; sub total domination = 60 |
| `6a81e05a` | (average degree ≤ (((1/17) · domination) + (16/17))) ⇒ planar & K 4 free | 180 | average degree = 3; domination = [45,52] |
| `4bfd0326` | (((2 · minimum degree) + 1) ≤ well splitting) ⇒ ¬cubic | 200 | minimum degree = 3; well splitting = [7,200] |
| `04568d6c` | (burning < (((1/10) · vertex cover) + (17/10))) ⇒ ¬cubic | 200 | burning = [7,9]; vertex cover = [104,113] |
| `12e15c22`† | (burning < (((1/10) · vertex cover) + (17/10))) ⇒ ¬subcubic | 200 | burning = [7,9]; vertex cover = [104,113] |
| `ef746bd3`† | (burning < (((1/6) · restrained domination) + (5/3))) ⇒ ¬regular | 200 | burning = [5,6]; restrained domination = [34,200] |
| `2262d4df`† | (burning < (((3/17) · min maximal matching) + (28/17))) ⇒ ¬subcubic | 200 | burning = [7,9]; min maximal matching = [60,100] |
| `153271d6` | (burning ≤ (((1/5) · outer connected domination) + (8/5))) ⇒ ¬cubic | 200 | burning = [7,9]; outer connected domination = [50,200] |
| `d642f64c` | ((((1/8) · triameter) + (9/4)) < burning) ⇒ ¬tree | 256 | burning = 6; triameter = 28 |
| `2f0aaee7` | ((3 · residue) < matching) ⇒ ¬planar | 289 | matching = 144; residue = 46 |
| `8018107e` | (clique ≤ (((1/9) · connected zero forcing) + (17/9))) ⇒ connected & K 4 free | 300 | clique = 5; connected zero forcing = [29,300] |
| `14877931` | (burning < (((1/4) · zero adjacency eigenvalues count) + (3/2))) ⇒ ¬cubic | 360 | burning = [10,16]; zero adjacency eigenvalues count = 60 |
| `2c0ed6e6` | ((3 · minimum degree) ≤ well splitting) ⇒ ¬cubic | 400 | minimum degree = 3; well splitting = [11,400] |
| `18089203` | (radius < ((2/3) · average shortest path length)) ⇒ ¬subcubic | 511 | average shortest path length = 526336/43435; radius = 8 |

## Result

### 45 statements refuted, each with a stored graph

All 45 were confirmed by separately written code (`verify/check_agf.py`, plus `verify/droman.cpp` as a second exact solver for double Roman domination).

No earlier refutation of these 45 was found in: the source repo's issues and refuted lists, `aarushbathula/graph-refutations` (its 1,081 were excluded before searching), `vjdad4m/maths`, `advayc/autographforge-counterexamples`, `AIAYN-creator/graffiti-counterexamples`, five smaller repos, Zenodo and Palomar. That is a limited search, not proof of priority.

Caveats on novelty:
- `8702d99c` follows at once from the cycle blow-up already published for the same bound without "claw-free" (`vjdad4m/maths`, row 418).
- `45b157e7` was refuted first by sparklesviii23 ([rook-triameter](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/graph-theory/rook-triameter), 6 December 2026), with the 5 × 5 rook's graph; found by our recheck on 30 December 2026.
- `fed20862`, `7bf9e6f0`, `188cf6d6`, `3117e8cc`, `af0e16c1`, `aeab687b`, `dd821cf8`, `4f01ee39` have the same inequality already discussed by others for a different graph class.
- Several statements overlap, so 45 statements are fewer than 45 separate ideas. The witnesses are standard graphs.

### Why they fail

1. Expanders. Random cubic and similar graphs have diameter about log n, while zero forcing, well-splitting, domination and clique cover grow linearly. Any bound of the second kind by diameter, radius, triameter, burning, clique or chromatic number fails at large n.
2. Degree-sequence bounds. Slater number, residue and sub-total number of a d-regular graph stay near n/d, while domination-type numbers can be larger by a factor of order log d.
3. Size-limited fits. Constants fitted to small graphs (such as "double Roman domination of cubic graphs is at most 45").

### Refuted statements

Graphs are in `verify/results/agf_witnesses.jsonl` (sparse6). `[a,b]` is a certified interval, `?` an unused bound.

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
| `45b157e7`† | (((claw free)) ∧ (eulerian)) ⇒ (vertex clique cover + 2) ≤ triameter | 40 | line graph of random 5-regular n=16 seed 1 | triameter = 9.0; vertex clique cover = [8.0,20.0] |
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
