"""Independent check of mw.c by direct counting over orientations and edge subsets of a multigraph.

A: orientations with no directed cycle; D: orientations in which every edge lies on a directed cycle (for a connected
graph, strongly connected orientations); B: spanning trees, counted as (n-1)-edge subsets that connect everything.
usage: python3 brute.py "graph6 j1 j2 ..."   (one multigraph per line on stdin, multiplicities in graph6 edge order)
Prints "graph6 mults A D B"."""
import sys
from itertools import combinations, product


def parse(g6):
    n = ord(g6[0]) - 63
    bits = []
    for ch in g6[1:]:
        v = ord(ch) - 63
        bits += [(v >> (5 - k)) & 1 for k in range(6)]
    edges, t = [], 0
    for j in range(1, n):
        for i in range(j):
            if bits[t]:
                edges.append((i, j))
            t += 1
    return n, edges


def reach(n, arcs, s):
    seen, st = {s}, [s]
    while st:
        x = st.pop()
        for a, b in arcs:
            if a == x and b not in seen:
                seen.add(b)
                st.append(b)
    return seen


def counts(n, edges):
    m = len(edges)
    A = D = 0
    for o in product((0, 1), repeat=m):
        arcs = [(a, b) if d == 0 else (b, a) for (a, b), d in zip(edges, o)]
        # acyclic: no arc (a, b) with a reachable from b
        if all(a not in reach(n, arcs, b) for a, b in arcs):
            A += 1
        if len(reach(n, arcs, 0)) == n and all(0 in reach(n, arcs, v) for v in range(n)):
            D += 1
    B = 0
    for sub in combinations(range(m), n - 1):
        es = [edges[i] for i in sub]
        par = list(range(n))

        def f(x):
            while par[x] != x:
                x = par[x]
            return x
        ok = True
        for a, b in es:
            ra, rb = f(a), f(b)
            if ra == rb:
                ok = False
                break
            par[ra] = rb
        B += ok
    return A, D, B


for line in sys.stdin:
    w = line.split()
    if not w:
        continue
    n, simple = parse(w[0])
    mults = [int(x) for x in w[1:]] or [1] * len(simple)
    edges = [e for e, j in zip(simple, mults) for _ in range(j)]
    print(w[0], " ".join(map(str, mults)), *counts(n, edges))
