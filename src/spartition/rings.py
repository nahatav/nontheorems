"""Cubic 2-edge-connected graphs built as rings of two-terminal gadgets, written as graph6 for spart.

A gadget is a connected graph whose vertices have degree 3 except two terminals of degree 2. A ring of gadgets
B_1, ..., B_k joins the second terminal of B_i to the first terminal of B_{i+1} (indices mod k), giving a cubic graph
in which every pair of joining edges is a 2-edge cut. Barat, Blazsik, Macajova and Mazak (arXiv 2612.40746) build their
s = 4 example G_4 (40 vertices, 60 edges) as a ring of four copies of one gadget.

usage: python3 rings.py paper            the paper's G_4, for checking spart
       python3 rings.py search H KMAX VMAX  gadgets from cubic graphs on <= H vertices (one edge removed, or the paper's
                                         parallel pair of K4-minus-an-edge branches), rings of k <= KMAX copies of one
                                         gadget and of two different gadgets, at most VMAX vertices in all"""
import subprocess
import sys


def g6(n, edges):
    bits = []
    adj = set(map(frozenset, edges))
    for j in range(1, n):
        for i in range(j):
            bits.append(1 if frozenset((i, j)) in adj else 0)
    bits += [0] * (-len(bits) % 6)
    return chr(n + 63) + "".join(chr(63 + int("".join(map(str, bits[i:i + 6])), 2)) for i in range(0, len(bits), 6))


def parse(s):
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


def ring(gadgets):
    """gadgets: list of (n, edges, t1, t2); returns (N, edges) of the ring."""
    edges, off, ends = [], 0, []
    for n, es, t1, t2 in gadgets:
        edges += [(a + off, b + off) for a, b in es]
        ends.append((t1 + off, t2 + off))
        off += n
    k = len(gadgets)
    for i in range(k):
        edges.append((ends[i][1], ends[(i + 1) % k][0]))
    return off, edges


def paper_gadget():
    # Q: K4 minus the edge ab (vertices a=0, b=1, c=2, d=3), terminal u=4 on a and v=5 on b; block = two copies of Q
    # glued at u and v, so u and v get degree 2.
    q = [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    es = q + [(a + 4, b + 4) for a, b in q] + [(8, 0), (8, 4), (9, 1), (9, 5)]
    return 10, es, 8, 9


def gadgets_from_cubic(h):
    out = []
    for hh in range(4, h + 1, 2):
        lines = subprocess.run(["nauty-geng", "-cq", "-d3", "-D3", str(hh)], capture_output=True, text=True).stdout.split()
        for s in lines:
            n, es = parse(s)
            seen = set()
            for e in es:
                rest = [f for f in es if f != e]
                key = g6(n, rest)   # crude dedupe on labelled form
                if key in seen:
                    continue
                seen.add(key)
                out.append((n, rest, e[0], e[1]))
    return out


def main():
    if sys.argv[1] == "paper":
        print(g6(*ring([paper_gadget()] * 4)))
        return
    h, kmax, vmax = map(int, sys.argv[2:5])
    gs = gadgets_from_cubic(h) + [paper_gadget()]
    seen = set()
    for i, a in enumerate(gs):
        for k in range(2, kmax + 1):
            if a[0] * k <= vmax:
                s = g6(*ring([a] * k))
                if s not in seen:
                    seen.add(s)
                    print(s)
        for b in gs[i + 1:]:
            for ka in range(1, kmax):
                for kb in range(1, kmax - ka + 1):
                    if ka * a[0] + kb * b[0] <= vmax and ka + kb >= 2:
                        s = g6(*ring([a] * ka + [b] * kb))
                        if s not in seen:
                            seen.add(s)
                            print(s)


if __name__ == "__main__":
    main()
