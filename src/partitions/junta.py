"""Largest intersecting family of partitions of n (any length) that is decided by which of the parts 1..m occur; exact integer program over the 2^m patterns."""
import sys,numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import csr_matrix
m,a,b=map(int,sys.argv[1:4])
t=[[0]*(b+1) for _ in range(1<<m)]    # t[pattern][n]
free=[1]+[0]*b
for p in range(m+1,b+1):
    for n in range(p,b+1):free[n]+=free[n-p]
for S in range(1<<m):
    r=free[:]
    for i in range(m):
        if S>>i&1:
            p=i+1;q=[0]*(b+1)
            for n in range(p,b+1):q[n]=r[n-p]+q[n-p]
            r=q
    t[S]=r
P=[(x,y) for x in range(1,1<<m) for y in range(1,x) if not x&y]
A=csr_matrix((np.ones(2*len(P)),(np.repeat(np.arange(len(P)),2),np.array(P).ravel()-1)),shape=(len(P),(1<<m)-1))
for n in range(a,b+1):
    w=np.array([t[S][n] for S in range(1,1<<m)],float);star=sum(t[S][n] for S in range(1<<m) if S&1)
    r=milp(-w,constraints=LinearConstraint(A,ub=1),integrality=np.ones(len(w)),bounds=Bounds(0,1),options={'time_limit':20})
    if r.x is None:print(n,'no solution');continue
    F=[S for S in range(1,1<<m) if r.x[S-1]>.5];v=sum(t[S][n] for S in F);assert all(x&y for x in F for y in F)
    mn=[S for S in F if not any(T!=S and T&S==T for T in F)]
    print('n',n,'total',sum(t[S][n] for S in range(1<<m)),'star',star,'best',v,'gain',v-star,'exact' if r.status==0 else 'time limit','minimal sets',[[i+1 for i in range(m) if S>>i&1] for S in mn] if v>star else '')
