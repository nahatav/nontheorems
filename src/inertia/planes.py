"""Graphs with almost all eigenvalues in (-1,0)  (against the withdrawn Conjectures 2, 3 of Wocjan-Elphick, arXiv 1709.04009).
Points of the affine plane F_q^2, C_s = 'same line of parallel class s' (a 0/1 matrix, diagonal 1).  For an integer d let
   S(d) = J + d I - (C_0+...+C_d)   (d >= 0; S(0) may also be the zero matrix, S(1) the identity off the diagonal),
   S(-e) = C_1+...+C_e - e I.
These are symmetric 0/1 matrices with zero diagonal acting as the scalar d on functions with zero sum on every line used.
For an integer symmetric f x f matrix M put S(M_ij) in block (i,j): a graph on f q^2 vertices in which every eigenvalue of M occurs about q^2 times."""
import numpy as np, itertools, sys
def classes(q,k):
    pts=[(x,y) for x in range(q) for y in range(q)];out=[]
    for s in range(k):
        key=np.array([x if s==0 else (y+(s-1)*x)%q for x,y in pts]);out.append((key[:,None]==key[None,:]).astype(np.int64))
    return out
def graph(M,q):
    M=np.array(M);f=len(M);N=q*q;k=int(max(M.max()+1,-M.min(),1));assert k<=q+1
    C=classes(q,k);J=np.ones((N,N),np.int64);I=np.eye(N,dtype=np.int64);A=np.zeros((f*N,f*N),np.int64)
    for i in range(f):
        for j in range(f):
            d=M[i,j]
            if d==0:B=0*I
            elif d==1 and i!=j:B=I
            elif d>0:B=J+d*I-sum(C[:d+1])
            else:B=sum(C[:-d])+d*I
            A[i*N:(i+1)*N,j*N:(j+1)*N]=B
    assert (A==A.T).all() and set(np.unique(A))<={0,1} and np.trace(A)==0
    return A
def report(A,name=""):
    n=len(A);w=np.linalg.eigvalsh(A.astype(float));v=np.linalg.eigvalsh((1-np.eye(n)-A).astype(float));t=1e-7
    a=int(((w>-1+t)&(w<-t)).sum());b=int((w<-t).sum()+(v<-t).sum())
    print(f"{name} n={n}: in (-1,0) {a} vs 0.5(n-1)={0.5*(n-1)}  ratio {a/n:.4f};  n-(G)+n-(co-G) = {b} vs 1.5(n-1)={1.5*(n-1)}  ratio {b/n:.4f}",flush=True);return a,b
def search(f,lo,hi):
    """integer symmetric f x f matrices with f-1 eigenvalues strictly in (-1,0), smallest largest entry"""
    best=None;pairs=list(itertools.combinations(range(f),2))
    for dg in itertools.combinations_with_replacement(range(lo,hi+1),f):
        O=np.array(list(itertools.product(range(lo,hi+1),repeat=len(pairs))));X=np.zeros((len(O),f,f))
        for a,(i,j) in enumerate(pairs):X[:,i,j]=X[:,j,i]=O[:,a]
        for i in range(f):X[:,i,i]=dg[i]
        w=np.linalg.eigvalsh(X);k=((w>-1+1e-9)&(w<-1e-9)).sum(1)
        for h in np.where(k==f-1)[0]:
            c=(np.abs(X[h]).max(),np.abs(X[h]).sum())
            if best is None or c<best[0]:best=(c,X[h].astype(int).tolist(),w[h])
    return best
if __name__=="__main__":
    M3=[[2,2,1],[2,1,1],[1,1,0]];print(np.linalg.eigvalsh(np.array(M3,float)))
    for q in (3,5,7,11,13,17,23):report(graph(M3,q),f"M3 q={q}")
    print("best 3x3",search(3,-3,3));print("best 4x4",search(4,-3,3))
