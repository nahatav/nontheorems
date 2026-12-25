"""Lin, Das and Wu (arXiv 1507.07083; Discrete Appl. Math. 215 (2016)), Theorem 3.2: rho + d_n <= -(d^2 - d)/(2(n-1)),
with equality iff G = K_n. The star K_{1,n-1} (diameter 2) also attains equality, for every n >= 3: this script checks
it exactly with sympy for n = 3..14, from the distance matrix itself."""
import sys
import sympy as sp

def check(n):
    D = sp.zeros(n, n)
    for i in range(n):
        for j in range(n):
            if i != j:
                D[i, j] = 1 if 0 in (i, j) else 2          # vertex 0 is the centre
    rho = max(sum(D.row(i)) for i in range(n)) / sp.Integer(n - 1)
    x = sp.symbols('x')
    poly = sp.Poly(D.charpoly(x).as_expr(), x)
    roots = sp.real_roots(poly)
    dn = min(roots)
    lhs = sp.nsimplify(rho + dn)
    rhs = -sp.Rational(2 * 2 - 2, 2 * (n - 1))               # diameter d = 2
    return sp.simplify(lhs - rhs) == 0, lhs, rhs

ok = True
for n in range(3, 15):
    eq, lhs, rhs = check(n)
    print(f"n={n}: rho + d_n = {lhs}, bound = {rhs}, equal: {eq}")
    ok &= eq
if not ok:
    sys.exit("FAIL")
print("OK: the star K_{1,n-1} attains equality in Theorem 3.2 for n = 3 to 14, so K_n is not the only extremal graph")
