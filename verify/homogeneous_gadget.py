"""Boundary analysis of the prism gadget behind the bridgeless cubic graphs with no 2-homogeneous colouring.

H = triangular prism with one triangle edge deleted; its terminals X, Y are the ends of the deleted edge, joined to
outside vertices a and b. A colouring of H is valid if it is proper, X != a, Y != b, and every vertex of H sees
exactly two colours (X also sees a, Y also sees b). Only equalities matter, so states are set partitions of
(a, X, Y, b). The script prints the boundary patterns of H, of chains of copies of H, and of H with an internal edge
replaced by H, and checks K4 with 1, 2 or 3 edges of one triangle replaced by H (the 10-, 16- and 22-vertex exceptions).
Run: python verify/homogeneous_gadget.py
"""
import itertools
# prism on triangles {0,2,3} and {1,4,5} with rungs 0-4, 2-5, 3-1; delete triangle edge 4-5
INNER = [(0, 2), (0, 3), (2, 3), (1, 3), (1, 4), (1, 5), (0, 4), (2, 5)]
X, Y = 4, 5

def rgs(t):
    m = {}
    return tuple(m.setdefault(c, len(m)) for c in t)

def partitions(n):
    def rec(pre, m):
        if len(pre) == n:
            yield tuple(pre); return
        for c in range(m + 1):
            yield from rec(pre + [c], max(m, c + 1))
    yield from rec([0], 1)

PARTS10 = list(partitions(10))

def patterns(Q=None, e=None):
    """Boundary patterns of H; if Q is given, internal edge e = (p, q) is replaced by an object with patterns Q."""
    rest = [f for f in INNER if f != e]
    nb = [[] for _ in range(6)]
    for s, t in rest:
        nb[s].append(t); nb[t].append(s)
    out = set()
    for s in PARTS10:
        a, b, c, xe, ye = s[0], s[1], s[2:8], s[8], s[9]
        if Q is None and (xe or ye):   # plain H: the two extra slots are unused
            continue
        if any(c[i] == c[j] for i, j in rest) or c[X] == a or c[Y] == b:
            continue
        if Q is not None and rgs((c[e[0]], xe, ye, c[e[1]])) not in Q:
            continue
        ok = True
        for v in range(6):
            n = [c[w] for w in nb[v]] + [a] * (v == X) + [b] * (v == Y)
            if Q is not None:
                n += [xe] * (v == e[0]) + [ye] * (v == e[1])
            if len(set(n)) != 2:
                ok = False; break
        if ok:
            out.add(rgs((a, c[X], c[Y], b)))
    return frozenset(out)

def chain(P1, P2):
    out = set()
    for a, x1, y1, x2, y2, b in partitions(6):
        if rgs((a, x1, y1, x2)) in P1 and rgs((y1, x2, y2, b)) in P2:
            out.add(rgs((a, x1, y2, b)))
    return frozenset(out)

EDGE = frozenset([(0, 1, 0, 1)])
def k4(Ps):
    """Ps: pattern sets on the triangle edges uv, vw, wu of K4 (core vertex c). Returns a colouring or None."""
    for c, u, v, w, xuv, yuv, xvw, yvw, xwu, ywu in PARTS10:
        if c in (u, v, w):
            continue
        if (rgs((u, xuv, yuv, v)) in Ps[0] and rgs((v, xvw, yvw, w)) in Ps[1] and rgs((w, xwu, ywu, u)) in Ps[2]
                and len({u, v, w}) == 2 and len({c, xuv, ywu}) == 2 and len({c, yuv, xvw}) == 2 and len({c, yvw, xwu}) == 2):
            return (c, u, v, w)
    return None

P = patterns()
print("patterns of H on (a, X, Y, b):", sorted(P), "| a != b forced:", all(t[0] != t[3] for t in P))
assert all(patterns(EDGE, e) == P for e in INNER)
assert k4([EDGE] * 3) is None   # K4 itself has no 2-homogeneous colouring
for r in (1, 2, 3):
    print("K4 with %d triangle edge(s) replaced by H (%d vertices): colouring =" % (r, 4 + 6 * r), k4([P] * r + [EDGE] * (3 - r)))
C = P
for t in range(2, 6):
    C = chain(C, P)
    print("chain of %d copies: %d patterns, a != b forced: %s" % (t, len(C), all(x[0] != x[3] for x in C)))
for e in INNER:
    N = patterns(P, e)
    print("H with edge %s replaced by H: %d patterns, a != b forced: %s" % (e, len(N), all(x[0] != x[3] for x in N)))
