"""Search for a counterexample to Tang and Wang's Conjecture 1.6 (arXiv 2612.38194) through Proposition 1.7.

The conjecture is equivalent to C(u_s) = 2^s for every s >= 1, where u_s = (1^{s+1}, (-1)^s) and
    C(h) = sup R_h(P) over symmetric n x n matrices P with positive entries and at most one positive eigenvalue,
    R_h(P) = prod_i p_ii^{h_i (h_i - 1)/2} * prod_{i<j} p_ij^{h_i h_j}.
For u_s the diagonal exponent is 0 for a +1 entry and 1 for a -1 entry. R is unchanged by P -> tP and by
P -> DPD, so the all-ones matrix (R = 1) is a fine start. The paper proves 2^s <= C(u_s) < (4 sqrt 3)^s.

Hill climbing in log-entry space; a move is kept only if the second largest eigenvalue stays <= 0. Any matrix
with R > 2^s is rounded to rationals and rechecked exactly (positive entries, inertia by exact LDL^T, exact R)
before a line starting VIOL is printed.

usage: python3 search.py s restarts steps seed
"""
import sys
from fractions import Fraction
import numpy as np


def weights(s):
    return [1] * (s + 1) + [-1] * s


def exponents(h):
    n = len(h)
    a = np.zeros((n, n))
    for i in range(n):
        a[i, i] = h[i] * (h[i] - 1) / 2
        for j in range(i + 1, n):
            a[i, j] = h[i] * h[j]
    return a


def log_r(logp, a):
    return float(np.sum(np.triu(a) * logp))


def second_eig(p):
    return np.linalg.eigvalsh(p)[-2]


def climb(s, steps, rng):
    h = weights(s); n = len(h); a = exponents(h)
    iu = np.triu_indices(n)
    x = rng.normal(0, 0.05, len(iu[0]))  # log entries of the upper triangle, near the all-ones matrix

    def mat(x):
        m = np.zeros((n, n)); m[iu] = x; m = m + m.T - np.diag(np.diag(m)); return m

    # Diagonal entries at +1 positions do not occur in R, and lowering a diagonal entry only lowers the eigenvalues,
    # so they are held at a tiny value (the supremum is approached as they tend to 0).
    free = np.array([not (i == j and h[i] == 1) for i, j in zip(*iu)])
    x[~free] = np.log(1e-9)
    lp = mat(x)
    while second_eig(np.exp(lp)) > 0:  # pull the free entries back towards the all-ones matrix until feasible
        x[free] *= 0.5; lp = mat(x)
    best = log_r(lp, a); step = 0.3
    for _ in range(steps):
        y = x + rng.normal(0, step, len(x)) * (rng.random(len(x)) < 0.4) * free
        ly = mat(y)
        if second_eig(np.exp(ly)) <= 0:
            v = log_r(ly, a)
            if v > best:
                x, best = y, v; step = min(step * 1.2, 1.0); continue
        step = max(step * 0.98, 1e-4)
    return best, np.exp(mat(x))


def inertia_pos(m):
    """Number of positive eigenvalues of a rational symmetric matrix, by exact symmetric elimination."""
    m = [row[:] for row in m]; n = len(m); pos = 0; k = 0
    while k < n:
        piv = next((i for i in range(k, n) if m[i][i] != 0), None)
        if piv is None:  # all remaining diagonal entries zero: use a 2x2 block if some off-diagonal entry is nonzero
            pair = next(((i, j) for i in range(k, n) for j in range(i + 1, n) if m[i][j] != 0), None)
            if pair is None:
                break
            i, j = pair
            for c in range(n):  # row/column i += row/column j makes the diagonal 2 m_ij, nonzero
                m[i][c] += m[j][c]
            for r in range(n):
                m[r][i] += m[r][j]
            continue
        m[k], m[piv] = m[piv], m[k]
        for row in m:
            row[k], row[piv] = row[piv], row[k]
        d = m[k][k]
        if d > 0:
            pos += 1
        for i in range(k + 1, n):
            f = m[i][k] / d
            if f:
                for c in range(k, n):
                    m[i][c] -= f * m[k][c]
        for i in range(k + 1, n):
            m[k][i] = Fraction(0); m[i][k] = Fraction(0)
        k += 1
    return pos


def exact_check(p, s, den=10**15):
    h = weights(s); n = len(h)
    q = [[Fraction(float(p[i, j] / p.max())).limit_denominator(den) for j in range(n)] for i in range(n)]
    q = [[q[min(i, j)][max(i, j)] for j in range(n)] for i in range(n)]
    if any(v <= 0 for row in q for v in row):
        return None
    if inertia_pos(q) > 1:
        return None
    r = Fraction(1)
    for i in range(n):
        r *= q[i][i] ** (h[i] * (h[i] - 1) // 2)
        for j in range(i + 1, n):
            r *= q[i][j] ** (h[i] * h[j])
    return r if r > 2 ** s else None


def main():
    s, restarts, steps, seed = (int(v) for v in sys.argv[1:5])
    rng = np.random.default_rng(seed)
    top = -1e9
    for t in range(restarts):
        v, p = climb(s, steps, rng)
        top = max(top, v)
        if v > s * np.log(2) + 1e-9:
            r = exact_check(p, s)
            if r is not None:
                print(f"VIOL s={s} R={float(r):.12g} > 2^s={2**s}", flush=True)
                print("P =", np.array2string(p / p.max(), precision=8, max_line_width=200), flush=True)
            else:
                print(f"CANDIDATE s={s} float R={np.exp(v):.12g} failed the exact recheck", flush=True)
        if t % 10 == 0:
            print(f"# s={s} restart {t} best R so far {np.exp(top):.10g} (2^s = {2**s})", flush=True)
    print(f"# done s={s} restarts={restarts} best R={np.exp(top):.12g} ratio to 2^s {np.exp(top)/2**s:.10f}")


if __name__ == "__main__":
    main()
