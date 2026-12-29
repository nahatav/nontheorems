# AutoGraphiX products: q1 * pi and R * a

Searches for `notes/vns19-randic-algebraic-connectivity.md` (Aouchiche, Hansen and Zheng 2007, Conjecture 4) and the
Table 9 row q1 * pi <= 2n - 2 of the 2013 AutoGraphiX survey (`problems/agx-survey-2013.md`).

- `sweep_qpi_ra.py`: all connected graphs on n vertices from `nauty-geng -c n` on stdin, batched numpy; prints the
  maximum of q1 * pi and the two smallest values of R * a. At n = 10 it takes about an hour per third
  (`nauty-geng -cq 10 r/3`).
- `tree_ra.c`: every tree on n vertices (`nauty-gentreeg -p n | ./tree_ra n`); one inertia count per tree decides
  whether R * a is below the best path or double comet. Under two minutes at n = 24 and about 20 minutes at n = 26 on one core.
- `ccf_distance_energy.py`: distance energy of every connected graph with n vertices and m edges (`nauty-geng -c n
  m:m`) against Conjecture 5 of Caporossi, Chasset and Furtula; `verify/check_ccf_distance_energy.py` is the exact check.
- `double_comets.py`: R * a for the path and every double comet DC(p, q), p >= q >= 2, for 10 <= n <= 60.

The exact checks are `verify/check_vns19_randic.py` and `verify/check_agx_q1_proximity.py`.
