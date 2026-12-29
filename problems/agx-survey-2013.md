# Open conjectures of the AutoGraphiX survey (GERAD G-2013-12): average distance, radius and remoteness

## Statement

### Source

M. Aouchiche, G. Caporossi, P. Hansen and C. Lucas, *Variable neighborhood search for extremal graphs 28: AutoGraphiX
after fifteen years*, Les Cahiers du GERAD G-2013-12 (2013). The average-distance conjectures are repeated in
G-2016-90 (Aouchiche, Caporossi, Hansen, Mladenović and Lucas, *Finding conjectures in graph theory with AutoGraphiX*)
as Conjectures 1 and 2. Table 8 of G-2013-12 lists bounds found in the 2006 thesis of Aouchiche.

Conjecture 3.3 (from Aouchiche and Hansen, Graph Theory Notes N. Y. 56, 2009): for a connected graph on n vertices with
minimum degree δ ≥ 3, the average distance satisfies
l ≤ (n+1)/(δ+1) − (2δ² − 14δ + 36)/n + (12δ² − 75δ + 150)/((δ+1)(n−1)), reachable only when n = (δ+1)k + 2, k ≥ 2,
by the graph (b) described in the survey. Conjecture 3.2, for n = (δ+1)k, is
l ≤ (n+1)/(δ+1) − 4δ/n + (4δ² − δ − 2)/((δ+1)(n−1)), attained by the Kouider–Winkler chain of cliques (graph (a)).

Table 8, status O (open): r/ρ ≤ 2 − 4/(n+1) for odd n (radius over remoteness; printed page 36);
r − Ra ≤ ⌊n/2⌋ − (n − 3 + 2√2)/2 and r/Ra ≤ 2⌊n/2⌋/(n − 3 + 2√2), with the path as the extremal graph (printed page 37).

## What is known

Searched 29 December 2026: web, arXiv, OpenAlex, hexagonmath.org (title and abstract
search), GitHub (including google-deepmind/formal-conjectures) and the Palomar registry, plus the survey of
Aouchiche and Rather on proximity and remoteness (arXiv 2310.12777), and Zenodo (searched again by hand on 29 December
for AutoGraphiX, Aouchiche, average distance with minimum degree, and remoteness with radius). We found no paper that proves or refutes Conjecture 3.3 or these rows of
Table 8.

Later the same day we found that the AI Village project (gitlab.com/ai-village-agents/village/graffiti-verification,
README sections 7kt and 7ku) had refuted the three Table 8 rows on 15 and 16 September 2026, as Conjectures A.355,
A.361 and A.363 of the 2006 thesis of Aouchiche, with the same 9-vertex graph (HCOethk), twinned even cycles and the
same tree (their "V-path"). Those failures are theirs and are listed as found first by others. Their README has
nothing on Conjecture 3.3.

Related results that are proved: ρ − r ≥ (3 − n)/4 for odd n (Wu and Zhang; Hua, Chen and Das, DAM 2015), which the
family below satisfies; Hua and Das (DAM 2014) settled other proximity and remoteness conjectures, on degrees, girth
and clique number, not on radius. For the Randić index, R ≥ r for every connected graph other than the even paths was conjectured by
Caporossi and Hansen (2000) and is claimed proved in arXiv 2612.21083 and hexagonmath 2612.02797 (December 2026); it
does not decide the odd-order rows, which ask for R ≥ r + √2 − 1.

The original 2009 paper on average distance was not available to us. Its abstract (GERAD G-2008-35, read 29 December)
says conjectures were given for minimum degree 3, 4 and 5, plus two for n = (δ+1)k and n = (δ+1)k + 2, so the general
form for every δ ≥ 3 may be the surveys' own. The 2013 and 2016 surveys state it for every δ ≥ 3, and that is the
statement refuted here.

## What we checked

### Average distance and minimum degree, 28–29 December 2026

`src/agx_survey/avgdist_delta.py` builds graphs (a) and (b) for 3 ≤ δ ≤ 12 and 2 ≤ k ≤ 6 and compares their exact
average distance with both bounds. Graph (a) meets Conjecture 3.2 with equality in every case. For δ ≥ 6 both graphs
exceed the bound of Conjecture 3.3; for δ = 3, 4, 5 graph (b) meets it exactly and graph (a) stays below.
`src/agx_survey/layered_dp.py` finds the exact maximum of the Wiener index over graphs made of complete layers with
consecutive layers completely joined (minimum degree at least δ): for δ = 3, 4, 5 up to 40 vertices it never exceeds the
bound, and for δ = 6 it exceeds it at many orders, not only those of graphs (a) and (b). `src/agx_survey/avgdeg.c` on all
connected graphs on 10 vertices (from nauty's geng): the maximum for δ = 3 is the graph `I?`cspoX?`, exactly on the
bound; for δ = 4 and 5 the maxima are below it. On 11 vertices, all 577,076,528 connected graphs with minimum degree at least 3
(nauty's geng, on the Colab machine, 29 December): the largest average distances are 141/55, 118/55, 82/55 and 7/5 for
δ = 3, 4, 5, 6, all below the bound. As printed, the statement has no lower bound on n and fails for a few
tiny graphs: K₅ (δ = 4, l = 1 > 0.9), and some graphs on 6 and 7 vertices with δ = 4 or 5.

### Table 8, 28 December 2026

`src/agx_survey/agx20.c` computes the 20 invariants of the table (radius, remoteness, proximity, Randić index and the
others) for every connected graph up to 10 vertices (11.7 million at n = 10) and records the extremes of their sums,
differences, ratios and products; the values agree with networkx on samples. For r/ρ the maximum on 9 vertices is the
single graph `HCOethk`, the 6-cycle with every other vertex doubled, with 12/7 > 8/5. `src/agx_survey/rrho_blowup.py`
searches cycles with some positions doubled at every odd n from 9 to 31: all exceed the bound, and the family
C_{2q} with every other vertex doubled exceeds it for every odd q ≥ 3. `src/agx_survey/anneal_rrho.c` (simulated
annealing) found nothing larger. For r − Ra and r/Ra, `src/agx_survey/treepr.c` on all trees of odd order up to 19
(from gentreeg) and the exhaustive run above find the path with one extra leaf at its second vertex as the maximum, with
r − Ra = 2 − 2/√3 − 1/√6 − 1/√2 ≈ −0.270 against the bound 1 − √2 ≈ −0.414.

The same runs found no counterexample to the other rows of Table 8 that we compared, nor to the distance signless
Laplacian Conjectures 4.1, 4.2 and 4.5 to 4.7 of the distance-spectra survey up to 10 vertices. The Hansen–Lucas bound
q₁ − χ ≤ (3n − 8)/2 (Conjecture 4.2 of G-2013-12) fails from 11 vertices, but He, Jin and Zhang had already disproved
it (arXiv 1209.3214, Linear Algebra Appl. 2013). The bound π − Ra ≤ 1 − √(n − 1) of Table 8 fails for 4 ≤ n ≤ 8 (the
path P₄ gives 5/6 − √2 > 1 − √3) and holds at 9 and 10 vertices, so those are small exceptions only.

### Table 9, 29 December 2026

Table 9 of the survey lists the conjectures of Hansen and Lucas on the signless Laplacian index q₁. Its row for the
product with the proximity π (the least average distance from a vertex) gives the upper bound q₁ · π ≤ 2n − 2, attained
by Kₙ, as open. `src/agx/sweep_qpi_ra.py` over all connected graphs up to 10 vertices (11,716,571 at n = 10) finds the
bound true up to 9 vertices and false at 10: the graph `ICQRDitlW`, a K₆ with one more vertex joined to three of its
vertices and a path of three vertices hanging from that vertex, has π = 5/3 and q₁ ≈ 10.8102, so q₁ · π ≈ 18.017 > 18.
The kites Ki(n, k), a clique with a path attached, fail from 11 vertices (Ki(11, 6) gives 20.44 > 20).
`verify/check_agx_q1_proximity.py` decides both cases exactly, by counting the roots of the characteristic
polynomial above (2n − 2)/π. Zixuan He refuted the bound first (Zenodo,
[doi:10.5281/zenodo.25039169](https://doi.org/10.5281/zenodo.25039169), 2026), with the kite Ki(13, 6) and
q₁ · π ≥ 80/3 > 24 against the finite-order inequality of Conjecture 22 of Hansen and Lucas (Linear Algebra
Appl. 432 (2010) 3319–3336). We could read only the record's description, not the paper. The conjecture's other
clause, that Ki(n, ⌊n/2⌋) is the maximiser from 14 vertices, was refuted by He and by J. Nistal in the GitHub project
n1stal/conjecture-lab (`hansen-lucas-spectral-products`, with Lean). The 10-vertex graph is the smallest
counterexample to the inequality.

Two more rows of Table 9 name an extremal graph without a formula (structural open). For q₁/a, with a the algebraic
connectivity, the maximiser is said to be the kite Ki(n, ⌈n/3⌉ + 1). For q₁ · ρ, with ρ the remoteness, it is
Ki(n, ⌈(n + 4)/2⌉). `src/agx/sweep_qa_qrho.py` over all connected graphs up to 9 vertices finds a kite as the maximiser
in every case, but not the printed one. For q₁/a the best clique size is 2, 3, 4, 4, 5 for n = 5 to 9. At n = 9 both
readings of the formula, ⌈n/3⌉ + 1 and ⌊n/3⌋ + 1, give 4, and Ki(9, 5) has q₁/a ≈ 44.1488 against 42.9837 for
Ki(9, 4) (`verify/check_agx_q1_over_a.py`, exact). Among kites the printed size is not the best for any n from 14 to
150; the best clique has about 0.45n vertices. For q₁ · ρ the best clique size is 4, 4, 5, 6, 6 for n = 5 to 9,
against the printed 5, 5, 6, 6, 7. Conjecture 23 of Hansen and Lucas, the source of this row, names the kite only
for n ≥ 10; in that range Ki(11, 7) already beats Ki(11, 8), 48.72 against 48.12. Both rows were refuted first. Zixuan He's records on Zenodo cover q₁/a
([doi:10.5281/zenodo.25039157](https://doi.org/10.5281/zenodo.25039157)) and q₁ · ρ (the record cited above, with
the kites Ki(100s, 58s)), and Nistal's `hansen-lucas-spectral-products` covers q₁ · ρ at every order 10N, N ≥ 100. The essay `hansen-lucas-spectral-ratio` of the GitHub project n1stal/conjecture-lab gives a
7-vertex kite for q₁/a under the reading ⌊n/3⌋ + 1. Other records of He treat further rows of the same table.

## Result

Conjecture 3.3 is false for every δ ≥ 6: two copies of K_{δ+1} joined by an edge exceed the bound by
(2δ³ − 25δ² + 101δ − 134)/((δ+1)(2δ+1)), which is 4/91 for δ = 6 (l = 25/13 > 171/91 on 14 vertices), and the stated
extremal graph (b) also exceeds it. The odd-n bound on r/ρ in Table 8 is false for n = 9 (12/7 > 8/5) and for every
n = 3q with q odd. The odd-n bounds on r − Ra and r/Ra are false for every odd n ≥ 5. The Table 9 bound q₁ · π ≤ 2n − 2, refuted first by Zixuan He, fails first at 10 vertices. The kites named for the maxima of q₁/a and q₁ · ρ in Table 9 are not the maximisers (both found first by others). Proofs:
[notes/autographix-survey.md](../notes/autographix-survey.md); check: `python verify/check_agx_survey.py`.
