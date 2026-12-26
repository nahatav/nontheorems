"""Regular Z_k-covers of small symmetric cubic graphs (and of the known exceptions), as graph6 lines.
Voltages on the cotree arcs of a BFS spanning tree, all assignments when there are at most `cap`, else a random
sample of `cap`.  Connected lifts only.  Vertex-transitivity is filtered afterwards with nauty-pickg -t.
Usage: covers.py kmax cap > raw.g6"""
import sys, random, itertools, networkx as nx
random.seed(7)
kmax, cap = int(sys.argv[1]), int(sys.argv[2])
B = {}
B['K4'] = nx.complete_graph(4); B['K33'] = nx.complete_bipartite_graph(3, 3)
B['cube'] = nx.hypercube_graph(3); B['petersen'] = nx.petersen_graph(); B['heawood'] = nx.heawood_graph()
B['moebius_kantor'] = nx.LCF_graph(16, [5, -5], 8); B['pappus'] = nx.pappus_graph()
B['dodecahedron'] = nx.dodecahedral_graph(); B['desargues'] = nx.desargues_graph()
def coxeter():
    # Coxeter graph: 28 vertices, Kneser-like construction from the Fano plane complement
    import itertools as it
    lines = [(0,1,3),(1,2,4),(2,3,5),(3,4,6),(4,5,0),(5,6,1),(6,0,2)]
    pts = [frozenset(t) for t in it.combinations(range(7), 3) if t not in [tuple(sorted(l)) for l in lines]]
    pts = [p for p in pts if tuple(sorted(p)) not in [tuple(sorted(l)) for l in lines]]
    G = nx.Graph(); G.add_nodes_from(range(len(pts)))
    for i, j in it.combinations(range(len(pts)), 2):
        if not (pts[i] & pts[j]): G.add_edge(i, j)
    return G
B['coxeter'] = coxeter()
def trunc(G):
    H = nx.Graph()
    for u, v in G.edges(): H.add_edge((u, v), (v, u))
    for u in G:
        nb = list(G[u])
        for a, b in itertools.combinations(nb, 2): H.add_edge((u, a), (u, b))
    return nx.convert_node_labels_to_integers(H)
B['T(petersen)'] = trunc(nx.petersen_graph())
for name, G in B.items():
    G = nx.convert_node_labels_to_integers(G)
    assert all(d == 3 for _, d in G.degree()), name
    T = nx.bfs_tree(G, 0).to_undirected(); co = [e for e in G.edges() if not T.has_edge(*e)]
    for k in range(2, kmax + 1):
        tot = k ** len(co)
        if tot <= cap: it_ = itertools.product(range(k), repeat=len(co))
        else: it_ = (tuple(random.randrange(k) for _ in co) for _ in range(cap))
        cnt = 0
        for vol in it_:
            if not any(vol): continue
            L = nx.Graph()
            for u, v in T.edges():
                for i in range(k): L.add_edge((u, i), (v, i))
            for (u, v), a in zip(co, vol):
                for i in range(k): L.add_edge((u, i), (v, (i + a) % k))
            if L.number_of_edges() != 3 * G.number_of_nodes() * k // 2 or not nx.is_connected(L): continue
            L = nx.convert_node_labels_to_integers(L)
            print(nx.to_graph6_bytes(L, header=False).decode().strip()); cnt += 1
        print(name, k, 'cotree', len(co), 'lifts', cnt, file=sys.stderr)
