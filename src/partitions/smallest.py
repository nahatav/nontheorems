"""Smallest counterexamples to Borg's fixed-length conjecture (arXiv 1304.6563, Conj. 1.2). For each (n,k):
if the partitions without a 1 can be matched to distinct DISJOINT partitions containing a 1, an intersecting family (one from each matched pair at most) is <= the star.
Otherwise solve the maximum intersecting family exactly (HiGHS integer program, or an upper bound if time runs out). usage: smallest.py nmin nmax"""
import sys,numpy as np,time
from scipy.sparse import csr_matrix,lil_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching as mbm
from scipy.optimize import milp,LinearConstraint,Bounds
def parts(n,k,m):
    if k==0:
        if n==0:yield 0
        return
    for a in range(min(m,n-k+1),0,-1):
        if a*k<n:break
        for r in parts(n-a,k-1,a):yield r|1<<a
def exact(M,star,tl=40):
    # equal supports are twins: merge with weights; cover the disjointness graph by greedy cliques
    V={};
    for x in M:V[x]=V.get(x,0)+1
    S=list(V);w=np.array([V[x] for x in S]);N=len(S);E={(i,j) for i in range(N) for j in range(i) if not S[i]&S[j]};A={i:set() for i in range(N)}
    for i,j in E:A[i].add(j);A[j].add(i)
    R=[]
    while E:
        i,j=next(iter(E));C=[i,j];c=A[i]&A[j]
        while c:
            v=max(c,key=lambda z:sum((max(z,u),min(z,u)) in E for u in C));C.append(v);c&=A[v]
        R.append(C);E-={(max(a,b),min(a,b)) for a in C for b in C if a!=b}
    B=lil_matrix((len(R),N))
    for r,C in enumerate(R):
        for v in C:B[r,v]=1
    r=milp(-w,constraints=LinearConstraint(B.tocsr(),ub=1),integrality=np.ones(N),bounds=Bounds(0,1),options={'time_limit':tl})
    return (round(-r.fun) if r.x is not None else None),r.status,r.mip_dual_bound,[S[i] for i in range(N) if r.x is not None and r.x[i]>.5]
if __name__=='__main__':
    t0=time.time();left=[]
    for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
        for k in range(2,n):
            M=list(parts(n,k,n));A=[x for x in M if not x&2];B=[x for x in M if x&2]
            if not A:continue
            r,c=[],[]
            for i,x in enumerate(A):
                for j,y in enumerate(B):
                    if not x&y:r.append(i);c.append(j)
            m=mbm(csr_matrix((np.ones(len(r)),(r,c)),shape=(len(A),len(B))),perm_type='column') if r else np.array([-1])
            if (m>=0).sum()<len(A):
                v,st,db,F=exact(M,len(B));left.append((n,k));print(f'n={n} k={k} partitions {len(M)} star {len(B)} unmatched {len(A)-(m>=0).sum()} -> max {v} ({"exact" if st==0 else "time limit, bound "+str(-db)})',"COUNTEREXAMPLE" if v and v>len(B) else '',flush=True)
    print(sys.argv[1:],'done; not settled by matching:',len(left),'sec',round(time.time()-t0))
