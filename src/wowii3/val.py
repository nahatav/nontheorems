"""Compare w.cpp -v (stdin) with separate integer-programming code in src/wow2/inv.py and direct definitions."""
import sys,networkx as nx,itertools as I
sys.path.insert(0,'src/wow2');import inv
bad=k=0
for l in sys.stdin:
    q=l.split();G=nx.from_graph6_bytes(q[0].encode());f=dict(x.split('=') for x in q[1:7]);m=list(map(int,q[7:]));n=len(G);d=dict(G.degree);V=set(G)
    H=inv.crit_union(G);H=H if H else [];gt=inv.gamma_t(G);g2=inv.gamma_2(G);i=inv.idom(G);a2=inv.alpha_2(G)
    e=nx.eccentricity(G);B=[v for v in G if e[v]==max(e.values())];L=dict(nx.all_pairs_shortest_path_length(G));w=[99]*9
    w[0]=2*gt-min(e.values())-max(min(L[v][b] for b in B) for v in G)
    P=[v for v in G if d[v]==1];A2=[v for v in G if d[v]==2];B2=[v for v in G if d[v]<=2];NP=set().union(*(G[v] for v in P)) if P else set()
    C=nx.complement(G);nS=set(A2).union(*(G[v] for v in A2))
    if C.number_of_edges() and min(len(set(C[u])|set(C[v])) for u,v in C.edges)<=1+nx.number_connected_components(G.subgraph(nS)):
        T=[S for r in range(1,n+1) for S in I.combinations(G,r) if set().union(*(G[v] for v in S))==V];TS=set(T);z=[len(S) for S in T if not any(tuple(x for x in S if x!=v) in TS for v in S)];w[1]=min(z)-max(z)
    w[2]=n-len(NP)+inv.gamma(nx.power(G,2))-g2
    big=max((len(c) for c in nx.connected_components(G.subgraph(NP))),default=0)
    if nx.is_bipartite(G):w[3]=len(H)-big-inv.alpha(G.subgraph(A2));w[4]=len(H)-gt
    ep=lambda S:sum(len(set(G[v])&set(S))==1 for v in G if v not in S);iso=nx.number_of_isolates(G.subgraph(B2))
    w[5]=len(H)-(ep(A2)-1)*iso;w[6]=len(H)-(ep(B2)-1)*iso
    A=[v for v in G if d[v]==min(d.values())];NA=set().union(*(G[v] for v in A))
    def pathcover():  # n - max edges of a linear forest, by search over edges
        best=0;E=list(G.edges)
        def go(j,k,dg,uf):
            nonlocal best
            best=max(best,k)
            if j==len(E) or k+min(len(E)-j,n-1-k)<=best:return
            a,b=E[j];x=a
            while uf[x]!=x:x=uf[x]
            y=b
            while uf[y]!=y:y=uf[y]
            if dg[a]<2 and dg[b]<2 and x!=y:
                dg[a]+=1;dg[b]+=1;uf[x]=y;go(j+1,k+1,dg,uf);uf[x]=x;dg[a]-=1;dg[b]-=1
            go(j+1,k,dg,uf)
        go(0,0,[0]*n,list(range(n)));return n-best
    w[7]=inv.alpha(G.subgraph(V-set(A)))+G.subgraph(NA).number_of_edges()*pathcover()-i
    D=inv.ndom(G);w[8]=inv.hh_first_zero(G)*max(k for k,x in enumerate(sorted((x for _,x in C.degree),reverse=True),1) if x+1>=k)+max((x for _,x in G.subgraph(D).degree),default=0)-a2
    k+=1
    if w!=m or sum(1<<v for v in H)!=int(f['H']):bad+=1;print('MISMATCH',q[0],'cpp',m,'py',w,'H',sorted(H),f['H'])
print('checked',k,'mismatches',bad)
