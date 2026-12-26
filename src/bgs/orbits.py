"""GL(s, 2)-orbit representatives of t-sets of nonzero vectors of F_2^s, for src/bgs/bgs.c.

A set S of rank r is put in canonical form by trying every ordered basis drawn from S, writing all of S in that basis
(as integers below 2^r) and keeping the lexicographically least sorted tuple. Two sets are in the same orbit exactly
when their canonical forms agree. Orbits of t-sets are grown from orbits of (t-1)-sets by adding one vector.
Usage: python src/bgs/orbits.py s t   -> one line per orbit: t integers (vectors of F_2^s)
"""
import sys, itertools

def rank_basis(S):
    basis = []  # (pivot vector) list for elimination
    red = []
    for v in S:
        w = v
        for b in red:
            w = min(w, w ^ b)
        if w:
            red.append(w); red.sort(reverse=True); basis.append(v)
    return basis

def coords(v, B):
    """coordinates of v in ordered basis B (v in span B) as an int"""
    r = len(B)
    for c in range(1 << r):
        x = 0
        for i in range(r):
            if c >> i & 1: x ^= B[i]
        if x == v: return c
    raise ValueError

def canon(S):
    S = list(S); r = len(rank_basis(S)); best = None
    for B in itertools.permutations(S, r):
        if len(rank_basis(B)) < r: continue
        # fast coordinate table for span of B
        table = {}
        for c in range(1 << r):
            x = 0
            for i in range(r):
                if c >> i & 1: x ^= B[i]
            table[x] = c
        key = tuple(sorted(table[v] for v in S))
        if best is None or key < best: best = key
    return best

def orbits(s, t):
    reps = {(1,)}
    for k in range(2, t + 1):
        new = set()
        for R in reps:
            r = len(rank_basis(R))
            # adding a vector: either in span (coords < 2^r) or a new direction e_{r+1}, if r < s
            cand = list(range(1, 1 << r)) + ([1 << r] if r < s else [])
            for v in cand:
                if v in R: continue
                new.add(canon(R + (v,)))
        reps = new
    return sorted(reps)

if __name__ == "__main__":
    s, t = int(sys.argv[1]), int(sys.argv[2])
    for R in orbits(s, t):
        print(*R)
