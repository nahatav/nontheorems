"""Test graphs for arXiv 2612.32287: cliques, Ferrers rook graphs (rows of given lengths; same column = adjacent,
same row = adjacent), and H box K_n for small H with n >= |H|. Prints lines 'name n u-v ...' for sc.cpp."""
import itertools, networkx as nx, sys
def line(name, G):
    G = nx.convert_node_labels_to_integers(G)
    return f"{name} {G.number_of_nodes()} " + " ".join(f"{a}-{b}" for a, b in G.edges())
def ferrers(rows):
    cells = [(i, j) for i, r in enumerate(rows) for j in range(r)]
    G = nx.Graph(); G.add_nodes_from(cells)
    for a, b in itertools.combinations(cells, 2):
        if a[0] == b[0] or a[1] == b[1]: G.add_edge(a, b)
    return G
which = sys.argv[1] if len(sys.argv) > 1 else "check"
out = []
if which == "check":
    for k in range(1, 7): out.append(line(f"K{k}", nx.complete_graph(k)))
    for rows in [(2,2,0),(2,2,1),(2,2,2),(3,3,0),(3,1,1),(4,1,1),(3,2,1),(3,3,3),(4,4,0),(5,5,0),(4,3,2),(5,4,4)]:
        out.append(line("F" + "".join(map(str, rows)), ferrers([r for r in rows if r])))
elif which == "box":
    small = {}
    for m in (3, 4):
        for H in nx.graph_atlas_g():
            if H.number_of_nodes() == m: small[f"H{m}_{len(small)}_" + nx.to_graph6_bytes(H, header=False).decode().strip()] = H
    for name, H in small.items():
        m = H.number_of_nodes()
        for n in range(m, 5 if m == 3 else 5):
            if m * n <= 16: out.append(line(f"{name}xK{n}", nx.cartesian_product(H, nx.complete_graph(n))))
elif which == "ferrers":
    for total in range(4, 17):
        for rows in itertools.combinations_with_replacement(range(6, 0, -1), 4):
            pass
    seen = set()
    def parts(n, maxp):
        if n == 0: yield (); return
        for p in range(min(n, maxp), 0, -1):
            for rest in parts(n - p, p): yield (p,) + rest
    for total in range(2, 17):
        for rows in parts(total, total):
            if len(rows) >= 2: out.append(line("F" + "_".join(map(str, rows)), ferrers(rows)))
print("\n".join(out))
