"""Check of notes/cops-attacking-robbers.md with the Python game solver src/cops/cops_check.py.
G13 (13 vertices): 1 cop loses and 2 cops win the ordinary game, so c = 2; against an attacking robber 3 cops lose
and 4 win, so cc = 4. H12 (12 vertices, cubic): 3 cops lose and 4 win against an attacking robber, so cc = 4."""
import os
import sys

import networkx as nx

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "cops"))
from cops_check import cops_win  # noqa: E402

G13 = nx.from_graph6_bytes(b"L?ABEagE`gH``c")
H12 = nx.from_graph6_bytes(b"K?ABEagE`gH_")
ok = G13.number_of_nodes() == 13 and H12.number_of_nodes() == 12 and {d for _, d in H12.degree()} == {3}
for name, G, k, attack, want in [("G13", G13, 1, 0, False), ("G13", G13, 2, 0, True),
                                 ("G13", G13, 3, 1, False), ("G13", G13, 4, 1, True),
                                 ("H12", H12, 3, 1, False), ("H12", H12, 4, 1, True)]:
    got = cops_win(G, k, attack)
    print(f"{name}: {k} cops, {'attacking' if attack else 'ordinary'} robber: cops win {got}")
    ok &= got == want
print("OK: c(G13) = 2, cc(G13) = 4, cc(H12) = 4" if ok else "FAILED")
sys.exit(0 if ok else 1)
