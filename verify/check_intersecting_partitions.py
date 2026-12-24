"""arXiv 1304.6563 Conj. 1.2 (already refuted in arXiv 2610.01747). Star = k-part partitions of n containing 1; rival = those containing at least two of {1,2,3}.
Counts by plain listing, compared with a pure-Python recurrence, then the recurrence is used for larger n."""
import sys
from functools import lru_cache
sys.setrecursionlimit(10000)
def parts(n,k,m):                     # listing, parts <= m, nonincreasing
    if k==0:
        if n==0:yield ()
        return
    for a in range(min(m,n-k+1),0,-1):
        if a*k<n:break
        for r in parts(n-a,k-1,a):yield (a,)+r
def table(N,forbid):
    t=[[0]*(N+1) for _ in range(N+1)];t[0][0]=1
    for p in range(1,N+1):
        if p in forbid:continue
        for k in range(1,N+1):
            a,b=t[k],t[k-1]
            for n in range(p,N+1):
                if b[n-p]:a[n]+=b[n-p]
    return t
def diff(N):
    T={f:table(N,f) for f in((1,),(1,2),(1,3),(1,2,3),(2,3))};g=lambda f,k,n:T[f][k][n]
    return lambda n,k:(g((1,),k,n)-g((1,2),k,n)-g((1,3),k,n)+g((1,2,3),k,n))-(g((2,3),k,n)-g((1,2,3),k,n))
M=30;d=diff(M);A=table(M,())
for n in range(2,M+1):
    for k in range(2,n+1):
        L=list(parts(n,k,n));s=sum(1 in x for x in L);r=sum(len({1,2,3}&set(x))>=2 for x in L)
        assert len(L)==A[k][n] and r-s==d(n,k),(n,k,len(L),A[k][n],r-s,d(n,k))
print('recurrence = listing for all n <=',M)
N=int(sys.argv[1]);d=diff(N);A=table(N,());H=[(n,k,d(n,k)) for n in range(2,N+1) for k in range(2,n+1) if d(n,k)>0]
print('n <=',N,': rival beats star for',len(H),'pairs; first',H[:6])
if H:
    n,k,x=H[0];print('n',n,'k',k,'partitions',A[k][n],'star',A[k-1][n-1],'rival',A[k-1][n-1]+x)
