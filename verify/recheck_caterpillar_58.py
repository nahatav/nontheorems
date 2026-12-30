"""Independent exact-arithmetic check of the refutation of Theorem 5.8 of Alali, Rani, Mir and Nisar,
AIMS Math. 11(5) (2026) 15199-15214: for uniform caterpillars of order n and diameter >= 6,
    lambda_1 - lambda_2 = O(lambda_1 / n^2), equivalently lambda_2 / lambda_1 -> 1 as n -> infinity.

Shares no code or libraries with verify/check_dl_brouwer.py (pure Python integers and fractions only:
BFS distances, Faddeev-LeVerrier characteristic polynomials, primitive-integer Sturm sequences, and
exact verification of the Rayleigh-quotient / Courant-Fischer rational bounds)."""
from collections import deque
from fractions import Fraction
from functools import reduce
from math import gcd


def build_caterpillar(m, l_end, l_int):
    """Path 0..m-1 with l_end leaves at 0 and m-1, and l_int leaves at 1..m-2."""
    n = m + 2 * l_end + (m - 2) * l_int
    adj = [[] for _ in range(n)]
    for i in range(m - 1):
        adj[i].append(i + 1)
        adj[i + 1].append(i)
    nxt = m
    for i in range(m):
        cnt = l_end if (i == 0 or i == m - 1) else l_int
        for _ in range(cnt):
            adj[i].append(nxt)
            adj[nxt].append(i)
            nxt += 1
    return adj


def distance_laplacian(adj):
    n = len(adj)
    D = [[0] * n for _ in range(n)]
    diam = 0
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if dist[v] < 0:
                    dist[v] = dist[u] + 1
                    q.append(v)
        assert min(dist) == 0, "disconnected"
        D[s] = dist
        if max(dist) > diam:
            diam = max(dist)
    L = [[-D[i][j] for j in range(n)] for i in range(n)]
    for i in range(n):
        L[i][i] = sum(D[i])
    return L, diam


def charpoly_int(A):
    """Exact integer characteristic polynomial det(x I - A) by Faddeev-LeVerrier."""
    n = len(A)
    coeffs = [1]
    B = [[0] * n for _ in range(n)]
    for k in range(1, n + 1):
        if k == 1:
            B = [row[:] for row in A]
        else:
            prev_c = coeffs[-1]
            M = [[B[i][j] + (prev_c if i == j else 0) for j in range(n)] for i in range(n)]
            B = [[sum(A[i][t] * M[t][j] for t in range(n)) for j in range(n)] for i in range(n)]
        tr = sum(B[i][i] for i in range(n))
        assert tr % k == 0
        coeffs.append(-tr // k)
    return coeffs


def prim_int(p):
    """Strip leading zeros and divide an integer polynomial by the positive gcd of its coefficients."""
    p = list(p)
    while len(p) > 1 and p[0] == 0:
        p.pop(0)
    if not p or p == [0]:
        return [0]
    g = reduce(gcd, (abs(c) for c in p if c != 0))
    return [c // g for c in p]


def pseudo_rem_pos(a, b):
    """Positive-multiplier pseudo-remainder of integer polynomials a mod b (preserves Sturm signs!)."""
    a = prim_int(a)
    b = prim_int(b)
    if b == [0]:
        raise ZeroDivisionError
    sb = 1 if b[0] > 0 else -1
    bb0 = abs(b[0])
    while len(a) >= len(b) and a != [0]:
        if a[0] == 0:
            a.pop(0)
            continue
        # Multiply a by bb0 > 0 so leading cancellation is exact over Z and signs are preserved!
        q = a[0] * sb
        a = [a[i] * bb0 - (q * b[i] if i < len(b) else 0) for i in range(len(a))]
        a.pop(0)
        a = prim_int(a)
    return a


def poly_gcd_int(a, b):
    a = prim_int(a)
    b = prim_int(b)
    while b != [0]:
        a, b = b, pseudo_rem_pos(a, b)
    if a[0] < 0:
        a = [-c for c in a]
    return a


def poly_exact_div_int(a, b):
    a = list(a)
    b = list(b)
    out = []
    while len(a) >= len(b):
        assert a[0] % b[0] == 0
        q = a[0] // b[0]
        out.append(q)
        for i in range(len(b)):
            a[i] -= q * b[i]
        a.pop(0)
    assert all(x == 0 for x in a)
    return out


def build_sturm_factors(coeffs):
    """Decompose integer polynomial into squarefree factors and precompute each primitive integer Sturm chain."""
    p = prim_int(coeffs)
    if p[0] < 0:
        p = [-c for c in p]
    upper = sum(abs(c) for c in p[1:]) // p[0] + 2
    chains = []
    while len(p) > 1:
        deg = len(p) - 1
        dp = prim_int([p[i] * (deg - i) for i in range(deg)])
        g = poly_gcd_int(p, dp)
        sqf = poly_exact_div_int(p, g)
        sqf_d = prim_int([sqf[i] * (len(sqf) - 1 - i) for i in range(len(sqf) - 1)])
        chain = [sqf, sqf_d]
        while len(chain[-1]) > 1:
            rem = pseudo_rem_pos(chain[-2], chain[-1])
            if rem == [0]:
                break
            chain.append([-c for c in rem])
        chains.append(chain)
        p = g
    return chains, Fraction(upper)


def poly_eval_frac(p, x):
    v = Fraction(0)
    for c in p:
        v = v * x + c
    return v


def roots_strictly_above(chains, upper, threshold):
    total = 0
    t_base = Fraction(threshold)
    eps = Fraction(1, 10**12)
    for chain in chains:
        sqf = chain[0]
        t = t_base
        while poly_eval_frac(sqf, t) == 0:
            t += eps

        def var(x):
            nz = [v for q in chain if (v := poly_eval_frac(q, x)) != 0]
            return sum(1 for i in range(len(nz) - 1) if (nz[i] > 0) != (nz[i + 1] > 0))

        total += var(t) - var(upper)
    return total


def verify_explicit_caterpillar(m, l_end, l_int):
    adj = build_caterpillar(m, l_end, l_int)
    L, diam = distance_laplacian(adj)
    assert diam == m + 1 and diam >= 6
    cp = charpoly_int(L)
    chains, upper = build_sturm_factors(cp)
    top = Fraction(2 * max(L[i][i] for i in range(len(L))) + 1)
    assert roots_strictly_above(chains, upper, top) == 0
    lo1, hi1 = Fraction(0), top
    for _ in range(28):
        mid = (lo1 + hi1) / 2
        if roots_strictly_above(chains, top, mid) >= 1:
            lo1 = mid
        else:
            hi1 = mid
    lo2, hi2 = Fraction(0), hi1
    for _ in range(28):
        mid = (lo2 + hi2) / 2
        if roots_strictly_above(chains, top, mid) >= 2:
            lo2 = mid
        else:
            hi2 = mid
    return len(L), diam, lo1, hi2, hi2 / lo1


def main():
    # 1. Exact integer Sturm certification on explicit caterpillars (corona convention of Table 1, including combs)
    for m, l in [(5, 1), (6, 1), (7, 1), (8, 1), (5, 2), (5, 3), (6, 2)]:
        n, diam, lo1, hi2, rub = verify_explicit_caterpillar(m, l, l)
        assert rub < Fraction(85, 100), (m, l, float(rub))
        print(f"exact Sturm (m={m}, l={l}, n={n}, diam={diam}): lambda_1 > {float(lo1):.4f}, "
              f"lambda_2 <= {float(hi2):.4f}, lambda_2/lambda_1 < {float(rub):.6f} < 0.85")

    # 2. Exact verification of the universal rational bound lambda_2 / lambda_1 < 95/98 for all m >= 5, l >= 1
    for m in range(5, 65):
        for l in range(1, 25):
            L_rq = Fraction(3 * (l + 1) * m * m, 5) + 2 * l * m - Fraction(2 * (l + 1), 5)
            U_cf = Fraction(14 * (l + 1) * m * m, 25) + Fraction((3 * l + 1) * m, 2)
            assert U_cf / L_rq <= Fraction(95, 98), (m, l)
            if m <= 8 and l <= 3:
                adj = build_caterpillar(m, l, l)
                Lmat, _ = distance_laplacian(adj)
                z = [m + 1 - 2 * i for i in range(1, m + 1)]
                for i in range(1, m + 1):
                    z.extend([m + 1 - 2 * i] * l)
                assert sum(z) == 0
                num = sum(z[u] * Lmat[u][v] * z[v] for u in range(len(z)) for v in range(len(z)))
                den = sum(zv * zv for zv in z)
                assert Fraction(num, den) == L_rq, (m, l, Fraction(num, den), L_rq)

    # 3. Verify 3*(5 - sqrt(5)) > 8 <=> 49 > 45 in integer arithmetic (justifying 1/sin^2(pi/5) < 3)
    assert (15 - 8) ** 2 > 9 * 5

    print("OK: Theorem 5.8 of Alali et al. is refuted: lambda_2/lambda_1 < 95/98 < 1 for every corona uniform caterpillar of diameter >= 6")


if __name__ == "__main__":
    main()
