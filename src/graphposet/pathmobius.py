"""Moebius function mu(1^n_p, G) in the poset of graphs under induced containment, for G a disjoint union of paths
(arXiv 1806.01821, Table 1 and Conjecture 4.16). A graph of disjoint paths is a sorted tuple of path orders.
P_a contains the disjoint paths b_1..b_k as an induced subgraph iff sum(b) + k - 1 <= a.
usage: python pathmobius.py   (reproduces Table 1, then tests Conjecture 4.16)"""
import sys
from functools import lru_cache
from math import comb
@lru_cache(None)
def opts(a):                       # all graphs of disjoint paths induced in P_a (as sorted tuples), including empty
    out={()}
    def rec(rem,cur,mx):
        for b in range(1,min(rem,mx)+1):
            t=cur+(b,);out.add(tuple(sorted(t,reverse=True)))
            if rem-b-1>0:rec(rem-b-1,t,b)
    rec(a,(),a);return frozenset(out)
@lru_cache(None)
def down(F):                       # all induced subgraphs of F, as sorted tuples
    S={()}
    for a in F:S={tuple(sorted(s+o,reverse=True)) for s in S for o in opts(a)}
    return frozenset(S)
alpha=lambda F:sum((a+1)//2 for a in F)
def mobius(n,G):
    G=tuple(sorted(G,reverse=True));I=[F for F in down(G) if alpha(F)>=n];I.sort(key=lambda F:(sum(F),F))
    mu={};b=(1,)*n
    for F in I:
        if F==b:mu[F]=1;continue
        mu[F]=-sum(mu[X] for X in down(F) if X!=F and X in mu)
    return mu[G],len(I)
if __name__=='__main__':
    print('Table 1, mu(1^n, x^n):')
    for n in range(1,8):
        print(n,[mobius(n,(x,)*n)[0] for x in range(1,11-n)])
    T=lambda n,k:comb(n+k,n)*comb(n,k)//(k+1)
    N=int(sys.argv[1]) if len(sys.argv)>1 else 5
    for n in range(1,N+1):
        for x in range(n+1):
            y=n-x;m,sz=mobius(n,(5,)*x+(4,)*y);exp=(-1)**y*T(n,x)
            print(f'n={n} x={x} y={y} mu={m} conjectured={exp} {"OK" if m==exp else "*** DIFFERENT ***"} (interval size {sz})',flush=True)
