"""Look for a non-positive coefficient in X_m^(l)(1/(1+x)), X_m^(l)((1-x)/(1+x)) (Conjecture 4.1(2)) and
G_k(1/(1+x)), G_k((1-x)/(1+x)) (Conjecture 4.1(3)) of arXiv 2204.02628.  usage: python src/habiro/scan.py N MMAX KMAX"""
import sys, os, importlib.util
spec = importlib.util.spec_from_file_location("c", os.path.join(os.path.dirname(os.path.abspath(__file__)), "coeffs.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
N, MMAX, KMAX = map(int, sys.argv[1:4])
for sub in ("inv", "mob"):
    c.SUB = sub; c.N = N; c.qpow.cache_clear(); c.qbin.cache_clear()
    for m in range(1, MMAX + 1):
        for l in range(m):
            v = c.X(m, l); bad = [i for i, x in enumerate(v) if x <= 0]
            print(f"X m={m} l={l} {sub}: min coefficient index {min(range(N+1), key=lambda i: v[i])}, first={v[:4]}, nonpositive at {bad}", flush=True)
    for k in range(1, KMAX + 1):
        v = c.G(k); bad = [i for i, x in enumerate(v) if x <= 0]
        print(f"G k={k} {sub}: first={v[:4]}, nonpositive at {bad}", flush=True)
