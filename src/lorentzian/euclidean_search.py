"""Euclidean functional search for Tang and Wang's Conjecture 1.6 (arXiv 2612.38194).

By Proposition 1.7 and Proposition 4.3 of arXiv 2612.38194, Conjecture 1.6 is equivalent to C(u_s) = 2^s for all
s >= 1, and
    C(u_s) = 2^s * sup_{d, a, b, q} F_s(a, b, q),
where a_1, ..., a_s in R^d are distinct, b_1, ..., b_s in R^d, q_1, ..., q_s > 0, and
    F_s(a, b, q) = (prod_{i<k} |a_i - a_k|^2 * prod_{j<l} (|b_j - b_l|^2 + q_j + q_l) * prod_j q_j)
                   / prod_{i,j} (|a_i - b_j|^2 + q_j).
Unlike log-entry hill-climbing in matrix space, F_s is unconstrained on (R^d)^{2s} x R_{>0}^s (no eigenvalue check
per step). Any hit F_s > 1 is mapped back to a rational Lorentz Gram matrix P_kappa in L_{2s+1}^+ via Proposition 4.3
and verified by exact rational LDL^T inertia in search.py.

usage: python3 euclidean_search.py s d restarts seed
"""
import sys
import numpy as np
from scipy.optimize import minimize
from search import exact_check


def neg_log_F_and_grad(x, s, d):
    a = np.zeros((s, d))
    if s > 1:
        a[1:] = x[:(s - 1) * d].reshape(s - 1, d)  # fix a_1 = 0 by translation invariance
    off = (s - 1) * d
    b = x[off:off + s * d].reshape(s, d)
    lq = np.clip(x[off + s * d:], -40.0, 20.0)
    q = np.exp(lq)

    da = a[:, None, :] - a[None, :, :]
    dist_aa = np.sum(da * da, axis=-1)
    db = b[:, None, :] - b[None, :, :]
    dist_bb = np.sum(db * db, axis=-1) + q[:, None] + q[None, :]
    dab = a[:, None, :] - b[None, :, :]
    dist_ab = np.sum(dab * dab, axis=-1) + q[None, :]

    iu = np.triu_indices(s, 1)
    aa_u = np.maximum(dist_aa[iu], 1e-100)
    bb_u = np.maximum(dist_bb[iu], 1e-100)
    ab_m = np.maximum(dist_ab, 1e-100)

    logF = np.sum(np.log(aa_u)) + np.sum(np.log(bb_u)) + np.sum(lq) - np.sum(np.log(ab_m))

    inv_aa = np.zeros((s, s))
    inv_aa[iu] = 1.0 / aa_u
    inv_aa = inv_aa + inv_aa.T
    grad_a = 2.0 * np.sum(inv_aa[:, :, None] * da, axis=1) - 2.0 * np.sum((1.0 / ab_m)[:, :, None] * dab, axis=1)

    inv_bb = np.zeros((s, s))
    inv_bb[iu] = 1.0 / bb_u
    inv_bb = inv_bb + inv_bb.T
    grad_b = 2.0 * np.sum(inv_bb[:, :, None] * db, axis=1) + 2.0 * np.sum((1.0 / ab_m)[:, :, None] * dab, axis=0)

    grad_lq = q * (np.sum(inv_bb, axis=1) - np.sum(1.0 / ab_m, axis=0)) + 1.0
    grad = np.concatenate([grad_a[1:].ravel(), grad_b.ravel(), grad_lq])
    return -float(logF), -grad


def reconstruct_lorentzian(x, s, d, kappa=1e-12):
    """Map (a, b, q) to P_kappa in L_{2s+1}^+ via equations (4.7)-(4.8) of arXiv 2612.38194."""
    a = np.zeros((s, d))
    if s > 1:
        a[1:] = x[:(s - 1) * d].reshape(s - 1, d)
    off = (s - 1) * d
    b = x[off:off + s * d].reshape(s, d)
    q = np.exp(np.clip(x[off + s * d:], -40.0, 20.0))

    vecs = []
    vecs.append((1.0 + kappa, np.zeros(d), 1.0))
    for i in range(s):
        n2 = float(np.dot(a[i], a[i]))
        vecs.append(((n2 + 1.0) / 2.0 + kappa, a[i], (n2 - 1.0) / 2.0))
    for j in range(s):
        n2 = float(np.dot(b[j], b[j]))
        vecs.append(((n2 + q[j] + 1.0) / 2.0, b[j], (n2 + q[j] - 1.0) / 2.0))
    n = 2 * s + 1
    P = np.zeros((n, n))
    for i in range(n):
        ti, yi, ui = vecs[i]
        for j in range(n):
            tj, yj, uj = vecs[j]
            P[i, j] = ti * tj - float(np.dot(yi, yj)) - ui * uj
    return P


def main():
    s, d, restarts, seed = (int(v) for v in sys.argv[1:5])
    rng = np.random.default_rng(seed)
    bounds = [(-20.0, 20.0)] * ((2 * s - 1) * d) + [(-35.0, 10.0)] * s
    best_F = -1.0
    for r in range(restarts):
        if r % 3 == 0:
            a0 = rng.normal(0, 1.0, (s - 1, d))
            b0 = np.vstack([np.zeros((1, d)), a0]) + rng.normal(0, 0.05, (s, d))
            lq0 = rng.uniform(-12.0, -2.0, s)
        elif r % 3 == 1:
            a0 = rng.normal(0, 1.0, (s - 1, d))
            b0 = rng.normal(0, 1.0, (s, d))
            lq0 = rng.uniform(-6.0, 2.0, s)
        else:
            a0 = rng.uniform(-2.0, 2.0, (s - 1, d))
            b0 = rng.uniform(-2.0, 2.0, (s, d))
            lq0 = rng.uniform(-20.0, 0.0, s)
        x0 = np.concatenate([a0.ravel(), b0.ravel(), lq0])
        res = minimize(neg_log_F_and_grad, x0, args=(s, d), method="L-BFGS-B", jac=True, bounds=bounds,
                       options={"maxiter": 500, "ftol": 1e-15, "gtol": 1e-12})
        F_val = np.exp(-res.fun)
        if F_val > best_F:
            best_F = F_val
        if F_val > 1.0 + 1e-9:
            for kap in (1e-6, 1e-9, 1e-12):
                P = reconstruct_lorentzian(res.x, s, d, kappa=kap)
                chk = exact_check(P, s)
                if chk is not None:
                    print(f"VIOL s={s} d={d} R={float(chk):.12g} > 2^s={2**s}", flush=True)
                    return
            print(f"CANDIDATE s={s} float F_s={F_val:.12g} failed exact check", flush=True)
    print(f"# done s={s} d={d} restarts={restarts} max_F={best_F:.14f} best_R={(2**s)*best_F:.12g} (2^s={2**s})")


if __name__ == "__main__":
    main()
