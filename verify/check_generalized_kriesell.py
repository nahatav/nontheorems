"""Check counterexamples to the generalized Kriesell conjecture (Katona and Varga; Conjecture B of arXiv 2612.38255):
every minimally t-tough graph has minimum degree ceil(2t).

For each graph: the toughness t(G) = min |S| / c(G - S) over all vertex sets S with c(G - S) >= 2, in exact fractions,
then t(G - e) < t(G) for every edge e (G is minimally t-tough), and the minimum degree against ceil(2t).

    python verify/check_generalized_kriesell.py [graph6 ...]
"""
import sys
from fractions import Fraction
from math import ceil

# The unique counterexample on at most 10 vertices (t = 4/3, known), and three 5-regular minimally 2-tough graphs on
# 12 vertices found in the search of 30 Dec 2026 (src/dec2026/sweep30/kriesell_hits.g6).
DEFAULT = ["I?rFf_{N?", "K?qdV`U}A{Ek", "K?opvBXrTkMo", "K?opuIu\\fQZG"]


def parse_g6(s):
    n = ord(s[0]) - 63
    bits = []
    for ch in s[1:]:
        v = ord(ch) - 63
        bits.extend((v >> (5 - i)) & 1 for i in range(6))
    adj = [0] * n
    k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return n, adj


def components(n, adj, alive):
    c, left = 0, alive
    while left:
        c += 1
        front = left & -left
        comp = front
        while front:
            nxt = 0
            f = front
            while f:
                b = f & -f
                nxt |= adj[b.bit_length() - 1]
                f ^= b
            front = nxt & left & ~comp
            comp |= front
        left &= ~comp
    return c


def toughness(n, adj):
    full = (1 << n) - 1
    best = None
    for S in range(1 << n):
        size = bin(S).count("1")
        if size > n - 2:
            continue
        c = components(n, adj, full & ~S)
        if c >= 2:
            r = Fraction(size, c)
            if best is None or r < best:
                best = r
    return best


def check(g6):
    n, adj = parse_g6(g6)
    t = toughness(n, adj)
    assert t is not None and t > 0, "complete or disconnected"
    for i in range(n):
        for j in range(i + 1, n):
            if adj[i] >> j & 1:
                adj[i] ^= 1 << j
                adj[j] ^= 1 << i
                te = toughness(n, adj)
                adj[i] ^= 1 << j
                adj[j] ^= 1 << i
                if not te < t:
                    return n, t, None, False
    delta = min(bin(a).count("1") for a in adj)
    return n, t, delta, delta != ceil(2 * t)


def main():
    graphs = sys.argv[1:] or DEFAULT
    good = 0
    for g in graphs:
        n, t, delta, bad = check(g)
        print(f"{g}: n = {n}, t = {t}, minimally t-tough = {delta is not None}, delta = {delta}, ceil(2t) = {ceil(2 * t)}")
        good += bad
    print(f"{good} of {len(graphs)} counterexamples confirmed")
    sys.exit(0 if good == len(graphs) else 1)


if __name__ == "__main__":
    main()
