"""Multiplicative Merino-Welsh inequality A D >= B^2 on 8-vertex multigraphs outside both Chen's theorem (arXiv
2612.32558: minimum degree >= 3, or at most two vertices of degree 2) and the 4-extra-edge cap of mw.c: every connected
bridgeless multigraph, up to isomorphism, whose simple graph is unicyclic, with 5 or 6 extra parallel edges and at
least three vertices of degree 2 (counted with multiplicity). A and D by brute force over all orientations with
bitmasks, B by an exact matrix-tree determinant.

usage: nauty-geng -cq 8 8:8 > uni8.g6 && python unicyclic8.py uni8.g6   (89 unicyclic graphs; about 6 minutes)"""
import itertools, sys, networkx as nx
from fractions import Fraction
from collections import Counter, defaultdict
N=8
def det(M):
    M=[[Fraction(x) for x in r] for r in M]; n=len(M); d=Fraction(1)
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]!=0),None)
        if p is None: return Fraction(0)
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for r in range(c+1,n):
            f=M[r][c]/M[c][c]
            for k in range(c,n): M[r][k]-=f*M[c][k]
    return d
def reach(adj,s):
    seen=1<<s; fr=seen
    while fr:
        nf=0
        for v in range(N):
            if fr>>v&1: nf|=adj[v]
        fr=nf&~seen; seen|=nf
    return seen
def AD(edges):
    m=len(edges); A=D=0; full=(1<<N)-1
    for bits in range(1<<m):
        out=[0]*N; inn=[0]*N
        for k,(u,v) in enumerate(edges):
            if bits>>k&1: out[u]|=1<<v; inn[v]|=1<<u
            else: out[v]|=1<<u; inn[u]|=1<<v
        if reach(out,0)==full and reach(inn,0)==full: D+=1
        # acyclic: no vertex pair with both directions, and peel sources
        rem=full; ok=True
        while rem:
            src=[v for v in range(N) if rem>>v&1 and not (inn[v]&rem)]
            if not src: ok=False; break
            for v in src: rem&=~(1<<v)
        if ok: A+=1
    return A,D
reps=defaultdict(list); labelled=0
for line in open(sys.argv[1]):
    g=nx.from_graph6_bytes(line.strip().encode()); E=list(g.edges()); cyc=set(map(frozenset,nx.find_cycle(g)))
    for mult in itertools.product(range(1,8),repeat=len(E)):
        extra=sum(mult)-len(E)
        if extra not in (5,6): continue
        if any(mult[i]==1 and frozenset(E[i]) not in cyc for i in range(len(E))): continue
        deg=Counter()
        for (u,v),j in zip(E,mult): deg[u]+=j; deg[v]+=j
        if sum(1 for x in range(N) if deg[x]==2)<3: continue
        labelled+=1
        H=nx.Graph(); H.add_nodes_from(range(N)); H.add_weighted_edges_from([(u,v,j) for (u,v),j in zip(E,mult)])
        h=nx.weisfeiler_lehman_graph_hash(H,edge_attr='weight')
        if not any(nx.is_isomorphic(H,K,edge_match=lambda a,b:a['weight']==b['weight']) for K,_ in reps[h]):
            reps[h].append((H,(line.strip(),mult)))
classes=[x for b in reps.values() for x in b]
byextra=Counter(sum(d['weight'] for _,_,d in H.edges(data=True))-N for H,_ in classes)
print('labelled',labelled,'classes',len(classes),'by extra edges',dict(byextra),flush=True)
best=None; viol=0
for H,(g6,mult) in classes:
    edges=[(u,v) for u,v,d in H.edges(data=True) for _ in range(d['weight'])]
    A,D=AD(edges)
    L=[[0]*N for _ in range(N)]
    for u,v in edges: L[u][u]+=1; L[v][v]+=1; L[u][v]-=1; L[v][u]-=1
    B=int(det([r[1:] for r in L[1:]]))
    r=Fraction(A*D,B*B); viol+=r<1
    if best is None or r<best[0]: best=(r,A,D,B,sorted((u,v,d['weight']) for u,v,d in H.edges(data=True)))
print('violations',viol,'least ratio',best)
