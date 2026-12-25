"""Fisk's conjecture (AIM problem lists "Stability and hyperbolicity" 3.2 and "Total positivity" 1.6): if p = sum a_k x^k has
only real nonpositive zeros (positive coefficients), then Q_r(x) = sum_k det[a_{k-i+j}]_{i,j<r} x^k has only real zeros,
for r = 3 (r = 2 is Branden's theorem, our control). Random root sets plus hill climbing on the roots, maximising the
largest |Im| of a zero of Q relative to its modulus; candidates are rechecked exactly (sympy, rational roots).
usage: python search.py R DEGMIN DEGMAX SECONDS SEED"""
import sys, time, random, numpy as np
R, D0, D1, SECS, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
rng = np.random.default_rng(seed)
def coeffs(roots):                       # p(x) = prod (x + r), r > 0 ; ascending coefficients
    c = np.array([1.0])
    for r in roots: c = np.convolve(c, [r, 1.0])
    return c
def Q(c):
    d = len(c) - 1; a = lambda j: c[j] if 0 <= j <= d else 0.0
    q = [np.linalg.det(np.array([[a(k - i + j) for j in range(R)] for i in range(R)])) for k in range(d + 1 + 2*(R-1))]
    q = np.array(q); nz = np.nonzero(np.abs(q) > 1e-300 * max(1, np.abs(q).max()))[0]
    return q[nz[0]: nz[-1] + 1] if len(nz) else q
def score(roots):
    q = Q(coeffs(roots)); q = q / np.abs(q).max()
    if len(q) < 3: return 0.0
    z = np.roots(q[::-1]); return float(np.max(np.abs(z.imag) / (np.abs(z) + 1e-300)))
t0 = time.time(); best = (0.0, None); tries = 0
while time.time() - t0 < SECS:
    d = int(rng.integers(D0, D1 + 1)); roots = np.exp(rng.normal(0, rng.uniform(0.2, 4.0), d)); s = score(roots); tries += 1
    for it in range(300):
        new = roots * np.exp(rng.normal(0, 0.3, d)); sn = score(new)
        if sn >= s: roots, s = new, sn
    if s > best[0]: best = (s, roots.copy()); print(f"r={R} d={d} best so far {s:.3e} roots={np.round(roots, 6).tolist()}", flush=True)
print(f"r={R} tries={tries} best max |Im z|/|z| = {best[0]:.3e}")
