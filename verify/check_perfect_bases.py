"""Independent brute-force check of perfect restricted s-bases in cyclic groups (no shared code with src/perfectbasis).
Tries every m-subset of Z_n \\ {0} and tests whether the sums of its subsets of size <= s are all distinct.
usage: python verify/check_perfect_bases.py          (runs the controls and the small open cases)"""
from itertools import combinations
from math import comb
def bases(n, s, m):
    assert sum(comb(m, h) for h in range(s + 1)) == n
    out = []
    for A in combinations(range(1, n), m):
        seen = set()
        ok = True
        for h in range(s + 1):
            for B in combinations(A, h):
                v = sum(B) % n
                if v in seen: ok = False; break
                seen.add(v)
            if not ok: break
        if ok: out.append(A)
    return out
if __name__ == "__main__":
    for n, s, m, expect in [(7, 2, 3, True), (11, 2, 4, False), (16, 2, 5, False), (15, 3, 4, True), (26, 3, 5, False), (42, 3, 6, False)]:
        b = bases(n, s, m)
        print(f"Z{n} s={s} m={m}: {len(b)} bases {b[:2]}", "OK" if bool(b) == expect else "MISMATCH")
