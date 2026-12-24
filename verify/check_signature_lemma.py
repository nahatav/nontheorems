"""Machine checks of single steps in the proof in problems/signature-cycles.md.  Own cycle enumeration, exact arithmetic, nothing shared with src/signature.
Argument: a file of graph6 lines of good graphs (from src/signature/goodext.cpp) for part C."""
import sys,itertools,random
from fractions import Fraction as F
from math import comb
random.seed(8)
# A. Lemma 3: triples with three odd arcs in an odd cycle of length L number L(L^2-1)/24; half of all triples only for L=5; the matchings for L=5 all give Petersen
def odd3(L,t):
    a,b,c=sorted(t);return (b-a)%2==1 and (c-b)%2==1 and (L-c+a)%2==1
for L in range(3,60,2):
    N=sum(odd3(L,t) for t in itertools.combinations(range(L),3));assert N==L*(L*L-1)//24;assert (2*N==comb(L,3))==(L==5)
good=[s for s in itertools.permutations(range(5)) if all(odd3(5,t)!=odd3(5,[s[i] for i in t]) for t in itertools.combinations(range(5),3))]
assert good and all((s[i]-s[(i+1)%5])%5 in(2,3) for s in good for i in range(5));print("A ok, matchings:",len(good))
def cyc(n,adj):
    out=[]
    def go(s,v,p):
        for w in adj[v]:
            if w==s and len(p)>2 and p[1]<p[-1]:out.append(tuple(p))
            elif w>s and w not in p:go(s,w,p+[w])
    for s in range(n):go(s,s,[s])
    return out
# B. the walk/path expansion used for the reduced uv entry, for arbitrary symmetric matrices:  -b_u B^-1 b_v = sum_P (-1)^t w(P) det(B-P)/det(B), t = inner vertices of P
def det(a):
    a=[r[:] for r in a];n=len(a);d=F(1)
    for i in range(n):
        j=next((j for j in range(i,n) if a[j][i]!=0),None)
        if j is None:return F(0)
        if j!=i:a[i],a[j]=a[j],a[i];d=-d
        d*=a[i][i]
        for k in range(i+1,n):
            f=a[k][i]/a[i][i]
            for l in range(i,n):a[k][l]-=f*a[i][l]
    return d
done=0
while done<150:
    k=random.randint(1,5);n=k+2;w=[[F(0)]*n for _ in range(n)]
    for i in range(n):
        for j in range(i):
            if random.random()<.7 and (i,j)!=(k+1,k):w[i][j]=w[j][i]=F(random.randint(-5,5))
    Bm=[r[:k] for r in w[:k]];d=det(Bm)
    if d==0:continue
    lhs=det([Bm[i]+[w[i][k+1]] for i in range(k)]+[w[k][:k]+[F(0)]])/d;s=F(0)
    for t in range(1,k+1):
        for P in itertools.permutations(range(k),t):
            pr=w[k][P[0]]*w[P[-1]][k+1]
            for a,b in zip(P,P[1:]):pr*=w[a][b]
            if pr:R=[i for i in range(k) if i not in P];s+=(-1)**t*pr*det([[w[i][j] for j in R] for i in R])/d
    assert lhs==s;done+=1
print("B ok",done)
# C. Lemmas 1-3 are about 3-connected graphs only, so test the pieces that need no connectivity: in every good graph the theta rule holds; signs exist and are unique
def signs(n,E,cs):
    idx={e:i for i,e in enumerate(E)};rows=[]
    for c in cs:
        if len(c)%2:
            v=0
            for a,b in zip(c,c[1:]+c[:1]):v^=1<<idx[(min(a,b),max(a,b))]
            rows.append((v,((len(c)-3)//2)%2))
    piv={}
    for v,r in rows:
        while v:
            b=v.bit_length()-1
            if b not in piv:piv[b]=(v,r);break
            v^=piv[b][0];r^=piv[b][1]
        else:
            if r:return None
    return len(piv)
if len(sys.argv)>1:
    c=0
    for s in open(sys.argv[1]):
        s=s.strip();n=ord(s[0])-63;bits=[(ord(ch)-63)>>(5-i)&1 for ch in s[1:] for i in range(6)];E=[];k=0
        for j in range(1,n):
            for i in range(j):
                if bits[k]:E.append((i,j))
                k+=1
        adj=[[] for _ in range(n)]
        for a,b in E:adj[a].append(b);adj[b].append(a)
        cs=cyc(n,adj);assert signs(n,E,cs)==len(E)-n+1;c+=1
    print("C ok: signs exist and are unique up to switching for",c,"graphs")
# D. Petersen: with all edges negative every odd cycle has type 3; between adjacent vertices there are odd paths of types 1 and 3 avoiding the edge; a perfect matching avoids both ends
V=list(itertools.combinations(range(5),2));adj=[[j for j in range(10) if not set(V[i])&set(V[j])] for i in range(10)]
assert all((-len(c))%4!=1 for c in cyc(10,adj))
for u in range(10):
    for v in adj[u]:
        L=set()
        def go(x,seen):
            for y in adj[x]:
                if y==v and x!=u:L.add(len(seen))
                elif y!=v and y not in seen:go(y,seen|{y})
        go(u,{u});assert {(-l)%4 for l in L if l%2}=={1,3}
        def pm(R):return not R or any(pm(R-{min(R),y}) for y in adj[min(R)] if y in R)
        assert pm(frozenset(range(10))-{u,v})
print("D ok, path lengths",sorted(L))
