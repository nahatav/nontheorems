"""Check of Proposition 1 in notes/aouchiche-hansen.md, exactly: for odd n the path P_n, not the cycle C_n,
attains the bound (3n + 1)(n - 1)/(4n) - n/2 on average eccentricity minus remoteness."""
from fractions import Fraction

import networkx as nx


def ecc_minus_rho(G):
    n = G.number_of_nodes()
    dist = dict(nx.all_pairs_shortest_path_length(G))
    ecc = Fraction(sum(max(d.values()) for d in dist.values()), n)
    rho = Fraction(max(sum(d.values()) for d in dist.values()), n - 1)
    return ecc - rho


ok = True
for n in range(5, 26, 2):
    bound = Fraction((3 * n + 1) * (n - 1), 4 * n) - Fraction(n, 2)
    p, c = ecc_minus_rho(nx.path_graph(n)), ecc_minus_rho(nx.cycle_graph(n))
    print(f"n = {n}: bound {bound}, path {p}, cycle {c}")
    ok &= p == bound and c != bound
print("OK: for odd n from 5 to 25 the path attains the bound and the cycle does not" if ok else "FAILED")
raise SystemExit(0 if ok else 1)
