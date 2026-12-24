"""duals.py N... : optimal LP weights of the cells of T_N (sum over any footprint <= 1), averaged over the 6 symmetries; writes OUT/dual_N.txt.
Also writes the footprint positions, so that beam.cpp needs no geometry. usage: duals.py OUT N1 N2 ..."""
import sys,os;sys.path.insert(0,os.path.dirname(__file__))
import acq,numpy as np
from scipy.optimize import linprog
def sym(n):
    """the 6 symmetries as maps of cells, through barycentric coordinates (r-floor) of the cell"""
    def bary(q):
        r,c=q;k=c//2;up=c%2==0
        return (n-1-r,k,r-k) if up else (n-1-r,k,r-1-k)     # up: sums to n-1; down: sums to n-2
    inv={}
    for r in range(n):
        for c in range(2*r+1):inv[(c%2,)+bary((r,c))]=(r,c)
    from itertools import permutations
    return [{q:inv[(q[1]%2,)+tuple(bary(q)[i] for i in p)] for q in inv.values()} for p in permutations(range(3))]
for n in map(int,sys.argv[2:]):
    P,A=acq.matrix(n);z=linprog(-np.ones(n*n),A_ub=A.T,b_ub=np.ones(len(P)),bounds=(None,None),method="highs-ipm");y=z.x
    G=sym(n);w={q:np.mean([y[g[q][0]**2+g[q][1]] for g in G]) for q in G[0]}
    assert max(sum(w[q] for q in s) for s in P)<1+1e-6
    with open(f"{sys.argv[1]}/dual_{n}.txt","w") as f:
        f.write(f"{n} {len(P)}\n"+" ".join(f"{w[(r,c)]:.9f}" for r in range(n) for c in range(2*r+1))+"\n")
        for s in P:f.write(f"{len(s)} "+" ".join(str(r*r+c) for r,c in s)+"\n")
    print(f"n={n} LP {sum(w.values()):.4f} conjecture {acq.conj(n)}",flush=True)
