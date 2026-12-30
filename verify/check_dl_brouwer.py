"""Recheck of failures of the distance Laplacian analog of Brouwer's conjecture,
    U_r(G) = (sum of the r largest eigenvalues of D^L(G) = Tr - D) <= W(G) + C(r+2, 3),
as quoted for all connected graphs by Mushtaq, Pirzada and Khan (Rev. Un. Mat. Argentina 69, 2026), Huang (AIMS Math.
2026, arXiv 2606.06945) and Alali, Rani, Mir and Nisar (AIMS Math. 11(5), 2026), and of Theorem 3.2 of the last paper
(every uniform caterpillar of diameter at least 6 satisfies it for all 1 <= r <= n - 1).

Independent of src/remoteness/dlb.c: networkx distances, exact integer characteristic polynomials (sympy), and
rational isolating intervals for the roots, so each failure is proved, not estimated."""
import networkx as nx, numpy as np, sympy as sp
from math import comb

x = sp.symbols('x')


def certify(G, r, sign=-1):
    """Exact: lower bound for U_r from rational root intervals, compared with W + C(r+2,3).
    sign = -1: distance Laplacian Tr - D; sign = +1: distance signless Laplacian Tr + D."""
    n = G.number_of_nodes(); D = np.array(nx.floyd_warshall_numpy(G)).astype(int)
    L = sp.Matrix(np.diag(D.sum(1)) + sign * D); W = int(D.sum()) // 2
    P = sp.Poly(L.charpoly(x).as_expr(), x)
    iv = sorted(P.intervals(eps=sp.Rational(1, 10**8)), key=lambda t: t[0][0], reverse=True)
    roots = [lo for (lo, hi), mult in iv for _ in range(mult)]
    assert len(roots) == n
    lower = sum(roots[:r]); bound = W + comb(r + 2, 3)
    return lower > bound, float(lower - bound), W, sp.factor(P.as_expr())


# 1. The path on 4 vertices: spectrum 0, 6, 7 -+ sqrt 5; U_2 = 13 + sqrt 5 > 10 + 4.
ok, ex, W, f = certify(nx.path_graph(4), 2)
print(f"P4: W = {W}, char. poly {f}; U_2 - W - 4 >= {ex:.6f}: fails {ok}"); assert ok

# 2. The comb on 10 vertices (path v0..v4, one pendant at each v_i): a uniform caterpillar of diameter 6.
comb10 = nx.path_graph(5); comb10.add_edges_from((i, 5 + i) for i in range(5))
assert nx.diameter(comb10) == 6 and nx.is_tree(comb10)
ok, ex, W, f = certify(comb10, 6)
print(f"comb, n = 10, diameter 6: W = {W}; U_6 - W - C(8,3) >= {ex:.6f}: fails {ok}"); assert ok

# 3. Uniform caterpillars with one pendant per spine vertex, diameters 6 to 10 (spines of 5 to 9 vertices).
for s in range(5, 10):
    G = nx.path_graph(s); G.add_edges_from((i, s + i) for i in range(s))
    D = np.array(nx.floyd_warshall_numpy(G)); W = D.sum() / 2
    c = np.cumsum(np.sort(np.linalg.eigvalsh(np.diag(D.sum(1)) - D))[::-1])
    r = max(range(1, 2 * s), key=lambda r: c[r - 1] - W - comb(r + 2, 3))
    ok, ex, _, _ = certify(G, r)
    print(f"comb with {s} spine vertices (n = {2*s}, diameter {s+1}): fails at r = {r} by >= {ex:.4f}: {ok}"); assert ok

# 4. Paths P_n, n = 4..12: fail at r = n - 2 (exact).
for n in range(4, 13):
    ok, ex, _, _ = certify(nx.path_graph(n), n - 2); assert ok
print("paths P_4 .. P_12 fail at r = n - 2")
print("OK: the inequality fails for P4 and for uniform caterpillars of diameter 6 to 10")

# 5. Distance signless Laplacian (Alhevaz, Baghipur, Ganie, Pirzada, LAMA 2021), stated for connected graphs that are
#    not paths, k = 2..n. The six failures on 6 vertices found by src/remoteness/dlb.c -s, each rechecked exactly at k = 3.
for g6 in ["E?qo", "ECR_", "ECZ_", "ECZO", "ECZG", "EQj_"]:
    G = nx.from_graph6_bytes(g6.encode()); assert nx.is_connected(G) and not nx.is_isomorphic(G, nx.path_graph(6))
    ok, ex, W, _ = certify(G, 3, sign=1)
    print(f"signless, {g6}{' (tree)' if nx.is_tree(G) else ''}: W = {W}, M_3 - W - C(5,3) >= {ex:.4f}: fails {ok}"); assert ok
print("OK: the distance signless Laplacian version fails for six 6-vertex graphs that are not paths")

# 6. Theorem 5.6 of Alali, Rani, Mir and Nisar: for a uniform caterpillar of diameter at least 6 there is c < 2.2 with
#    lambda_1(D^L) <= c n. The Rayleigh quotient of a unit vector e_v gives lambda_1 >= Tr(v), so the largest transmission
#    is a lower bound. For the comb with k spine vertices (n = 2k) the end leaf has Tr = k^2 + 2k - 2 = n^2/4 + n - 2.
def caterpillar(k, l):
    G = nx.path_graph(k); nxt = k
    for i in range(k):
        for _ in range(l):
            G.add_edge(i, nxt); nxt += 1
    return G

for k, l in [(5, 1), (5, 6), (6, 2)] + [(k, 1) for k in range(7, 41)]:
    G = caterpillar(k, l); n = G.number_of_nodes(); assert nx.is_tree(G) and nx.diameter(G) >= 6
    tr = max(sum(nx.single_source_shortest_path_length(G, v).values()) for v in G)
    if l == 1: assert tr == k * k + 2 * k - 2
    assert 10 * tr > 22 * n, (k, l)
    if n <= 40:
        D = np.array(nx.floyd_warshall_numpy(G)); lam1 = np.linalg.eigvalsh(np.diag(D.sum(1)) - D)[-1]
        assert lam1 >= tr - 1e-9
        print(f"Theorem 5.6, caterpillar k = {k}, l = {l} (n = {n}): lambda_1 = {lam1:.4f} >= max Tr = {tr} > 2.2n = {2.2*n:.1f}")
print("combs with 7 to 40 spine vertices: max Tr = n^2/4 + n - 2 > 2.2n, so lambda_1/n is unbounded")
print("OK: Theorem 5.6 of Alali et al. fails for the 10-vertex comb, for l = 6, and for long combs")

# 7. Theorem 5.8 of Alali, Rani, Mir and Nisar: for a uniform caterpillar of order n and diameter >= 6,
#    lambda_1 - lambda_2 = O(lambda_1 / n^2), equivalently lambda_2 / lambda_1 -> 1 as n -> infinity.
#    For P_m o K_l^c (m >= 5, l >= 1), exact symbolic proof that lambda_1 >= L(m,l), lambda_2 < U(m,l), and U/L <= 95/98.
m_s, l_s, i_s, j_s = sp.symbols('m l i j', integer=True, positive=True)
d_sp = sp.Rational(1, 2) * (i_s * (i_s - 1) + (m_s - i_s) * (m_s - i_s + 1))
Tr_sp = (l_s + 1) * d_sp + l_s * m_s
Tr_lf = Tr_sp + m_s * (l_s + 1) - 2
z_s = m_s + 1 - 2 * i_s
norm2_s = sp.simplify((l_s + 1) * sp.summation(z_s**2, (i_s, 1, m_s)))
S_j = sp.simplify((l_s + 1) * sp.summation(z_s, (i_s, 1, j_s)))
L_sym = sp.simplify((sp.summation((Tr_sp + l_s * Tr_lf) * z_s**2, (i_s, 1, m_s))
                     + 2 * l_s * sp.summation(z_s**2, (i_s, 1, m_s))
                     + 2 * sp.summation(S_j**2, (j_s, 1, m_s - 1))) / norm2_s)
# m*sin(pi/m) is strictly increasing for m >= 2, so m^2 sin^2(pi/m) >= 25 * (5 - sqrt(5))/8 > 25/3 (as 49 > 45), giving 1/sin^2(pi/m) < 3*m^2/25.
assert sp.simplify(25 * (5 - sp.sqrt(5)) / 8 - sp.Rational(25, 3)) > 0
U_sym = sp.expand(Tr_lf.subs(i_s, 1) + 2 + sp.Rational(3, 50) * (l_s + 1) * m_s**2)
xs, ys = sp.symbols('x y', nonnegative=True)
gap_poly = sp.Poly(sp.expand((95 * L_sym - 98 * U_sym).subs({m_s: xs + 5, l_s: ys + 1})), xs, ys)
assert all(c > 0 for c in gap_poly.coeffs()), gap_poly
# Certify explicit root intervals on combs (m = 5, 6, 7) and Table 1 caterpillars (m = 5, 6, l = 2):
for mv, lv in [(5, 1), (6, 1), (7, 1), (5, 2), (6, 2)]:
    G = caterpillar(mv, lv)
    D = np.array(nx.floyd_warshall_numpy(G)).astype(int)
    P = sp.Poly(sp.Matrix(np.diag(D.sum(1)) - D).charpoly(x).as_expr(), x)
    iv = sorted(P.intervals(eps=sp.Rational(1, 10**6)), key=lambda t: t[0][0], reverse=True)
    r_lo = [lo for (lo, hi), mult in iv for _ in range(mult)]
    r_hi = [hi for (lo, hi), mult in iv for _ in range(mult)]
    assert r_hi[1] * 98 < r_lo[0] * 95
print("OK: Theorem 5.8 of Alali et al. fails: lambda_2/lambda_1 < 95/98 for all corona caterpillars of diameter >= 6")
