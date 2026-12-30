"""Graphs built like R(5,3): blocks B_1..B_k, each a connected graph with an entry vertex a_i and an exit vertex b_i,
joined b_i -- a_(i+1) in a ring (or a chain).  Writes graph6 lines for n <= NMAX, to be piped into cmfast filter.
usage: python blocks.py MODE NMAX     MODE = same (identical blocks, rings of k = 2..5)
                                             dense (rings of k = 2..4 of blocks with at most 2 missing edges, mixed)
                                             chain (identical blocks in a path, k = 2..4, ends joined to nothing)"""
import itertools, subprocess, sys
import networkx as nx

mode, NMAX = sys.argv[1], int(sys.argv[2])

def blocks(s, dense=False):
    """(graph, a, b) for connected graphs on s vertices, one (a, b) per orbit of ordered pairs (a may equal b)."""
    if s == 1:
        yield nx.empty_graph(1), 0, 0; return
    out = subprocess.run(["/usr/bin/nauty-geng", "-cq", str(s)], capture_output=True, text=True).stdout.split()
    for line in out:
        G = nx.from_graph6_bytes(line.encode())
        if dense and G.number_of_edges() < s * (s - 1) // 2 - 2: continue
        GM = nx.algorithms.isomorphism.GraphMatcher(G, G)
        auts = list(GM.isomorphisms_iter())
        seen = set()
        for a, b in itertools.product(range(s), repeat=2):
            key = min((m[a], m[b]) for m in auts)
            if key in seen: continue
            seen.add(key); yield G, a, b

def ring(parts, closed=True):
    H, off, ends = nx.Graph(), 0, []
    for G, a, b in parts:
        H.add_nodes_from(range(off, off + len(G))); H.add_edges_from((off + u, off + v) for u, v in G.edges())
        ends.append((off + a, off + b)); off += len(G)
    k = len(parts)
    for i in range(k if closed else k - 1):
        u, v = ends[i][1], ends[(i + 1) % k][0]
        if u == v or H.has_edge(u, v): return None
        H.add_edge(u, v)
    return H

def emit(H):
    if H is None or len(H) > NMAX or not nx.is_connected(H): return
    if H.number_of_edges() == len(H) * (len(H) - 1) // 2: return
    sys.stdout.write(nx.to_graph6_bytes(H, header=False).decode())

if mode in ("same", "chain"):
    for k in range(2, 6):
        for s in range(1, NMAX // k + 1):
            if s > 7: break
            for B in blocks(s):
                emit(ring([B] * k, closed=(mode == "same")))
elif mode == "dense":
    lib = [B for s in range(3, 8) for B in blocks(s, dense=True)]
    for k in (2, 3, 4):
        for combo in itertools.combinations_with_replacement(range(len(lib)), k):
            if sum(len(lib[i][0]) for i in combo) > NMAX: continue
            for perm in set(itertools.permutations(combo)):
                if perm[0] != combo[0]: continue          # rotate so the first block is the smallest index
                emit(ring([lib[i] for i in perm]))
