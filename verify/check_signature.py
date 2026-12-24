"""Independent checks for problems/signature-cycles.md (Ma-Yang-Li: -c3(G) <= p(G)-n(G) <= c5(G)).  Exact rational arithmetic, no shared code with src/signature.
1. The conjecture itself, and the stronger bound  -t3 <= p-n <= t1  (t_i = fewest vertices meeting every cycle of length i mod 4), on random graphs.
2. The K4 step: eliminating x,y from K4 minus uv leaves a form on u,v with both diagonal entries and the uv entry negative.
3. The two bipartite steps (u,v on opposite sides / same side): the sign of the reduced uv term is always the sign of some u-v path."""
import random,itertools
from fractions import Fraction as F
random.seed(5)
def inertia(a):
    a=[r[:] for r in a];p=q=0;idx=list(range(len(a)))
    while idx:
        i=next((i for i in idx if a[i][i]!=0),None)
        if i is None:
            ij=next(((i,j) for i in idx for j in idx if i<j and a[i][j]!=0),None)
            if ij is None:break
            i,j=ij
            for k in idx:a[i][k]+=a[j][k]
            for k in idx:a[k][i]+=a[k][j]
        d=a[i][i];p+=d>0;q+=d<0;idx.remove(i)
        for g in idx:
            if a[g][i]!=0:
                f=a[g][i]/d
                for h in idx:a[g][h]-=f*a[i][h]
    return p,q
def cycles(n,adj):
    out=[]
    def go(s,v,path):
        for w in adj[v]:
            if w==s and len(path)>2 and path[1]<path[-1]:out.append(tuple(path))
            elif w>s and w not in path:go(s,w,path+[w])
    for s in range(n):go(s,s,[s])
    return out
def hit(n,cs):
    cs=[set(c) for c in cs]
    for k in range(n+1):
        for S in itertools.combinations(range(n),k):
            if all(c&set(S) for c in cs):return k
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
tight=[0,0];N=0
for _ in range(1500):
    n=random.randint(4,9);pr=random.choice([.25,.35,.45,.6]);adj=[[] for _ in range(n)];A=[[F(0)]*n for _ in range(n)]
    for i in range(n):
        for j in range(i):
            if random.random()<pr:adj[i].append(j);adj[j].append(i);A[i][j]=A[j][i]=F(1)
    p,q=inertia(A);cs=cycles(n,adj);c1=[c for c in cs if len(c)%4==1];c3=[c for c in cs if len(c)%4==3];t1,t3=hit(n,c1),hit(n,c3)
    assert -len(c3)<=-t3<=p-q<=t1<=len(c1),(n,adj);N+=1;tight[0]+=p-q==t1;tight[1]+=p-q==-t3
print("random graphs:",N,"bounds hold; equality with t1:",tight[0],"with -t3:",tight[1])
for _ in range(500):
    a,p1,p2,q1,q2=[F(random.randint(1,30),random.randint(1,30)) for _ in range(5)]
    R=[[-2*p1*p2/a,-(p1*q2+p2*q1)/a],[-(p1*q2+p2*q1)/a,-2*q1*q2/a]]
    M=[[0,a,p1,q1],[a,0,p2,q2],[p1,p2,0,0],[q1,q2,0,0]];M=[[F(x) for x in r] for r in M];assert det(M)==det(R)*(-a*a) and max(max(r) for r in R)<0
print("K4 step ok")
def paths(adj,w,u,v):
    out=set()
    def go(x,seen,l):
        if x==v:out.add(l%4);return
        for y in adj[x]:
            if y not in seen:go(y,seen|{y},l+(1 if w[x][y]>0 else 3))
    go(u,{u},0);return out
opp=same=drop=0
while opp<400 or same<400 or drop<100:
    kind=random.choice(['opp','same']);k=random.randint(1,3);X=list(range(k));Y=list(range(k,2*k+(kind=='same' and random.random()<.7)));n=k+len(Y);u,v=n,n+1
    side=[0]*k+[1]*len(Y)+[0,1 if kind=='opp' else 0];w=[[F(0)]*(n+2) for _ in range(n+2)];adj=[[] for _ in range(n+2)]
    for i in range(n+2):
        for j in range(i):
            if side[i]!=side[j] and {i,j}!={u,v} and random.random()<.7:w[i][j]=w[j][i]=F(random.choice([-1,1])*random.randint(1,9));adj[i].append(j);adj[j].append(i)
    I=[r[:n] for r in w[:n]];T=paths(adj,w,u,v)
    if kind=='opp':
        d=det(I)
        if d==0:continue
        # Schur complement entry uv = det of the bordered matrix / det I
        r=det([I[i]+[w[i][v]] for i in range(n)]+[w[u][:n]+[F(0)]])/d
        assert r==0 or (1 if r>0 else 3) in T;assert inertia(I)==(k,k);opp+=1
    elif len(Y)==k:
        if det(I)==0:continue
        for s,t in((u,u),(u,v),(v,v)):assert det([I[i]+[w[i][t]] for i in range(n)]+[w[s][:n]+[F(0)]])==0
        drop+=1
    else:
        # kernel z of I is one-dimensional when the k rows of X are independent; it forces  D_u u + D_v v = 0
        z=[(-1)**j*det([[w[x][y] for y in Y if y!=Y[j]] for x in X]) for j in range(k+1)]
        bu=sum(w[u][Y[j]]*z[j] for j in range(k+1));bv=sum(w[v][Y[j]]*z[j] for j in range(k+1))
        if bu==0 or bv==0:continue
        c=-bu/bv   # v = c u ;  c<0 must come from a path of type 2, c>0 from a path of type 0
        assert (2 if c<0 else 0) in T;same+=1
print("bipartite steps ok:",opp,same,drop)
