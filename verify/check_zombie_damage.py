"""Independent check of dmg(G) and zdmg(G) (arXiv 2607.16382) for one graph, written separately from src/damage/damage.cpp.
Explicit two-phase states: P(c, r, D) pursuer to move, R(c, r, D) robber to move (robber still at r, pursuer at c, r not yet
damaged by this round). Plain value iteration over all states at once, from below, until nothing changes.
Also checks claw-freeness and connectivity with networkx. usage: python check_zombie_damage.py GRAPH6 [GRAPH6 ...]"""
import sys, itertools
import networkx as nx

def values(G, zombie):
    n = G.number_of_nodes(); V = list(G); N = {v: set(G[v]) for v in V}
    dist = dict(nx.all_pairs_shortest_path_length(G))
    def pursuer_moves(c, r):
        if zombie: return [z for z in N[c] if dist[z][r] == dist[c][r] - 1]
        return [c] + sorted(N[c])
    sets = [frozenset(S) for k in range(n + 1) for S in itertools.combinations(V, k)]
    P = {(c, r, D): len(D) for D in sets for c in V for r in V if c != r}
    R = {(c, r, D): len(D) for D in sets for c in V for r in V if c != r}
    changed = True
    while changed:
        changed = False
        for (c, r, D) in P:
            best = None
            for z in pursuer_moves(c, r):
                val = len(D) if z == r else R[(z, r, D)]
                best = val if best is None else min(best, val)
            if best > P[(c, r, D)]: P[(c, r, D)] = best; changed = True
        for (c, r, D) in R:
            D2 = D | {r}; best = 0
            for r2 in [r] + sorted(N[r]):
                val = len(D2) if r2 == c else P[(c, r2, D2)]
                best = max(best, val)
            if best > R[(c, r, D)]: R[(c, r, D)] = best; changed = True
    empty = frozenset()
    return min(max(P[(c, r, empty)] for r in V if r != c) for c in V)

def claw_free(G):
    return not any(not G.has_edge(a, b) and not G.has_edge(a, c) and not G.has_edge(b, c)
                   for v in G for a, b, c in itertools.combinations(G[v], 3))

if __name__ == "__main__":
    for g6 in sys.argv[1:]:
        G = nx.from_graph6_bytes(g6.encode())
        d, z = values(G, False), values(G, True)
        print(f"{g6}: n={G.number_of_nodes()} m={G.number_of_edges()} connected={nx.is_connected(G)} claw_free={claw_free(G)} "
              f"dmg={d} zdmg={z} zdmg>4*dmg: {z > 4 * d}", flush=True)
