"""Exact search, by SAT, for a cycle of exactly L vertices through vertex 0 in a Wenger graph (complements cycles.py,
whose random DFS struggles near the Hamiltonian end). Position encoding: x[v,i] = vertex v is the i-th vertex of the
cycle, i = 0..L-1, with vertex 0 at position 0; the graph is bipartite with points at even positions. Consecutive
positions must be adjacent, as must positions L-1 and 0. A found cycle is re-checked edge by edge.
usage: python satcycle.py q n L [L ...]"""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nontheorems.sat import CNF
from cycles import wenger, check

def cycle_of_length(adj, L, N):
    V = len(adj); f = CNF(); x = {}
    side = lambda v: 0 if v < N else 1
    for i in range(L):
        for v in range(V):
            if side(v) == i % 2 and not (i == 0 and v != 0) and not (i > 0 and v == 0):
                x[v, i] = f.var()
    for i in range(L):
        f.exactly([x[v, i] for v in range(V) if (v, i) in x], 1)
    for v in range(V):
        lits = [x[v, i] for i in range(L) if (v, i) in x]
        if len(lits) > 1: f.at_most(lits, 1)
    for (v, i), a in x.items():
        j = (i + 1) % L
        nxt = [x[u, j] for u in adj[v] if (u, j) in x]
        f.add([-a] + nxt)
    m = f.solve()
    if m is None: return None
    pos = {i: v for (v, i), a in x.items() if a in m}
    return [pos[i] for i in range(L)]

if __name__ == "__main__":
    q, n = int(sys.argv[1]), int(sys.argv[2]); adj, pts, _ = wenger(q, n); N = len(pts)
    for L in map(int, sys.argv[3:]):
        t = time.time(); c = cycle_of_length(adj, L, N)
        print(f"W_{n}({q}) cycle of length {L}: " + ("found, checked " + str(check(adj, c)) if c else "NONE (unsatisfiable)") + f"  [{time.time()-t:.0f} s]", flush=True)
