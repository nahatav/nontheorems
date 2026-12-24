"""Independent brute-force check (networkx, straight from definitions) of the C++ invariants."""
import sys, itertools as I, networkx as nx
def subs(G):
    V=list(G)
    for k in range(len(V),0,-1):
        for S in I.combinations(V,k): yield k,G.subgraph(S)
def first(G,t): return next(k for k,H in subs(G) if t(H))
def cover(G):
    E=list(G.edges); n=len(G)
    for k in range(min(n-1,len(E)),-1,-1):
        for S in I.combinations(E,k):
            H=nx.Graph(S)
            if not S or (max(d for _,d in H.degree)<=2 and nx.is_forest(H)): return n-k
bad=N=0
mode=sys.argv[1]
for line in sys.stdin:
    p=line.split(); G=nx.from_graph6_bytes(p[0].encode()); n=len(G); N+=1
    sp=dict(nx.all_pairs_shortest_path_length(G)); rad=min(max(d.values()) for d in sp.values())
    if mode=='w133':
        path=first(G,lambda H: nx.is_connected(H) and H.number_of_edges()==len(H)-1 and max(d for _,d in H.degree)<=2)
        l=sum(max(len(S) for k in range(G.degree(v)+1) for S in I.combinations(G[v],k) if G.subgraph(S).number_of_edges()==0) for v in G)
        want=[path,rad,l]
    else:
        pcn=cover(G); ev=max(sum(1 for x in d.values() if x%2==0) for d in sp.values())
        want=[int(pcn==1),pcn,first(G,nx.is_forest),first(G,nx.is_bipartite),first(G,nx.is_tree),nx.node_connectivity(G),rad,ev,sorted(d for _,d in G.degree)[1]]
    if want!=list(map(int,p[1:])): bad+=1; print('MISMATCH',p,want)
print('checked',N,'mismatches',bad); sys.exit(bad>0)
