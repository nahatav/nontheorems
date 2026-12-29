"""Gao, MATCH 93 (2025) 535-547, Conjecture 4.1, with f the atom-bond connectivity weight sqrt((x+y-2)/(xy)).

For 5 <= n <= 9 the hypothesis holds over all trees of order n (the path minimises ABC and the star maximises it, the
reverse for the reciprocal index), but the star minimises ABC + RABC and the path maximises it, so the conclusion
fails. At n = 5 the comparison is exact: ABC + RABC is 14/sqrt 3 for the star and 6 sqrt 2 for the path.
Trees come from networkx.nonisomorphic_trees; values are compared in 50-digit arithmetic, margins printed.
"""
import mpmath as mp
import networkx as nx
import sympy as sp

mp.mp.dps = 50
EPS = mp.mpf("1e-30")

def f(x, y):
    return mp.sqrt(mp.mpf(x + y - 2) / (x * y))

def ti_rti(T):
    d = dict(T.degree())
    ti = sum(f(d[u], d[v]) for u, v in T.edges())
    rti = sum(1 / f(d[u], d[v]) for u, v in T.edges())
    return ti, rti

def main():
    # exact n = 5: star 2 sqrt 3 + 8/sqrt 3 = 14/sqrt 3, path 4/sqrt 2 + 4 sqrt 2 = 6 sqrt 2
    star = 4 * sp.sqrt(sp.Rational(3, 4)) + 4 / sp.sqrt(sp.Rational(3, 4))
    path = 2 * sp.sqrt(sp.Rational(1, 2)) * 2 + 2 / sp.sqrt(sp.Rational(1, 2)) * 2
    assert sp.simplify(star - 14 / sp.sqrt(3)) == 0 and sp.simplify(path - 6 * sp.sqrt(2)) == 0
    assert sp.Rational(196, 3) < 72  # (14/sqrt 3)^2 < (6 sqrt 2)^2, so the star is below the path
    counts = {}
    for n in range(5, 10):
        trees = list(nx.nonisomorphic_trees(n))
        P, S = ti_rti(nx.path_graph(n)), ti_rti(nx.star_graph(n - 1))
        vals = [ti_rti(T) for T in trees]
        hyp = all(P[0] - EPS <= ti <= S[0] + EPS and S[1] - EPS <= rti <= P[1] + EPS for ti, rti in vals)
        assert hyp, f"hypothesis fails at n = {n}"
        sums = [ti + rti for ti, rti in vals]
        assert max(sums) <= P[0] + P[1] + EPS and min(sums) >= S[0] + S[1] - EPS
        margin = (P[0] + P[1]) - (S[0] + S[1])
        assert margin > mp.mpf("0.4")
        counts[n] = len(trees)
        print(f"n = {n}: {len(trees)} trees; hypothesis holds; ABC+RABC star {mp.nstr(S[0] + S[1], 10)} < path "
              f"{mp.nstr(P[0] + P[1], 10)} (margin {mp.nstr(margin, 6)})")
    assert counts == {5: 3, 6: 6, 7: 11, 8: 23, 9: 47}
    print("OK: Gao Conjecture 4.1 fails for the ABC index at every n from 5 to 9")

if __name__ == "__main__":
    main()
