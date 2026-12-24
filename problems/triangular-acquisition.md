# Total acquisition on the triangular grid (arXiv 2612.32412, Conjecture 5.21)

**Statement.** T_n is the triangle of side n cut into n^2 cells, one token per cell. A stack may move onto a neighbouring non-empty stack at least as high.
a_t(T_n), the least number of stacks left, is claimed to equal ceil((n^2+2n+10)/8) for n = 5 and every n >= 7.
Equivalently: fewest parts in a partition of T_n into the 19 "constructible footprints" (Theorem 2.7 of the paper).

**Known (v2, 22 December 2026).** Upper bound proved for n >= 7; equality for n <= 12 and n = 14. First open case: a_t(T_13) is 25 or 26.
Prior work, searched 24 December: GitHub issues and Zenodo show no claim on this conjecture.

## Result here: a_t(T_13) = 26 (the conjecture holds at n = 13)
`src/dec2026/acqexact.cpp` shows 25 parts are impossible. Method: linear-programming weights bound the loss of any partial tiling; everything over the allowed loss
(K - weight of T_n, here 0.4540) is discarded, everything else is kept. 86,581 states at the peak, under a second.
Controls: it reproduces the paper at n = 7-12 (K one below the value impossible for all six; K equal to the value possible for n = 7, 8, 9).
Independent check `verify/check_acq.py` (other tile generator, integer weights, other scan order): agrees for n = 7, 8, 9.
**Its n = 13 run had not finished when this was written, so the result has one program behind it.** Not reviewed by anyone else.

## Attempts to break it for large n
The formula says the total deficit (sum of 4 - up cells over the parts) is about n/2. A smaller growth rate would refute it for all large n.
- A straight side costs nothing: strips 2 rows high tile with 8-cell footprints (`ring.py`), and the half-plane relaxation has deficit 0 to depth 8 (`edge.cpp`). So the cost is not along one side alone.
- Counting: the triangle has n more up cells than down cells, and only 7-cell footprints absorb that without deficit. Open: can enough of them be used cheaply?
- Slices of T_n with straight cuts, heights 4-8, 10 and 12, at the sizes tried (n = 12-21): every deficit tested below or just above the conjectured rate is impossible (`slice.py`). Interlocking cuts are not covered.
- Beam search (`beam.cpp`, width 20,000): matches the conjecture for n = 8, 10, 12, 13, 15, 16; worse than it for n = 19, 20, 24, 27, 32. This says nothing about those n.
- SAT (`acqsat.py`): timeouts at n = 19, 24, 32 one part below the conjecture.

Running when written: exact search for n = 14 (29 parts, control), 17 (41), 15 (33), 16 (37).
