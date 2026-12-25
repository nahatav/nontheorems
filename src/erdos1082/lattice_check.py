"""Checks the small case used in problems/erdos-1082.md: every 12-point subset of the triangular lattice determining at
most 5 distances (the unique maximum planar 5-distance set lies in the lattice) has three collinear points.
Lattice point a + b w (w = e^{i pi/3}) has squared norm a^2 + ab + b^2. Points within squared norm R2 of the origin;
for every set D of 5 squared distances from the smallest few, finds all 12-cliques containing the origin of the graph
'squared distance in D' (cliques through the origin suffice up to translation) and tests collinearity exactly (integers)."""
import itertools, networkx as nx
R2 = 16
pts = [(a, b) for a in range(-5, 6) for b in range(-5, 6) if a*a + a*b + b*b <= R2]
def n2(p, q): a, b = p[0]-q[0], p[1]-q[1]; return a*a + a*b + b*b
norms = sorted({n2(p, (0, 0)) for p in pts if p != (0, 0)})[:9]      # 1,3,4,7,9,12,13,16,...
def col(p, q, r): return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0]) == 0   # lattice basis is affine: collinearity preserved
found = gp = 0
for D in itertools.combinations(norms, 5):
    Ds = set(D); V = [p for p in pts if p == (0, 0) or n2(p, (0, 0)) in Ds]
    G = nx.Graph(); G.add_nodes_from(V)
    G.add_edges_from((p, q) for p, q in itertools.combinations(V, 2) if n2(p, q) in Ds)
    for C in nx.find_cliques(G):
        if (0, 0) in C and len(C) >= 12:
            for S in itertools.combinations(C, 12):
                if (0, 0) not in S: continue
                found += 1
                if not any(col(*t) for t in itertools.combinations(S, 3)): gp += 1; print("GENERAL POSITION", D, S)
print(f"squared-distance sets tried: {len(list(itertools.combinations(norms, 5)))}; 12-point 5-distance lattice sets found (with repeats): {found}; in general position: {gp}")
