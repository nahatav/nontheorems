"""AIM problem list "Stability and hyperbolicity", Conjecture 8.1 (A. Vishnyakova): p_n(z) = sum_{k=0}^n (-1)^k (2k+1) z^{k(k+1)}
has no real zeros for even n and exactly two for odd n. With x = z^2 (z real <=> x >= 0) this is about positive zeros of
f_n(x) = sum (-1)^k (2k+1) x^{k(k+1)/2}: none for even n, exactly one for odd n (f_n(0) = 1, so z = 0 is never a zero).
Counts sign changes of f_n on a fine grid of (0, X] in high precision; a grid count is a lower bound for the number of zeros,
so any count above the conjectured one is a counterexample candidate (then confirm with exact Sturm sequences).
usage: python vishnyakova.py NMAX GRID"""
import sys
from mpmath import mp, mpf
mp.dps = 60
NMAX, GRID = int(sys.argv[1]), int(sys.argv[2])
xs = [mpf(i) / GRID * 3 for i in range(1, GRID + 1)]        # (0, 3]; zeros beyond 3 cannot occur (top term dominates)
for n in range(1, NMAX + 1):
    def f(x): return sum((-1)**k * (2*k + 1) * x**(k*(k+1)//2) for k in range(n + 1))
    vals = [f(x) for x in xs]
    ch = sum(1 for a, b in zip(vals, vals[1:]) if (a > 0) != (b > 0))
    want = 0 if n % 2 == 0 else 1
    # beyond x = 3: the last term dominates once (2n+1) x^{T_n} > sum of the others; check sign at 3 matches (-1)^n
    flag = "" if ch == want and (vals[-1] > 0) == (n % 2 == 0) else "  <-- CHECK"
    print(f"n={n} sign changes on (0,3]: {ch} (conjecture {want}){flag}", flush=True)
