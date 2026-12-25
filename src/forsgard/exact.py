"""Exact recheck for src/forsgard/search.py hits: rational coefficients a_k (from given logs, rounded to 30 digits),
real zeros counted by sympy (Sturm, with multiplicity), bounds of Conjectures 8 (tropical corners, exact comparison of
slopes via rationals is replaced by 50-digit logs), 9 and 10 computed in exact arithmetic.
usage: python exact.py CONJ log_a0 log_a1 ..."""
import sys
from fractions import Fraction
from math import comb
import mpmath as mp
from sympy import Poly, symbols, Rational, real_roots
mp.mp.dps = 50
C = int(sys.argv[1]); L = [mp.mpf(s) for s in sys.argv[2:]]; n = len(L) - 1
a = [Fraction(mp.nstr(mp.exp(l), 30)) for l in L]
x = symbols('x'); P = Poly([Rational(c.numerator, c.denominator) for c in reversed(a)], x)
nr = len(real_roots(P))                                     # with multiplicity
A = lambda k: a[k] if 0 <= k <= n else Fraction(0)
def v(which):
    if which == 9: ks = [k for k in range(n + 1) if (k+1)*A(k)**2 - k*A(k-1)*A(k+1) > 0]
    else: ks = [k for k in range(n + 1) if A(k)**2 - A(k-1)*A(k+1) >= 0]
    return sum(1 for p, q in zip(ks, ks[1:]) if (p - q) % 2), ks
def corners():
    pts = [(k, mp.log(mp.mpf(a[k].numerator) / a[k].denominator) + mp.log(comb(n, k))) for k in range(n + 1)]; H = []
    for p in pts:
        while len(H) >= 2 and (H[-1][0]-H[-2][0])*(p[1]-H[-2][1]) - (H[-1][1]-H[-2][1])*(p[0]-H[-2][0]) >= 0: H.pop()
        H.append(p)
    return len(H) - 1
if C == 8: b = corners(); info = ""
else: b, ks = v(C); info = f" indices={ks}"
print(f"conj {C} degree {n}: real zeros (exact, with multiplicity) = {nr}, bound = {b}{info}")
print("VIOLATION" if nr > b else "no violation")
