"""Exact check for Fisk-type candidates: rational roots r_i > 0, p = prod (x + r_i), Q_r from r x r Toeplitz minors of the
coefficients, number of real zeros of Q counted exactly (sympy, Sturm). usage: python exact.py R r1 r2 ..."""
import sys
from fractions import Fraction
from sympy import Matrix, Poly, symbols, Rational, sqf_part, count_roots
R = int(sys.argv[1]); roots = [Fraction(s).limit_denominator(10**6) for s in sys.argv[2:]]
c = [Fraction(1)]
for r in roots:
    nc = [Fraction(0)] * (len(c) + 1)
    for i, a in enumerate(c): nc[i] += a * r; nc[i + 1] += a
    c = nc
d = len(c) - 1; a = lambda j: c[j] if 0 <= j <= d else Fraction(0)
q = [Matrix(R, R, lambda i, j: Rational(a(k - i + j).numerator, a(k - i + j).denominator)).det() for k in range(d + 2*R - 1)]
x = symbols('x'); P = Poly(list(reversed(q)), x)
while P.degree() > 0 and P.eval(0) == 0: P = Poly(P.as_expr() / x, x)
S = Poly(sqf_part(P.as_expr()), x)
print(f"R={R} deg p={d} deg Q={P.degree()} squarefree deg={S.degree()} real zeros (distinct)={count_roots(S)}")
print("all zeros real" if count_roots(S) == S.degree() else "NON-REAL ZEROS: candidate counterexample")
