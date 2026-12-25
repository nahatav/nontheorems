"""OEIS A402360: least k with exactly n unordered factorizations into squarefree factors > 1.
Conjecture in the entry: a(Bell(r)) = r# (primorial) for r >= 2.
The count depends only on the exponent multiset of k: it is the number of ways to split the multiset of prime factors
into sets (blocks with distinct primes). For each exponent pattern the least k puts the largest exponent on 2, the next
on 3, and so on. We enumerate every pattern whose least k is below r#, count its factorizations, and report any pattern
whose count is Bell(r).  usage: python src/oeis/a402360.py RMAX"""
import sys
from functools import lru_cache
from sympy import prime, bell
sys.setrecursionlimit(10000)
@lru_cache(maxsize=None)
def count(e, maxblock):
    """Ways to split the multiset with multiplicities e (tuple) into sets, each set a bitmask <= maxblock (blocks taken
    in non-increasing order, so each unordered factorization is counted once)."""
    if not any(e): return 1
    m = len(e); total = 0
    avail = sum(1 << i for i in range(m) if e[i])
    sub = avail                       # every nonempty subset of the available primes, as a block <= maxblock
    while sub:
        if sub <= maxblock:
            ne = tuple(e[i] - ((sub >> i) & 1) for i in range(m))
            total += count(ne, sub)
        sub = (sub - 1) & avail
    return total
def patterns(limit):
    """Non-increasing exponent tuples whose least value 2^e1 3^e2 ... is below limit."""
    out = []
    def rec(i, maxe, val, cur):
        out.append(tuple(cur))
        p = prime(i + 1)
        v = val; e = 0
        while e < maxe:
            v *= p; e += 1
            if v >= limit: break
            cur.append(e); rec(i + 1, e, v, cur); cur.pop()
    rec(0, 200, 1, [])
    return out
if __name__ == "__main__":
    RMAX = int(sys.argv[1])
    for r in range(2, RMAX + 1):
        prim = 1
        for i in range(1, r + 1): prim *= prime(i)
        target = int(bell(r)); hits = []
        for pat in patterns(prim):
            if not pat: continue
            m = len(pat); c = count(pat, (1 << m) - 1)
            if c == target:
                val = 1
                for i, x in enumerate(pat): val *= prime(i + 1) ** x
                hits.append((val, pat))
        print(f"r={r} Bell={target} primorial={prim} smaller patterns with Bell(r) factorizations: {sorted(hits)[:5]}", flush=True)
