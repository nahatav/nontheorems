"""Oboudi, arXiv 1303.3222, Conjecture 1: any two trees T1, T2 of the same order are comparable, where
G >= H iff I(H,x) >= I(G,x) on [xi(G),0], xi = largest real root of the independence polynomial.
If I(T1)-I(T2) takes both signs at rational points of (max(xi1,xi2),0), the pair is incomparable. Usage: trees.py N..."""
import sys,networkx as nx,numpy as np
from fractions import Fraction as F
def mul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):r[i+j]+=x*y
    return r
def add(a,b):n=max(len(a),len(b));return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]
def poly(T):
    def go(v,p):
        i,o=[0,1],[1]
        for w in T[v]:
            if w!=p:a,b=go(w,v);i=mul(i,b);o=mul(o,add(a,b))
        return i,o
    return tuple(add(*go(next(iter(T)),None)))
ev=lambda p,x:sum(c*x**k for k,c in enumerate(p))
def positive_on(p,a):          # exact: p > 0 on [a,0], by Sturm's theorem
    def rem(u,v):
        u=[F(c) for c in u]
        while len(u)>=len(v):
            q=u[-1]/v[-1];d=len(u)-len(v)
            for i,c in enumerate(v):u[i+d]-=q*c
            u.pop()
            while u and u[-1]==0:u.pop()
        return u
    S=[[F(c) for c in p],[F(k*c) for k,c in enumerate(p)][1:]]
    while len(S[-1])>1:
        r=rem(S[-2],S[-1])
        if not r:break
        S.append([-c for c in r])
    ch=lambda x:(lambda s:sum(a*b<0 for a,b in zip(s,s[1:])))([v for v in (ev(q,x) for q in S) if v!=0])
    return ev(p,a)>0 and ch(a)==ch(F(0))
if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        P={}
        for T in nx.nonisomorphic_trees(n):P.setdefault(poly(T),T)
        L=list(P);m=max(map(len,L));A=np.array([list(p)+[0]*(m-len(p)) for p in L],float)
        xi=np.array([max(r.real for r in np.roots(p[::-1]) if abs(r.imag)<1e-9) for p in L]);bad=0;first=None
        t=np.linspace(0.002,0.998,120)
        for i in range(len(L)):
            for j in range(i):
                a=max(xi[i],xi[j]);x=a*t;d=np.polynomial.polynomial.polyval(x,A[i]-A[j])/np.abs(x)**3
                if d.max()>1e-9 and d.min()<-1e-9:
                    bad+=1
                    if first is None or bad<=0:
                        first=(i,j,F(float(x[d.argmax()])).limit_denominator(10**4),F(float(x[d.argmin()])).limit_denominator(10**4))
        print(f'n={n}: {len(L)} distinct polynomials, incomparable pairs {bad}',flush=True)
        if first:
            i,j,x,y=first;p,q=L[i],L[j];D=lambda z:ev(p,z)-ev(q,z)
            lo=min(x,y);ok=positive_on(p,lo) and positive_on(q,lo) and D(x)*D(y)<0
            print('  exact:',ok,'| T1',sorted(P[p].edges),p,'| T2',sorted(P[q].edges),q,'| x',x,'D',D(x),'| y',y,'D',D(y));break
