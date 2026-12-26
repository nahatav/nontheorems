# N2b near its equality graphs: all 1- and 2-edge edits of K_{a x p} (balanced complete multipartite, incl. K_n), up to symmetry by brute force over edits.
import numpy as np, itertools, networkx as nx, sys
def slack(G):
    n=G.number_of_nodes(); m=G.number_of_edges()
    if not nx.is_connected(G): return None
    mu=np.linalg.eigvalsh(nx.laplacian_matrix(G).toarray().astype(float))
    LE=np.abs(mu-2*m/n).sum()
    alpha=max(len(c) for c in nx.find_cliques(nx.complement(G)))
    return LE-2*(n-alpha), alpha
worst=(1e9,None)
for p in range(2,9):
    for a in range(1,9):
        n=a*p
        if n<4 or n>40: continue
        G0=nx.complete_multipartite_graph(*([a]*p))
        E=list(G0.edges()); NE=list(nx.non_edges(G0))
        best=(1e9,None)
        # single edits
        edits=[('del',e) for e in E[:]]+[('add',e) for e in NE]
        seen=set()
        for kind,e in edits:
            G=G0.copy(); (G.remove_edge if kind=='del' else G.add_edge)(*e)
            key=(kind, tuple(sorted(d for _,d in G.degree())))
            if key in seen: continue
            seen.add(key)
            r=slack(G)
            if r and r[0]<best[0]: best=(r[0],(kind,e,r[1]))
        # double edits: deletions sharing a vertex / disjoint, additions, mixed (sample all pairs for small n)
        pool=[('del',e) for e in E]+[('add',e) for e in NE]
        pairs=itertools.combinations(pool,2) if len(pool)<=120 else (tuple(pool[i] for i in np.random.default_rng(n).choice(len(pool),2,replace=False)) for _ in range(3000))
        for (k1,e1),(k2,e2) in pairs:
            G=G0.copy()
            for k,e in ((k1,e1),(k2,e2)):
                if k=='del' and G.has_edge(*e): G.remove_edge(*e)
                elif k=='add': G.add_edge(*e)
            r=slack(G)
            if r and r[0]<best[0]: best=(r[0],((k1,e1),(k2,e2),r[1]))
        print('K_{%dx%d} n=%d  min slack after 1-2 edits %.6f  %s'%(a,p,n,best[0],best[1]),flush=True)
        if best[0]<worst[0]: worst=best
print('overall min',worst)
