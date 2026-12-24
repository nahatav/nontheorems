"""Exact check (integers only) of the affine-plane counterexample, built from its rule, not from src/inertia/planes.py.
Vertices (i,x,y), i in 0..2, x,y mod q.  Blocks 0-0 and 0-1: adjacent iff x, y and x+y all differ; block 1-1: x and y both differ;
0-2 and 1-2: same (x,y); 2-2: no edges.  p(t) = t^3-3t^2-4t-1 has p(-1)=-1, p(-1/2)=1/8, p(0)=-1: two roots in (-1,0); it is irreducible (+-1 are not roots).
If p(A) Z = 0 with rank Z = 3r, each root of p is an eigenvalue at least r times, so at least 2r eigenvalues lie in (-1,0),
and n-(G)+n-(co-G) >= n-1+2r, because A(co-G) = J-I-A and J has rank 1."""
import numpy as np,sys
def rank_mod(Z,l=1000003):
    Z=Z.copy()%l;r=0
    for c in range(Z.shape[1]):
        p=np.nonzero(Z[r:,c])[0]
        if len(p)==0:continue
        p=p[0]+r;Z[[r,p]]=Z[[p,r]];Z[r]=Z[r]*pow(int(Z[r,c]),-1,l)%l;m=Z[:,c].copy();m[r]=0;nz=np.nonzero(m)[0];Z[nz]=(Z[nz]-m[nz,None]*Z[r])%l;r+=1
        if r==len(Z):break
    return r
q=int(sys.argv[1]);V=[(i,x,y) for i in range(3) for x in range(q) for y in range(q)];n=len(V)
def adj(a,b):
    (i,x,y),(j,u,v)=sorted((a,b))
    if j==2:return i<2 and (x,y)==(u,v)
    if i==1:return x!=u and y!=v
    return x!=u and y!=v and (x+y-u-v)%q!=0
A=np.array([[int(adj(a,b)) for b in V] for a in V],dtype=np.int64);assert (A==A.T).all() and not A.diagonal().any()
same=lambda f:np.array([[int(f(a)==f(b)) for b in V] for a in V],dtype=np.int64)
Z=q*q*np.eye(n,dtype=np.int64)-q*(same(lambda t:t)*0+same(lambda t:(t[0],t[1]))+same(lambda t:(t[0],t[2]))+same(lambda t:(t[0],(t[1]+t[2])%q)))+2*same(lambda t:t[0])
A2=A@A;P=A2@A-3*A2-4*A-np.eye(n,dtype=np.int64);assert not (P@Z).any();R=rank_mod(Z);assert R%3==0;r=R//3
print(f"q={q} n={n} edges={A.sum()//2}: p(A)Z=0 exactly, rank Z >= {R}; eigenvalues in (-1,0) >= {2*r}, claimed bound {(n-1)/2}, violated {2*r>(n-1)/2}; n-(G)+n-(co-G) >= {n-1+2*r}, claimed bound {1.5*(n-1)}, violated {n-1+2*r>1.5*(n-1)}")
