"""arXiv 1304.7587: roots of the Ehrhart polynomial of the hypersimplex D(d,n), n >= 2d, conjectured to satisfy -n/d < Re < 0.
L(t) = sum_{j<d} (-1)^j C(n,j) C((d-j)t - j + n-1, n-1).  Exact Routh test in rationals for both sides.  usage: hypersimplex.py nmin nmax [workers]"""
import sys,time
from fractions import Fraction as F
from math import comb,factorial,gcd
from multiprocessing import Pool
def lin(p,a,b):                       # p(t)*(a t+b)
    r=[0]*(len(p)+1)
    for i,c in enumerate(p):r[i]+=b*c;r[i+1]+=a*c
    return r
def ehr(d,n):                         # (n-1)! L(t), integer coefficients
    L=[0]*n
    for j in range(d):
        p=[(-1)**j*comb(n,j)]
        for i in range(1,n):p=lin(p,d-j,i-j)
        for i,c in enumerate(p):L[i]+=c
    return L
def hurwitz(p):                       # all roots Re<0 (p integer, low to high); fraction-free Routh, sign-preserving scaling
    p=p[::-1]
    if p[0]<0:p=[-x for x in p]
    if min(p)<=0:return False
    a,b=p[0::2],p[1::2]
    while b:
        if b[0]<=0:return False
        c=[b[0]*a[i+1]-a[0]*(b[i+1] if i+1<len(b) else 0) for i in range(len(a)-1)]
        g=0
        for x in c:g=gcd(g,x)
        c=[x//g for x in c] if g else c
        a,b=b,c
    return True
def shift(p,u,v):                     # v^deg * p(-(u/v) - s)
    n=len(p);r=[0]
    for i in range(n-1,-1,-1):
        q=lin(r,-v,-u);q[0]+=p[i]*v**(n-1-i);r=q
    while r and r[-1]==0:r.pop()
    return r
def val(p,t):return sum(c*t**i for i,c in enumerate(p))
def job(a):
    d,n=a;p=ehr(d,n);g=gcd(n,d);return d,n,val(p,1)==factorial(n-1)*comb(n,d),hurwitz(p),hurwitz(shift(p,n//g,d//g))
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]);J=[(d,n) for n in range(a,b+1) for d in range(1,n//2+1)];bad=0;t=time.time()
    with Pool(int(sys.argv[3]) if len(sys.argv)>3 else 6) as P:
        for d,n,ok,l,r in P.imap_unordered(job,J,4):
            assert ok
            if not(l and r):bad+=1;print('FAILS d',d,'n',n,'Re<0:',l,'Re>-n/d:',r,flush=True) if bad<25 else 0
    print('pairs',len(J),'fails',bad,'sec',round(time.time()-t,1))
