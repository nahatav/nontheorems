"""OEIS A001034 (orders of noncyclic simple groups): the entry conjectured that every term is a Zumkeller number, and a later
comment there gives a(175) = 138297600 = |PSp(4,7)| as the only counterexample among the first 457 terms. This checks
a(175) and the next three failures found here, a(458), a(600) and a(721), which are orders of PSL(2,p).
n is Zumkeller iff sigma(n) is even and sigma(n)/2 is a sum of distinct divisors of n; tested by exact pruned subset sums."""
from sympy import divisors, divisor_sigma, isprime

def zumkeller(n):
    s = int(divisor_sigma(n))
    if s % 2: return False
    t = s // 2
    D = sorted(divisors(n), reverse=True)
    suf = [0] * (len(D) + 1)
    for i in range(len(D) - 1, -1, -1): suf[i] = suf[i + 1] + D[i]
    reach = {0}
    for i, d in enumerate(D):
        reach = {x for r in reach for x in (r, r + d) if x <= t and x + suf[i + 1] >= t}
    return t in reach

assert zumkeller(6) and zumkeller(12) and not zumkeller(9) and not zumkeller(10)   # controls
assert 7**4 * (7**2 - 1) * (7**4 - 1) // 2 == 138297600                               # |PSp(4,7)|
assert not zumkeller(138297600)
for idx, p in [(458, 2467), (600, 3547), (721, 4517)]:
    n = p * (p * p - 1) // 2                                                       # |PSL(2,p)|
    assert isprime(p) and not zumkeller(n), (idx, n)
    print(f"a({idx}) = {n} = |PSL(2,{p})| is not Zumkeller")
print("a(175) = 138297600 = |PSp(4,7)| is not Zumkeller (sigma odd)")
print("OK")
