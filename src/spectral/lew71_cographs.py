"""Lew's Conjecture 7.1 (arXiv 2508.04209) on every cograph, in exact integer arithmetic:

    sum of the k largest Laplacian eigenvalues  <=  |E| + k/2 + (1/2) sum_{i<=k} min(d_i, k)     (1 <= k <= n).

Cographs are built from K_1 by disjoint union and complement, and their Laplacian spectra are integers: a disjoint union
takes the union of the spectra, and the complement of a graph on n vertices with spectrum 0 = mu_n <= ... <= mu_1 has
spectrum 0 and n - mu_i (i < n). The degrees transform the same way (union; d -> n - 1 - d). Both sides of the
inequality depend only on the spectrum and the degree sequence, so every cograph is represented by that pair, and
cographs with the same pair are tried once. Every threshold graph is a cograph, and so are the non-threshold graphs on
8 vertices that attain equality (K_2 joined to 3 K_2, for example).

Disconnected cographs on n vertices are unions of at least two connected ones; connected cographs on n >= 2 vertices
are complements of disconnected ones. Prints CANDIDATE lines (exact, no tolerance) and per-n counts.

usage: python src/spectral/lew71_cographs.py NMAX
"""
import sys
from itertools import combinations_with_replacement


def complement(inv):
    spec, deg = inv; n = len(spec)
    nz = sorted((n - x for x in spec[1:]), reverse=False) if False else None
    s = sorted(spec)                       # ascending, s[0] = 0
    new = tuple(sorted([0] + [n - x for x in s[1:]], reverse=True))
    return new, tuple(sorted((n - 1 - d for d in deg), reverse=True))


def union(parts):
    spec = tuple(sorted((x for p in parts for x in p[0]), reverse=True))
    deg = tuple(sorted((x for p in parts for x in p[1]), reverse=True))
    return spec, deg


def check(inv):
    """Smallest value of 2 * (right side - left side) over k, and the k attaining it."""
    spec, deg = inv; n = len(spec); m2 = sum(deg)          # m2 = 2|E|
    best = None; S = 0; M = 0
    for k in range(1, n + 1):
        S += spec[k - 1]
        M = sum(min(d, k) for d in deg[:k])
        v = m2 + k + M - 2 * S
        if best is None or v < best[0]: best = (v, k)
    return best


def main(NMAX):
    conn = {1: {((0,), (0,))}}            # connected cographs by order, as (spectrum, degrees)
    allg = {1: set(conn[1])}
    for n in range(2, NMAX + 1):
        disc = set()
        # partitions of n into >= 2 parts, parts in nonincreasing order; equal parts take nondecreasing indices
        def parts_of(rem, maxp):
            if rem == 0: yield []; return
            for p in range(min(rem, maxp), 0, -1):
                for rest in parts_of(rem - p, p): yield [p] + rest
        for part in parts_of(n, n - 1):
            groups = {}
            for p in part: groups[p] = groups.get(p, 0) + 1
            choices = [list(combinations_with_replacement(sorted(conn[p]), c)) for p, c in groups.items()]
            def rec(i, acc):
                if i == len(choices): disc.add(union(acc)); return
                for ch in choices[i]: rec(i + 1, acc + list(ch))
            rec(0, [])
        conn[n] = {complement(g) for g in disc}
        allg[n] = disc | conn[n]
        fails = 0; tight = 0; worst = None
        for g in allg[n]:
            v, k = check(g)
            if v < 0:
                fails += 1
                if fails <= 10: print("CANDIDATE n=%d k=%d 2*slack=%d spectrum=%s degrees=%s" % (n, k, v, g[0], g[1]), flush=True)
            if 1 < k < n and v == 0: tight += 1
            if worst is None or v < worst[0]: worst = (v, k, g)
        print("n=%d cographs (distinct spectrum/degree pairs)=%d connected=%d failures=%d middle-k equality=%d"
              % (n, len(allg[n]), len(conn[n]), fails, tight), flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]))
