"""Oboudi, arXiv 1303.3222: for partitions of N into k parts, X lexicographically larger than Y  <=>  T(Y) > T(X), i.e. I(T(X),x) >= I(T(Y),x) on [xi(T(Y)),0].
T(n1..nk): centre with k pendant paths of n_i - 1 vertices. Adjacent pairs in lexicographic order suffice (the order is transitive)."""
import sys;sys.path.insert(0,'src/indpoly')
from trees import mul,add,positive_on
from fractions import Fraction as F
import numpy as np
def parts(N,k,m):
    if k==0:
        if N==0:yield ()
        return
    for a in range(min(N,m),1,-1):   # n_i >= 2, i.e. every arm nonempty
        if a*k<N:break
        for r in parts(N-a,k-1,a):yield (a,)+r
P=[[1],[1,1]]
for i in range(2,60):P.append(add(P[-1],[0]+P[-2]))
def I(X):
    a=[1];b=[0,1]
    for x in X:a=mul(a,P[x-1]);b=mul(b,P[max(x-2,0)])
    return add(a,b)
bad=tot=eqs=0;eqx=None
for N in range(4,int(sys.argv[1])+1):
    for k in range(3,N//2+1):
        L=list(parts(N,k,N))
        for X,Y in zip(L,L[1:]):
            tot+=1;p,q=I(X),I(Y);m=max(len(p),len(q));d=np.array([(p[i] if i<len(p) else 0)-(q[i] if i<len(q) else 0) for i in range(m)],float)
            if not d.any():eqs+=1;eqx=eqx or (X,Y);continue
            xi=max(r.real for r in np.roots(q[::-1]) if abs(r.imag)<1e-9);x=xi*np.linspace(.002,.999,200);v=np.polynomial.polynomial.polyval(x,d)
            j=v.argmin()
            if v[j]<0:
                z=F(float(x[j])).limit_denominator(10**5);D=sum((F(p[i]) if i<len(p) else 0)*z**i for i in range(m))-sum((F(q[i]) if i<len(q) else 0)*z**i for i in range(m))
                if D<0 and positive_on(q,z):
                    bad+=1
                    if bad<=5:print('VIOLATION',X,Y,'at x =',z,'difference',float(D))
print('N up to',sys.argv[1],'adjacent pairs',tot,"strict violations",bad,"equal polynomials",eqs,eqx)
