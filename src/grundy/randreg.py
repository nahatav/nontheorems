"""Random r-regular graphs without C4 (subgraph), by edge switching from a random regular graph; how many vertices can be the top vertex of a Grundy (r+1)-colouring? usage: randreg.py r n trials seed"""
import sys,random,networkx as nx,time;sys.path.insert(0,'src/grundy')
from sat import solve
r,n,T,seed=map(int,sys.argv[1:5]);random.seed(seed);t0=time.time();res=[]
def c4(A):return sum((c*(c-1))//2 for a in range(n) for b in range(a) for c in [len(A[a]&A[b])])
while len(res)<T and time.time()-t0<50:
    G=nx.random_regular_graph(r,n,seed=random.randrange(10**9));A=[set(G[v]) for v in range(n)];x=c4(A);E=[tuple(e) for e in G.edges];it=0
    while x and it<60000 and time.time()-t0<50:
        it+=1;i,j=random.sample(range(len(E)),2);(a,b),(c,d)=E[i],E[j]
        if random.random()<.5:c,d=d,c
        if len({a,b,c,d})<4 or c in A[a] or d in A[b]:continue
        S={a,b,c,d};R=[v for v in range(n)]
        loc=lambda:sum((m*(m-1))//2 for u in S for v in R if v!=u and (v not in S or v<u) for m in [len(A[u]&A[v])])+sum((m*(m-1))//2 for u in set().union(*(A[s] for s in S))-S for v in set().union(*(A[s] for s in S))-S if v<u for m in [len(A[u]&A[v]&S)])*0
        old=c4(A) if n<45 else loc();A[a]-={b};A[b]-={a};A[c]-={d};A[d]-={c};A[a]|={c};A[c]|={a};A[b]|={d};A[d]|={b};new=c4(A) if n<45 else c4(A)
        if new<=x or random.random()<.002:x=new;E[i],E[j]=(a,c),(b,d)
        else:A[a]-={c};A[c]-={a};A[b]-={d};A[d]-={b};A[a]|={b};A[b]|={a};A[c]|={d};A[d]|={c}
    if x:continue
    G=nx.Graph((u,v) for u in range(n) for v in A[u]);top=sum(1 for v in G if solve(G,r+1,v,20)[0]);res.append(top)
    if top==0:print('COUNTEREXAMPLE?',nx.to_graph6_bytes(G,header=False))
print('r',r,'n',n,'graphs',len(res),'vertices that can take the top colour:',sorted(res),flush=True)
