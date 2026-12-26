import sys
from functools import lru_cache
from collections import defaultdict
def nodes_info(lam,e):
    # addable and removable nodes with (row, residue)
    lam=list(lam); rows=len(lam); add=[];rem=[]
    for r in range(rows+1):
        L=lam[r] if r<rows else 0
        prev=lam[r-1] if r>0 else 10**9
        if L<prev: add.append((r,(L-r)%e))
        if r<rows and (r+1==rows or lam[r+1]<L): rem.append((r,(L-1-r)%e))
    return add,rem
E=int(sys.argv[1]); DMAX=int(sys.argv[2])
@lru_cache(maxsize=None)
def D(lam):
    if not lam: return {0:1}
    add,rem=nodes_info(lam,E); out=defaultdict(int)
    for (r,i) in rem:
        dA=sum(1 for (rr,ii) in add if rr>r and ii==i)-sum(1 for (rr,ii) in rem if rr>r and ii==i)
        mu=list(lam); mu[r]-=1
        if mu[r]==0: mu.pop()
        for k,v in D(tuple(mu)).items(): out[k+dA]+=v
    return dict(out)
def parts(n,m=None):
    if m is None: m=n
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for p in parts(n-k,k): yield (k,)+p
def seq(P):
    ks=sorted(P); step=2 if E==2 else 1
    return [P.get(k,0) for k in range(ks[0],ks[-1]+1,step)],ks[0]
def unimodal(a):
    i=0
    while i+1<len(a) and a[i]<=a[i+1]: i+=1
    while i+1<len(a) and a[i]>=a[i+1]: i+=1
    return i==len(a)-1
def logconc(a):
    return all(a[i]*a[i]>=a[i-1]*a[i+1] for i in range(1,len(a)-1))
def nointernalzero(a): return all(x>0 for x in a)
bad=[]
for d in range(1,DMAX+1):
    G=defaultdict(int); badlam=0
    for lam in parts(d):
        P=D(lam)
        for a,x in P.items():
            for b,y in P.items(): G[a+b]+=x*y
        s,_=seq(P)
        if E==2 and not (logconc(s) and nointernalzero(s)): badlam+=1; bad.append(('Conj2(1)',d,lam,s))
        if E>=3 and (len(lam)==1 or lam[1]<=1 or (len(lam)==2 and (lam[0]-lam[1])%E==E-1)) and not (logconc(s) and nointernalzero(s)): bad.append(('Conj2(2)',d,lam,s))
    s,lo=seq(dict(G)); assert sum(s)==__import__('math').factorial(d)
    ok=unimodal(s) and (E!=2 or (logconc(s) and nointernalzero(s)))
    if not ok: bad.append(('Conj1',d,s))
    if d<=6 or d%5==0: print('d',d,'low deg',lo,'grdim',s if d<=6 else '...', 'ok' if ok else 'FAIL', flush=True)
print('e',E,'up to d',DMAX,'failures:',len(bad))
for b in bad[:12]: print(b)
