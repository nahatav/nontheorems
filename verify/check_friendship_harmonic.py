"""TxGraffiti Conjecture 4 (arXiv 2507.17780): mu*(G) <= H(G) for connected G, where mu* is the smallest maximal
matching and H the harmonic index. Checks the friendship graphs F_k (k triangles sharing a vertex) exactly: mu* is
found by brute force over all matchings, H with fractions. Equality at k = 3; it fails for every k >= 4."""
from fractions import Fraction
from itertools import combinations


def friendship(k):
    edges = [(0, 2 * i + 1) for i in range(k)] + [(0, 2 * i + 2) for i in range(k)]
    edges += [(2 * i + 1, 2 * i + 2) for i in range(k)]
    return 2 * k + 1, edges


def min_maximal_matching(edges):
    for size in range(len(edges) + 1):
        for chosen in combinations(edges, size):
            used = [x for e in chosen for x in e]
            if len(used) == len(set(used)) and all(u in used or v in used for u, v in edges):
                return size


def harmonic(n, edges):
    deg = [0] * n
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    return sum(Fraction(2, deg[u] + deg[v]) for u, v in edges)


fails = []
for k in range(3, 8):
    n, edges = friendship(k)
    mu, h = min_maximal_matching(edges), harmonic(n, edges)
    assert mu == k and h == Fraction(2 * k, k + 1) + Fraction(k, 2)
    print(f"F_{k}: n = {n}, mu* = {mu}, H = {h}" + ("  (fails)" if mu > h else ""))
    if mu > h:
        fails.append(k)
assert fails == [4, 5, 6, 7]
print("OK: the friendship graph F_4 (9 vertices) and every larger F_k refute Conjecture 4")
