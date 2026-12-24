"""acq.py : total acquisition on the triangular grid T_n (arXiv 2612.32412). T_n = triangle of side n cut into n^2 unit cells; vertices = cells.
a_t(T_n) = least number of parts in a partition of the cells into constructible footprints. Conjecture: ceil((n^2+2n+10)/8) for n = 5 and n >= 7.
Cells are (r,c), 0 <= c <= 2r, up cell when c is even. usage: acq.py lp N0 N1 | acq.py ilp N K SECONDS"""
import sys
from functools import lru_cache
def nb(q):
    r,c=q
    return [(r,c-1),(r,c+1),(r+1,c+1) if c%2==0 else (r-1,c-1)]
def constructible(S):
    """Can all tokens of S be gathered? Exhaustive play of the game, moves inside S only."""
    S=sorted(S);ix={q:i for i,q in enumerate(S)};A=[[ix[p] for p in nb(q) if p in ix] for q in S];seen=set()
    def go(st):
        if st in seen:return False
        seen.add(st)
        if sum(v>0 for v in st)==1:return True
        for i,v in enumerate(st):
            if v:
                for j in A[i]:
                    if st[j]>=v:
                        w=list(st);w[j]+=v;w[i]=0
                        if go(tuple(w)):return True
        return False
    return go((1,)*len(S))
@lru_cache(None)
def tiles():
    """Constructible sets up to translation, anchored at a cell of a large triangle; returns lists of (dr,dc) from an up or down anchor (smallest cell)."""
    out={0:set(),1:set()};counts={}
    for par in (0,1):
        base=(20,20+par);lev={frozenset([base])}
        for k in range(1,9):
            for s in lev:
                m=min(s)
                if constructible(s):out[m[1]%2].add(tuple(sorted((r-m[0],c-m[1]) for r,c in s)))
            nx=set()
            for s in lev:
                for q in s:
                    for p in nb(q):
                        if p not in s:nx.add(s|{p})
            seen=set();lev=set()
            for s in nx:
                m=min(s);key=(m[1]%2,tuple(sorted((r-m[0],c-m[1]) for r,c in s)))
                if key not in seen:seen.add(key);lev.add(s)
    return out
def place(n):
    """All placements in T_n, as frozensets of cells."""
    T=tiles();res=[]
    for r in range(n):
        for c in range(2*r+1):
            for t in T[c%2]:
                s=[(r+a,c+b) for a,b in t]
                if all(0<=x<n and 0<=y<=2*x for x,y in s):res.append(frozenset(s))
    return res
def matrix(n):
    import numpy as np
    from scipy.sparse import csc_matrix
    P=place(n);R=[];C=[]
    for j,s in enumerate(P):
        for r,c in s:R.append(r*r+c);C.append(j)
    return P,csc_matrix((np.ones(len(R)),(R,C)),shape=(n*n,len(P)))
def conj(n):return -(-(n*n+2*n+10)//8)
if __name__=="__main__":
    import numpy as np,time
    from collections import Counter
    from scipy.optimize import linprog,milp,LinearConstraint,Bounds
    if sys.argv[1]=="lp":
        T=tiles();print("oriented tiles by size",sorted(Counter(len(t) for q in T.values() for t in q).items()))
        for n in range(int(sys.argv[2]),int(sys.argv[3])+1):
            t0=time.time();P,A=matrix(n);z=linprog(np.ones(len(P)),A_eq=A,b_eq=np.ones(n*n),bounds=(0,None),method="highs-ipm")
            print(f"n={n} placements {len(P)} LP {z.fun:.6f} conjecture {conj(n)}  (n^2+2n)/8 = {(n*n+2*n)/8:.3f}  {time.time()-t0:.1f}s",flush=True)
    if sys.argv[1]=="ilp":
        n,K,sec=int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]);P,A=matrix(n)
        cons=[LinearConstraint(A,np.ones(n*n),np.ones(n*n)),LinearConstraint(np.ones((1,len(P))),0,K)]
        z=milp(np.ones(len(P)),constraints=cons,integrality=np.ones(len(P)),bounds=Bounds(0,1),options={"time_limit":sec})
        print(f"n={n} at most {K} parts: {z.message} value {z.fun} bound {getattr(z,'mip_dual_bound',None)}")
        if z.x is not None:print([sorted(P[j]) for j in range(len(P)) if z.x[j]>.5])
