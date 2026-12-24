"""arXiv 2404.17428 Conj. 17 / Cor. 18: for a connected graph with spanning tree T, the number of intersecting pairs of fundamental cycles is >= (n-1)C(q,2)+qr, 2nu=q(n-1)+r.
Tests the bound, the middle quantity sum_e C(a_e,2) (a_e = cycles whose tree path has e as an END edge), and that no two cycles share both end edges."""
import random,itertools as I,sys
from math import comb
random.seed(5);eq=tests=0
for _ in range(int(sys.argv[1])):
    n=random.randint(4,14);par=[None]+[random.randrange(max(0,i-random.choice((1,2,20))),i) for i in range(1,n)]
    def up(v):
        r=[]
        while v:r.append(v);v=par[v]
        return r                       # tree edge = its lower endpoint
    C=[(x,y) for x,y in I.combinations(range(n),2) if par[y]!=x];F=random.sample(C,random.randint(0,len(C)));P=[];E=[]
    for x,y in F:
        a,b=up(x),up(y);p=set(a)^set(b);P.append(p)
        ends=[next(e for e in p if v in(e,par[e])) for v in(x,y)];assert len(set(ends))==2;E.append(frozenset(ends))
    assert len(set(E))==len(E)
    p=sum(1 for a,b in I.combinations(P,2) if a&b);cnt=[sum(e in s for s in E) for e in range(1,n)];mid=sum(comb(c,2) for c in cnt);q,r=divmod(2*len(F),n-1);low=(n-1)*comb(q,2)+q*r
    assert p>=mid>=low;tests+=1;eq+=p==low
print('trees with random extra edges:',tests,' all satisfy pairs >= sum C(a_e,2) >= bound; equality in',eq)
