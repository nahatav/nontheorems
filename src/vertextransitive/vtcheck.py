"""Vertex-transitivity check: for each vertex v, relabel v -> 0 and print graph6; then nauty-labelg -f0 must give one form.
Usage: vtcheck.py edgefile name  (prints n graph6 lines)"""
import sys, networkx as nx
for l in open(sys.argv[1]):
    t = l.split()
    if t[0] != sys.argv[2]: continue
    n = int(t[1]); e = list(map(int, t[3:])); G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(zip(e[::2], e[1::2]))
    for v in range(n):
        order = [v] + [u for u in range(n) if u != v]; H = nx.relabel_nodes(G, {u: i for i, u in enumerate(order)})
        H2 = nx.Graph(); H2.add_nodes_from(range(n)); H2.add_edges_from(H.edges())
        print(nx.to_graph6_bytes(H2, header=False, nodes=list(range(n))).decode().strip())
