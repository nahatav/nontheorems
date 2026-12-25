"""graph6 of graphs whose (z)dmg the paper determines, for testing damage.cpp: paths, cycles, complete multipartite,
K4, K3,3, prism, cube, Petersen. usage: python known.py > known.g6"""
import networkx as nx
def g6(G): return nx.to_graph6_bytes(nx.convert_node_labels_to_integers(G), header=False).decode().strip()
out = []
for n in range(3, 11): out.append((f"P{n}", nx.path_graph(n)))
for n in range(3, 12): out.append((f"C{n}", nx.cycle_graph(n)))
for parts in [(2, 2), (2, 3), (3, 3), (2, 2, 2), (2, 3, 4), (3, 3, 3), (2, 4)]: out.append(("K" + ",".join(map(str, parts)), nx.complete_multipartite_graph(*parts)))
out += [("K4", nx.complete_graph(4)), ("prism", nx.circular_ladder_graph(3)), ("cube", nx.hypercube_graph(3)), ("Petersen", nx.petersen_graph())]
for name, G in out: print(g6(G), name)
