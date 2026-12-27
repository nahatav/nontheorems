"""Spot check of notes/rgood-primes.md in plain Python (the full range 61..397 needs src/colouring/rgood.cpp).
For r = 2, 3, 4, 5 the primes 61 and 67 are r-good: every residue occurs among the first values p_r(N) with
24N = r (mod m). The pair (2, 5), one of the exceptions listed by Chahal, Maji and Patel, gives only 0."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "notes", "figures"))
from rgood_small import residues  # noqa: E402

ok = True
for m in (61, 67):
    for r in (2, 3, 4, 5):
        seen = len(set(residues(r, m, 600)))
        print(f"r = {r}, m = {m}: {seen} of {m} residues in 600 values")
        ok &= seen == m
five = set(residues(2, 5, 200))
print(f"r = 2, m = 5: residues seen {sorted(five)}")
ok &= five == {0}
print("OK: 61 and 67 are r-good for r = 2 to 5, and 5 is not 2-good in the first 200 values" if ok else "FAILED")
sys.exit(0 if ok else 1)
