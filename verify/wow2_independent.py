"""Second, independent check of the WOWII counterexamples: plain Python, no solver, no networkx, no shared code.
Graphs are rebuilt here from their descriptions; sets are bitmasks; bounds are proved by exhaustive search."""
from itertools import combinations as C
from functools import lru_cache
from fractions import Fraction as F
def graph(E):
    V=[];[V.append(x) for e in E for x in e if x not in V];ix={v:i for i,v in enumerate(V)};A=[0]*len(V)
    for a,b in E:a,b=ix[a],ix[b];assert a!=b;A[a]|=1<<b;A[b]|=1<<a
    return V,A
pc=lambda x:bin(x).count('1')
def bits(x):
    while x:l=x&-x;yield l.bit_length()-1;x^=l
def bfs(A,s):
    d={s:0};q=[s]
    for u in q:
        for w in bits(A[u]):
            if w not in d:d[w]=d[u]+1;q.append(w)
    return d
def conn(A):return len(bfs(A,0))==len(A)
def exists(A,k,ok):  # some k-subset satisfying ok(mask)?
    return any(ok(sum(1<<i for i in c)) for c in C(range(len(A)),k))
def alpha(A,M):
    @lru_cache(None)
    def f(m):
        if not m:return 0
        v=max(bits(m),key=lambda x:pc(A[x]&m));
        if not A[v]&m:return pc(m)
        return max(f(m&~(1<<v)),1+f(m&~(1<<v)&~A[v]))
    return f(M)
def match(A,M):
    @lru_cache(None)
    def f(m):
        if not m:return 0
        v=min(bits(m),key=lambda x:pc(A[x]&m));r=m&~(1<<v);return max([f(r)]+[1+f(r&~(1<<w)) for w in bits(A[v]&r)])
    return f(M)
def td_greater(A,k):  # True iff no total dominating set of size <=k (branch on an undominated vertex)
    n=len(A);full=(1<<n)-1
    def go(dom,left,ban):
        und=full&~dom
        if not und:return True
        if not left or max(pc(a) for a in A)*left<pc(und):return False
        v=min(bits(und),key=lambda x:pc(A[x]&~ban));b=ban
        for w in bits(A[v]&~ban):
            if go(dom|A[w],left-1,b):return True
            b|=1<<w
        return False
    return not go(0,k,0)
twodom=lambda A:lambda m:all(m>>v&1 or pc(A[v]&m)>=2 for v in range(len(A)))
def inddom(A):return lambda m:all((m>>v&1)!=(A[v]&m!=0) for v in range(len(A)))
def clique(A,M):
    return 0 if not M else max(1+clique(A,M&A[v]&~((1<<v+1)-1)) for v in bits(M))
def corona(H,h):return H+[(i,('s',i)) for i in range(h)]+[(('s',i),('l',i)) for i in range(h)]
out=[]
def rep(name,A,ok,msg):assert conn(A);print(('CONFIRMED ' if ok else 'FAILED    ')+name+f' n={len(A)}: '+msg)
# 267
E=[(i,i+1) for i in range(5)]+[e for j in range(14) for e in ((5,('x',j)),(('x',j),('y',j)),(('y',j),'g'))];V,A=graph(E);n=len(A)
deg=[pc(a) for a in A];L=[v for v in range(n) if deg[v]==min(deg)];d=bfs(A,L[0]);av=F(sum(d.values()),n-1)
D=sum(1<<V.index(x) for x in (1,2,4,5,'g',('y',0)));tds=all(A[v]&D for v in range(n))
c3=any(A[u]&A[v] for u in range(n) for v in bits(A[u]));c4=any(pc(A[u]&A[v])>1 for u,v in C(range(n),2))
rep('267',A,len(L)==1 and tds and not c3 and not c4 and av>6,f'girth>=5, unique min-degree vertex, average distance {av} > 6 >= gamma_t')
# 281
E=[e for i in range(3) for j in range(2) for e in ((('c',i),('s',i,j)),(('s',i,j),('l',i,j)))]+[(('c',1),('s',0,0)),(('c',2),('s',0,0))]
for t in 'ab':E+=[((t,0),(t,1)),((t,1),(t,2)),((t,0),(t,2)),(('c',0),(t,0))]
V,A=graph(E);n=len(A);full=(1<<n)-1;lam=[clique(A,full&~A[v]&~(1<<v)) for v in range(n)];m=match(A,full);fr=lam.count(min(lam))
rep('281',A,td_greater(A,fr+m),f'gamma_t > {fr+m} = freq {fr} + mu {m}')
# 287
h=14;V,A=graph(corona([(0,i) for i in range(1,h)],h));n=len(A);d=sorted((pc(a) for a in A),reverse=True);k=0
while 0 not in d:x=d.pop(0);d=sorted([y-1 for y in d[:x]]+d[x:],reverse=True);k+=1
rep('287',A,2*h>k+n//2,f'gamma_t >= {2*h} (each pendant P2 needs its own 2) > k {k} + floor(n/2) {n//2} >= k + mu(complement)')
# 308
V,A=graph(corona([(i,j) for i,j in C(range(5),2) if (i,j)!=(0,1)],5));n=len(A)
co=max(pc(A[u]&A[v]) for u,v in C(range(n),2) if not A[u]>>v&1);nb=min(pc(A[u]|A[v]) for u,v in C(range(n),2) if not A[u]>>v&1);a=alpha(A,(1<<n)-1)
rep('308',A,td_greater(A,9) and 10>F(a+n-co,2),f'gamma_t >= 10 > (alpha {a} + {n-co})/2, with maxine <= alpha')
# 399b
E=list(C(range(8),2))+[('l1',x) for x in (1,2,3)]+[('l2',x) for x in (1,4,5)]+[('l3',x) for x in (2,6,7)]+[('l4',0)];V,A=graph(E);n=len(A)
d=sorted(pc(a) for a in A);wp=max(k for k in range(1,n+1) if k+d[k-1]<=n);a=alpha(A,sum(1<<v for v in range(n) if pc(A[v])>=3));b=wp+3//a
rep('399b',A,not any(exists(A,k,twodom(A)) for k in range(b+1)),f'gamma_2 > {b} = WP {wp} + floor(3/{a})')
# 422c
F7=[{i%7,(i+1)%7,(i+3)%7} for i in range(7)];K=[[(c,i,r) for i in range(7) for r in (0,1)] for c in 'KL']
E=[(i,(i+1)%7) for i in range(7)]+[e for X in K for e in C(X,2)]+[(a,b) for X in K for a in X for b in range(7) if b not in F7[a[1]]]
V,A=graph(E);n=len(A);lo=sum(1<<v for v in range(n) if 2*pc(A[v])<=n);hi=((1<<n)-1)&~lo;a=alpha(A,lo);D=max(pc(A[v]&hi) for v in bits(hi));b=a+2*(D//3)
rep('422c',A,not any(exists(A,k,inddom(A)) for k in range(b+1)),f'i(G) > {b} = alpha {a} + 2*floor({D}/3)')
# 425d, 425e : K_{5,5,5} plus one pendant vertex
P=[[(p,i) for i in range(5)] for p in range(3)];E=[(a,b) for X,Y in C(P,2) for a in X for b in Y]+[((0,0),'w')];V,A=graph(E);n=len(A)
T=[sum(pc(A[v]&A[u]) for u in bits(A[v]))//2 for v in range(n)];tm=T.count(min(T));K4=clique(A,(1<<n)-1)>=4
s=V.index((0,0));keep=[v for v in range(n) if v!=s];g=next(k for k in range(1,n) if any(all((sum(1<<x for x in c)>>v&1) or A[v]&sum(1<<x for x in c) for v in keep) for c in C(keep,k)))
nd=[v for v in range(n) if any((A[u]|1<<u)&~(A[v]|1<<v)==0 for u in bits(A[v]))];ed=sum(1 for u,v in C(nd,2) if A[u]>>v&1)
i5=not any(exists(A,k,inddom(A)) for k in range(5))
rep('425d',A,i5 and not K4 and tm+g<5,f'i(G) >= 5 > {tm}+0+{g}');rep('425e',A,i5 and 4*tm+ed<5,f'i(G) >= 5 > 4*{tm}+{ed}')
