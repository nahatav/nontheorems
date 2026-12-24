"""Integer symmetric f x f matrices with f-1 eigenvalues strictly inside (-1,0): M = K v v^T + B, B = nearest integer matrix to -I/2 + v w^T + w v^T.
Checked exactly: characteristic polynomial over Z and a Sturm chain over Q."""
import numpy as np,random,sys
from fractions import Fraction as Fr
def charpoly(M):            # Faddeev-LeVerrier, integers
    n=len(M);I=[[int(i==j) for j in range(n)] for i in range(n)];c=[1];N=I
    for k in range(1,n+1):
        N=[[sum(M[i][l]*N[l][j] for l in range(n)) for j in range(n)] for i in range(n)];t=-sum(N[i][i] for i in range(n));assert t%k==0;t//=k;c.append(t)
        for i in range(n):N[i][i]+=t
    return c
def sturm(c,a,b):           # number of distinct roots in (a,b), a and b not roots
    P=[[Fr(x) for x in c],[Fr(x*(len(c)-1-i)) for i,x in enumerate(c[:-1])]]
    while len(P[-1])>1:
        r=P[-2][:];d=P[-1]
        while len(r)>=len(d):
            f=r[0]/d[0]
            for i in range(len(d)):r[i]-=f*d[i]
            r.pop(0)
        while r and r[0]==0:r.pop(0)
        if not r:return None     # repeated root
        P.append([-x for x in r])
    def V(x):
        s=[]
        for p in P:
            v=Fr(0)
            for q in p:v=v*x+q
            if v:s.append(v>0)
        return sum(s[i]!=s[i+1] for i in range(len(s)-1))
    return V(Fr(a))-V(Fr(b))
def find(f,H,iters,rng):
    best=None
    for _ in range(iters):
        v=rng.integers(-H,H+1,f).astype(float)
        if not v.any():continue
        W=rng.random((400,f));X=v[None,:,None]*W[:,None,:]+W[:,:,None]*v[None,None,:]-0.5*np.eye(f);B=np.rint(X)
        Q=np.linalg.svd(v[None,:])[2][1:];w=np.linalg.eigvalsh(Q@B@Q.T)
        for h in np.where((w[:,0]>-1+1e-6)&(w[:,-1]<-1e-6))[0]:
            for K in range(0,40):
                for sg in (1,-1):
                    M=sg*K*np.outer(v,v)+B[h];e=np.linalg.eigvalsh(M)
                    if ((e>-1+1e-9)&(e<-1e-9)).sum()==f-1:
                        s=int(np.abs(M).max())
                        if best is None or s<best[0]:best=(s,M.astype(int).tolist())
                        break
                else:continue
                break
    return best
if __name__=="__main__":
    rng=np.random.default_rng(5)
    for f,H,it in ((3,3,300),(4,5,4000),(5,9,20000)):
        b=find(f,H,it,rng)
        if b:c=charpoly(b[1]);print(f,"largest entry",b[0],b[1],"charpoly",c,"roots in (-1,0):",sturm(c,-1,0),flush=True)
        else:print(f,"none found",flush=True)
