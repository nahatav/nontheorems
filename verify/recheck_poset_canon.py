"""Second independent check of arXiv 1806.01821 Conj. 5.2 (written 25 Dec 2026): own canonical form, no nauty.
usage: python verify/recheck_poset_canon.py [--minimal]   (--minimal also scans every graph on <= 7 vertices, a few minutes)"""
# Fresh check of arXiv 1806.01821 Conj. 5.2 (unimodal intervals [K1, G]) without nauty or networkx isomorphism:
# own canonical form (lexicographically least adjacency string over all labelings respecting sorted degrees).
import itertools, sys
import networkx as nx   # used only for the graph atlas (all graphs on <= 7 vertices) and graph6 parsing
def canon(n, E):
    adj = [[0]*n for _ in range(n)]
    for a, b in E: adj[a][b] = adj[b][a] = 1
    deg = [sum(r) for r in adj]
    classes = {}
    for v in range(n): classes.setdefault(deg[v], []).append(v)
    keys = sorted(classes)
    best = None
    for parts in itertools.product(*(itertools.permutations(classes[k]) for k in keys)):
        order = [v for p in parts for v in p]
        s = tuple(adj[order[i]][order[j]] for i in range(n) for j in range(i+1, n))
        if best is None or s < best: best = s
    return (n, tuple(deg[v] for v in sorted(range(n), key=lambda v: deg[v])), best)
def connected(S, adj):
    S = list(S); seen = {S[0]}; st = [S[0]]
    while st:
        u = st.pop()
        for w in S:
            if w not in seen and adj[u][w]: seen.add(w); st.append(w)
    return len(seen) == len(S)
def ranks(G, conn):
    n = G.number_of_nodes(); V = list(G.nodes()); idx = {v: i for i, v in enumerate(V)}
    adj = [[0]*n for _ in range(n)]
    for a, b in G.edges(): adj[idx[a]][idx[b]] = adj[idx[b]][idx[a]] = 1
    out = []
    for k in range(1, n+1):
        seen = set()
        for S in itertools.combinations(range(n), k):
            if conn and not connected(S, adj): continue
            loc = {v: i for i, v in enumerate(S)}
            seen.add(canon(k, [(loc[a], loc[b]) for a, b in itertools.combinations(S, 2) if adj[a][b]]))
        out.append(len(seen))
    return out
def unimodal(r):
    i = r.index(max(r)); return all(r[j] <= r[j+1] for j in range(i)) and all(r[j] >= r[j+1] for j in range(i, len(r)-1))
for s, conn in (("FEhf?", True), ("G?zVf_", False)):
    G = nx.from_graph6_bytes(s.encode()); r = ranks(G, conn); print(s, "connected" if conn else "all", r, "unimodal:", unimodal(r))
if "--minimal" not in sys.argv: sys.exit(0)
# smallest orders: all connected graphs on <= 6 vertices (connected case), all graphs on <= 7 vertices (all-graphs case)
bad = {"connected": [], "all": []}
for G in nx.graph_atlas_g()[1:]:
    n = G.number_of_nodes()
    if n <= 7 and nx.is_connected(G) and n <= 6 and not unimodal(ranks(G, True)): bad["connected"].append(nx.to_graph6_bytes(G, header=False).strip())
    if n <= 7 and not unimodal(ranks(G, False)): bad["all"].append(nx.to_graph6_bytes(G, header=False).strip())
print("non-unimodal, connected graphs with <= 6 vertices:", bad["connected"])
print("non-unimodal, all graphs with <= 7 vertices:", bad["all"])
