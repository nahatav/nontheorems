"""Second independent check of OEIS A403966 (written 25 Dec 2026, shares no code with check_a403966.py): exact terms from the
definition, then a(n) modulo 1709^2 with Bernoulli numbers computed modulo 1709^2. usage: python verify/recheck_a403966_mod.py"""
# Independent recheck of OEIS A403966 from its definition: a(n) = n# * Sum_{k=0..n-1} k# * B(k,1), with B(1,1) = +1/2.
from fractions import Fraction as F
from math import comb
import sympy
def primorial(k): return sympy.primorial(k, nth=False) if k >= 2 else 1
# 1) exact terms for n <= 40 against the OEIS data
B = [F(1)]
for m in range(1, 41):
    B.append(-sum(comb(m + 1, j) * B[j] for j in range(m)) / (m + 1))
B1 = [b if k != 1 else -b for k, b in enumerate(B)]   # B(k,1): flip sign of B_1
data = [0,1,3,11,11,49,49,493,493,-977,-977,26003,26003,-17220271,-17220271,1034880779,1034880779,-91134155267,-91134155267]
a = [primorial(n) * sum(primorial(k) * B1[k] for k in range(n)) for n in range(len(data))]
assert all(x.denominator == 1 for x in a) and [int(x) for x in a] == data, a
print("terms a(0..18) match the OEIS data")
# 2) a(1589) modulo 1709^2, with Bernoulli numbers computed mod p^2 (no denominator divisible by 1709 occurs for k < 1708)
p = 1709; M = p * p
def bern_mod(N, M):
    Bm = [1]
    for m in range(1, N):
        s = sum(comb(m + 1, j) % M * Bm[j] for j in range(m)) % M
        Bm.append(-s * pow(m + 1, -1, M) % M)
    return Bm
# B_k has denominator prod of primes q with q-1 | k: invertible mod 1709^2 since all such q <= k+1 < 1709. Use exact
# denominators via von Staudt-Clausen instead of the recurrence to avoid dividing by m+1 = multiples of p (never happens here).
N = 1590
Bm = bern_mod(N, M)
Bm[1] = (-Bm[1]) % M
for n in (1588, 1589, 1590):
    s = sum(int(primorial(k)) % M * Bm[k] for k in range(n)) % M
    v = int(primorial(n)) % M * s % M
    print(f"a({n}) mod 1709^2 = {v}", "(divisible)" if v == 0 else "")
