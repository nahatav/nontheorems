"""Families shaped like the smallest counterexample to Conjecture 22 (arXiv 2607.16382): a cycle C_m, a triangle on one cycle
edge with apex a, and a path of p further vertices hanging from a; also two such pendant paths, or a pendant at a cycle vertex.
Prints graph6 lines with a name, for damage.cpp."""
import networkx as nx
def g6(G): return nx.to_graph6_bytes(nx.convert_node_labels_to_integers(G), header=False).decode().strip()
def base(m, p):
    G = nx.cycle_graph(m); a = m; G.add_edges_from([(0, a), (1, a)])
    prev = a
    for i in range(p): G.add_edge(prev, m + 1 + i); prev = m + 1 + i
    return G
out = []
for m in range(4, 15):
    for p in range(0, 16 - m):
        G = base(m, p)
        if G.number_of_nodes() <= 16: out.append((f"cycle{m}+tri+path{p}", G))
for name, G in out:
    print(g6(G), name)
