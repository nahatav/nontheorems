"""Triangle replacement T(G) of cubic arc-transitive graphs (vertex-transitive). Output edge-list lines."""
import sys, networkx as nx
def T(G):
    H = nx.Graph()
    for v in G:
        nb = list(G[v])
        for a in nb:
            H.add_edge((v, a), (a, v))
            for b in nb:
                if a != b: H.add_edge((v, a), (v, b))
    return nx.convert_node_labels_to_integers(H)
def load(f, name):
    for l in open(f):
        t = l.split()
        if t[0] == name:
            e = list(map(int, t[3:])); G = nx.Graph(); G.add_edges_from(zip(e[::2], e[1::2])); return G
base = {'K4': nx.complete_graph(4), 'K33': nx.complete_bipartite_graph(3, 3), 'cube': nx.hypercube_graph(3),
        'petersen': nx.petersen_graph(), 'heawood': nx.heawood_graph(), 'moebius_kantor': nx.moebius_kantor_graph(),
        'pappus': nx.pappus_graph(), 'dodecahedron': nx.dodecahedral_graph(), 'desargues': nx.desargues_graph(),
        'Nauru': load('lcf.txt', 'Nauru_F024A'), 'coxeter_test': None, 'Tutte8': load('lcf.txt', 'Tutte8cage_F030A'),
        'Dyck': load('lcf.txt', 'Dyck_F032A'), 'F040A': load('lcf.txt', 'F040A'), 'F048A': load('lcf.txt', 'F048A'),
        'Klein56': load('coset_e1s.txt', 'PSL2_7_H3_4'), 'Foster': load('lcf.txt', 'Foster_F090A'),
        'BiggsSmith': load('coset_e1s.txt', 'PSL2_17_H24_4')}
for nm, G in base.items():
    if G is None: continue
    H = T(G); print(f'T({nm})', H.number_of_nodes(), H.number_of_edges(), ' '.join(f'{u} {v}' for u, v in H.edges()))
