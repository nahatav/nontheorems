"""arXiv 1401.6667 Conj 17: rank over F_p of the second base-p digit of UV, with r columns/rows in play, is at most (generically equal to)
sum_{i=0..k} C(r+2i,2i+1) + C(r+2k-1,2k) - 2r, p=2k+1.  The largest possible rank is that of the p^r x p^r matrix digit1(u.v), u,v in [0,p-1]^r."""
import numpy as np,itertools as I,sys,time
from math import comb
def rank(M,p):
    M=M.astype(np.int64)%p;r=0;R,C=M.shape
    for j in range(C):
        k=np.nonzero(M[r:,j])[0]
        if len(k)==0:continue
        k=k[0]+r;M[[r,k]]=M[[k,r]];M[r]=M[r]*pow(int(M[r,j]),-1,p)%p;f=M[r+1:,j].copy();z=np.nonzero(f)[0];M[r+1+z,j:]=(M[r+1+z,j:]-f[z,None]*M[r,j:][None])%p;r+=1
        if r==R:break
    return r
for p,r in((3,1),(3,2),(3,3),(3,4),(3,5),(3,6),(5,1),(5,2),(5,3),(5,4),(7,1),(7,2),(7,3),(11,1),(11,2),(13,1),(13,2)):
    k=p//2;b=sum(comb(r+2*i,2*i+1) for i in range(k+1))+comb(r+2*k-1,2*k)-2*r
    V=np.array(list(I.product(range(p),repeat=r)));R=np.random.default_rng(1);n=len(V)
    S=V if n<=1400 else V[R.choice(n,1400,replace=False)];T=V if n<=1400 else V[R.choice(n,1400,replace=False)]
    D=(S@T.T)//p%p;x=rank(D,p);print(f'p={p} r={r} vectors {len(S)} of {n}: rank {x}, conjectured {b}',('','*** EXCEEDS')[x>b],('','below')[x<b],flush=True)
