"""Independent check of spart.c: decide s-partitions by brute force over set partitions of the edges.

Reads graph6 lines on stdin; prints "FAIL s graph6" for every s in [smin, smax], s < m, with no s-partition.
usage: python3 brute.py SMIN SMAX"""
import sys
from functools import lru_cache


def parse(g6):
    s = g6.strip()
    n = ord(s[0]) - 63
    bits = []
    for ch in s[1:]:
        v = ord(ch) - 63
        bits += [(v >> (5 - k)) & 1 for k in range(6)]
    edges, t = [], 0
    for j in range(1, n):
        for i in range(j):
            if bits[t]:
                edges.append((i, j))
            t += 1
    return n, edges


def connected(es):
    """Is the subgraph formed by the edge list es connected?"""
    if not es:
        return False
    verts = {v for e in es for v in e}
    seen, stack = {es[0][0]}, [es[0][0]]
    while stack:
        x = stack.pop()
        for a, b in es:
            for u, w in ((a, b), (b, a)):
                if u == x and w not in seen:
                    seen.add(w)
                    stack.append(w)
    return seen == verts


def has_partition(edges, s):
    m = len(edges)
    sizes_needed = (m // s, m % s)

    @lru_cache(maxsize=None)
    def go(rest, full, part):
        # rest: frozenset of unused edge indices; full: parts of size s still to make; part: remainder part pending
        if not rest:
            return full == 0 and part == 0
        first = min(rest)
        others = sorted(rest - {first})
        targets = []
        if full:
            targets.append((s, full - 1, part))
        if part:
            targets.append((part, full, 0))
        for k, f2, p2 in targets:
            from itertools import combinations
            for comb in combinations(others, k - 1):
                block = (first,) + comb
                if connected([edges[i] for i in block]):
                    if go(rest - frozenset(block), f2, p2):
                        return True
        return False

    return go(frozenset(range(m)), sizes_needed[0], sizes_needed[1])


def main():
    smin, smax = int(sys.argv[1]), int(sys.argv[2])
    for line in sys.stdin:
        if not line.strip():
            continue
        n, edges = parse(line)
        for s in range(smin, min(smax, len(edges) - 1) + 1):
            if not has_partition(edges, s):
                print("FAIL", s, line.strip())


if __name__ == "__main__":
    main()
