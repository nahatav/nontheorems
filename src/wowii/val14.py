"""Independent check of wow14.cpp: every invariant straight from its definition (itertools + networkx).
Usage: python val14.py graphs.g6 wow14_eval_output.txt"""
import sys, itertools, math
import networkx as nx

def sets(V, k): return itertools.combinations(V, k)

def inv(G):
    V = list(G); n = len(V); N = {v: set(G[v]) for v in V}
    def indep(S): return all(not G.has_edge(a, b) for a, b in itertools.combinations(S, 2))
    alpha = max(k for k in range(n + 1) for S in sets(V, k) if indep(S)) if n else 0
    # max leaf spanning tree by enumerating spanning trees (edge subsets of size n-1 that form a tree)
    Ls = 0
    for T in itertools.combinations(G.edges(), n - 1):
        H = nx.Graph(); H.add_nodes_from(V); H.add_edges_from(T)
        if nx.is_tree(H): Ls = max(Ls, sum(1 for v in H if H.degree(v) == 1))
    b = max(k for k in range(1, n + 1) for S in sets(V, k) if nx.is_bipartite(G.subgraph(S)))
    def mind(pred): return min(k for k in range(n + 1) for S in sets(V, k) if pred(set(S)))
    g2 = mind(lambda S: all(len(N[v] & S) >= 2 for v in V if v not in S))
    gt = mind(lambda S: all(len(N[v] & S) >= 1 for v in V))
    idom = mind(lambda S: indep(S) and all(v in S or N[v] & S for v in V))
    mu = lambda S: len(nx.max_weight_matching(G.subgraph(S), maxcardinality=True))
    Gc = nx.complement(G)
    SW = max(min(len(set(Gc[v]) & set(S)) for v in S) for k in range(1, n + 1) for S in sets(V, k))
    dist = dict(nx.all_pairs_shortest_path_length(G))
    ecc = {v: max(dist[v].values()) for v in V}; diam = max(ecc.values()); rad = min(ecc.values())
    G2 = nx.power(G, 2); ecc2 = nx.eccentricity(G2); d2 = max(ecc2.values())
    deg = {v: G.degree(v) for v in V}; ds = sorted(deg.values())
    sigma = ds[1]; dmin, dmax = ds[0], ds[-1]
    maxDE = max(sum(1 for u in V if dist[v][u] % 2 == 0) for v in V)
    loc = {v: (max(k for k in range(len(N[v]) + 1) for S in sets(sorted(N[v]), k) if indep(S))) for v in V}
    cmax = max(Gc.degree(v) for v in V); NS = set().union(*[set(Gc[v]) for v in V if Gc.degree(v) == cmax])
    from fractions import Fraction
    lavg = Fraction(sum(loc.values()), n)
    s111 = math.ceil(1 + len(NS) * (lavg - 1)) - alpha
    T = {sum(1 for a, c in itertools.combinations(N[v], 2) if G.has_edge(a, c)) for v in V}
    Ad = {v for v in V if deg[v] == dmin}; AD = {v for v in V if deg[v] == dmax}; A2 = {v for v in V if deg[v] == 2}
    NA2 = set().union(*[N[v] for v in A2]) if A2 else set()
    NAd = set().union(*[N[v] for v in Ad])
    X = sum(1 for v in V if len(N[v] & NAd) == 1)
    cnt = {}; [cnt.__setitem__(d, cnt.get(d, 0) + 1) for d in deg.values()]
    mode = min(d for d in cnt if cnt[d] == max(cnt.values()))
    WP = max([k for k in range(1, n + 1) if k + ds[k - 1] <= n], default=0)
    Mloc = sum(1 for v in V if loc[v] == min(loc.values()))
    isol = sum(1 for v in Ad if not (N[v] & Ad)); oneMax = sum(1 for v in V if len(N[v] & AD) == 1)
    B = {v for v in V if ecc[v] == diam}; NB = B.union(*[N[v] for v in B])
    comps = nx.number_connected_components(G.subgraph(NB))
    C = {v for v in V if ecc[v] == rad}; eccC = max([min(dist[v][c] for c in C) for v in V if v not in C], default=0)
    s = {
        '111': s111,
        '177': Ls + b - 2 * alpha - sigma,
        '180': Ls + b - 1 - alpha - maxDE,
        '182': Ls + b - max(G2.degree(v) for v in V if ecc2[v] == d2) - diam,
        '183': Ls + b - max(d for _, d in G2.degree()) - 2 * min(ecc2.values()),
        '384b': math.floor(n - len(T) / 2) - g2,
        '392e': mu(V) + mu(NA2) + len(Ad) - g2,
        '392f': mu(V) + mu(NA2) + X - g2,
        '395a': cnt[mode] + mu(set(V) - Ad) + mu(NA2) - g2,
        '399c': 2 * WP + 6 * Mloc - 3 * g2,
        '402': 2 * (isol + oneMax + gt) - g2,
        '434d': SW - comps + 2 - idom,
        '434e': SW - eccC + 2 - idom,
    }
    return s

g6 = [l.strip() for l in open(sys.argv[1]) if l.strip()]
out = [l.split() for l in open(sys.argv[2]) if l.strip()]
bad = 0
for g, row in zip(g6, out):
    G = nx.from_graph6_bytes(g.encode())
    want = inv(G)
    got = {kv.split('=')[0][1:]: int(kv.split('=')[1]) for kv in row if kv.startswith('s') and '=' in kv and kv[1].isdigit()}
    for k, v in want.items():
        if got.get(k) != v:
            bad += 1; print('MISMATCH', g, k, 'cpp', got.get(k), 'py', v)
print(f'checked {len(g6)} graphs, {bad} mismatches')
