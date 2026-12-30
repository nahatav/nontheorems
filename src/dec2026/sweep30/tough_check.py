"""Independent check of minimally t-tough graphs with minimum degree != ceil(2t).

Plain brute force, written separately from tough.cpp: parse graph6 by hand,
toughness t(G) = min |S| / c(G-S) over every vertex set S with c(G-S) >= 2,
exact Fractions; G is minimally t-tough if t(G-e) < t(G) for every edge e.
"""
import sys
from fractions import Fraction
from math import ceil


def parse_g6(s):
    s = s.strip()
    n = ord(s[0]) - 63
    bits = []
    for ch in s[1:]:
        v = ord(ch) - 63
        bits.extend((v >> (5 - i)) & 1 for i in range(6))
    adj = [set() for _ in range(n)]
    k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]:
                adj[i].add(j)
                adj[j].add(i)
            k += 1
    return n, adj


def components(n, adj, removed):
    seen = set(removed)
    c = 0
    for v in range(n):
        if v in seen:
            continue
        c += 1
        stack = [v]
        seen.add(v)
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
    return c


def toughness(n, adj):
    best = None
    for mask in range(0, 1 << n):
        S = [v for v in range(n) if mask >> v & 1]
        if len(S) > n - 2:
            continue
        c = components(n, adj, S)
        if c >= 2:
            r = Fraction(len(S), c)
            if best is None or r < best:
                best = r
    return best  # None means complete graph (infinite toughness)


def check(g6):
    n, adj = parse_g6(g6)
    assert components(n, adj, []) == 1, "not connected"
    t = toughness(n, adj)
    delta = min(len(a) for a in adj)
    edges = [(i, j) for i in range(n) for j in adj[i] if i < j]
    minimal = True
    for (i, j) in edges:
        adj[i].discard(j); adj[j].discard(i)
        te = toughness(n, adj)
        adj[i].add(j); adj[j].add(i)
        if not (te is not None and te < t):
            minimal = False
            break
    c2 = ceil(2 * t)
    return n, len(edges), t, delta, c2, minimal


if __name__ == "__main__":
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        n, m, t, delta, c2, minimal = check(line)
        verdict = "CONFIRMED" if (minimal and delta != c2) else "NOT-A-COUNTEREXAMPLE"
        print(f"{line} n={n} m={m} t={t} delta={delta} ceil2t={c2} minimal={minimal} {verdict}", flush=True)
