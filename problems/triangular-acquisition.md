# Total acquisition on the triangular grid (arXiv 2612.32412, Conjecture 5.21)

## Statement

T_n is the triangle of side n cut into n^2 cells, one token per cell. A stack may move onto a neighbouring non-empty stack at least as high.
a_t(T_n), the least number of stacks left, is claimed to equal ceil((n^2+2n+10)/8) for n = 5 and every n >= 7.
Equivalently: fewest parts in a partition of T_n into the 19 "constructible footprints" (Theorem 2.7 of the paper).

## What is known

### Known (v2, 22 December 2026)

Upper bound proved for n >= 7; equality for n <= 12 and n = 14. First open case: a_t(T_13) is 25 or 26.

### The conjecture is FALSE, and others showed it first

https://github.com/Baytowne/solved-problems (stacking-game/triangle-15 and large-triangles, public 23 December 2026; note 10.5281/zenodo.25555484) gives
33 stacks for n = 15 (formula 34), solutions one below the formula for n = 18, 19, 20, 22, 23, 24, a written argument that the formula fails for every n >= 391,
and a_t(T_13) = 26. We have not checked their other claims. Everything below is a rediscovery, found independently one day later.
An earlier version of this note said there was no earlier claim. That was wrong: only GitHub issues and Zenodo had been searched, not GitHub code.

## What we checked

### Rediscovered here: a_t(T_23) <= 73, formula 74

`verify/results/triangular/T23_73.txt` (the 73 footprints) and `T23_73_moves.txt` (456 moves). `verify/play_acq.py` (standard library only, no shared code) rebuilds the
grid from corner points and replays every move under the game's rule: 73 stacks are left.
How it was found: only tilings with 120-degree rotational symmetry (`fold.py`, `foldx.cpp`), which divides cells and allowed loss by three.
Symmetric tilings below the formula were ruled out exactly for n = 16 (37 parts), 18 (45), 20 (55, 56), 21 (60), 22 (67), 24 (78), 25 (85); n = 27 (99) hit the time limit.

### Also rediscovered: a_t(T_13) = 26

`src/dec2026/acqexact.cpp` shows 25 parts are impossible. Method: linear-programming weights bound the loss of any partial tiling; everything over the allowed loss
(K - weight of T_n, here 0.4540) is discarded, everything else is kept. 86,581 states at the peak, under a second.
Controls: it reproduces the paper at n = 7-12 (K one below the value impossible for all six; K equal to the value possible for n = 7, 8, 9).
Independent check `verify/check_acq.py` (other tile generator, integer weights, other scan order): agrees for n = 7, 8, 9, and rules out 25 parts for n = 13
(25,477,032 states at the peak).

### Attempts to break it for large n

The formula says the total deficit (sum of 4 - up cells over the parts) is about n/2. A smaller growth rate would refute it for all large n.
- A straight side costs nothing: strips 2 rows high tile with 8-cell footprints (`ring.py`), and the half-plane relaxation has deficit 0 to depth 8 (`edge.cpp`). So the cost is not along one side alone.
- Counting: the triangle has n more up cells than down cells, and only 7-cell footprints absorb that without deficit. Open: can enough of them be used cheaply?
- Slices of T_n with straight cuts, heights 4-8, 10 and 12, at the sizes tried (n = 12-21): every deficit tested below or just above the conjectured rate is impossible (`slice.py`). Interlocking cuts are not covered.
- Beam search (`beam.cpp`, width 20,000): matches the conjecture for n = 8, 10, 12, 13, 15, 16; worse than it for n = 19, 20, 24, 27, 32. This says nothing about those n.
- SAT (`acqsat.py`): timeouts at n = 19, 24, 32 one part below the conjecture.

The exact searches for n = 14-17 were stopped unfinished: with the conjecture already refuted they no longer matter.
