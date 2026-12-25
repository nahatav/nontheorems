"""arXiv 2612.40225 (Chang, Dankelmann, Mafunda, Zhang), final Conjecture: every simple Hamiltonian graph G of order n and
minimum degree delta has oriented diameter od(G) <= floor(3n/(delta+1)).
od(G) = least diameter of a strong orientation. od_at_most(n, adj, d) asks a SAT solver for an orientation in which every
ordered pair is joined by a directed path of length <= d.
usage: python odiam.py test | python odiam.py scan nmin nmax workers   (scan needs nauty's geng and a SAT solver)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from nontheorems.sat import CNF
from nontheorems.graphs import search, parse_graph6

def od_at_most(n, adj, d):
    f = CNF(); edges = [(u, v) for u in range(n) for v in range(u + 1, n) if adj[u] >> v & 1]
    o = {e: f.var() for e in edges}                       # true: u -> v
    arc = lambda a, b: o[(a, b)] if (a, b) in o else (-o[(b, a)] if (b, a) in o else None)
    R = {}                                                # R[k,u,v]: v reachable from u in <= k steps
    for u in range(n):
        for v in range(n):
            if u != v:
                x = arc(u, v); R[1, u, v] = x            # None if not adjacent
    for k in range(2, d + 1):
        for u in range(n):
            for v in range(n):
                if u == v: continue
                r = f.var(); R[k, u, v] = r; opts = []
                if R[k - 1, u, v] is not None: opts.append(R[k - 1, u, v])
                for w in range(n):
                    if w in (u, v) or arc(w, v) is None: continue
                    p = R[k - 1, u, w]
                    if p is None: continue
                    a = f.var(); f.add([-a, p]); f.add([-a, arc(w, v)]); opts.append(a)
                f.add([-r] + opts)                        # r only if some way exists
    for u in range(n):
        for v in range(n):
            if u != v:
                x = R[d, u, v] if d >= 1 else None
                if x is None: return False
                f.add([x])
    return f.solve() is not None

def od(n, adj):
    for d in range(1, n):
        if od_at_most(n, adj, d): return d
    return None                                           # has a bridge

def hamiltonian(n, adj):
    full = 1 << n; dp = [0] * full; dp[1] = 1               # dp[S] bitmask of end vertices of paths from 0 covering S
    for S in range(1, full):
        if not S & 1 or not dp[S]: continue
        e = dp[S]; v = 0
        while e:
            if e & 1:
                nb = adj[v] & ~S
                while nb:
                    b = nb & -nb; dp[S | b] |= b; nb ^= b
            e >>= 1; v += 1
    return any(dp[full - 1] >> v & 1 and adj[v] & 1 for v in range(1, n))

def odiam_of(n, out):
    """Diameter of the digraph with out-neighbour bitmasks `out` (n if not strong)."""
    worst = 0
    for s in range(n):
        seen = fr = 1 << s; k = 0
        while fr:
            nf = 0
            for v in range(n):
                if fr >> v & 1: nf |= out[v]
            fr = nf & ~seen; seen |= fr
            if fr: k += 1
        if seen != (1 << n) - 1: return n
        worst = max(worst, k)
    return worst

def quick_orientation(n, adj, B, tries=3, flips=300, seed=0):
    """Local search for an orientation of diameter <= B; True if found (then no SAT call is needed)."""
    import random
    r = random.Random(seed); edges = [(u, v) for u in range(n) for v in range(u + 1, n) if adj[u] >> v & 1]
    for _ in range(tries):
        out = [0] * n
        for u, v in edges:
            if r.random() < .5: out[u] |= 1 << v
            else: out[v] |= 1 << u
        cur = odiam_of(n, out)
        for _ in range(flips):
            if cur <= B: return True
            u, v = edges[r.randrange(len(edges))]
            out[u] ^= 1 << v; out[v] ^= 1 << u
            new = odiam_of(n, out)
            if new <= cur or r.random() < .1: cur = new
            else: out[u] ^= 1 << v; out[v] ^= 1 << u
    return False

def violates(n, adj):
    delta = min(bin(a).count("1") for a in adj); B = (3 * n) // (delta + 1)
    if B >= n - 1 or not hamiltonian(n, adj): return False   # a strong digraph on n vertices has diameter <= n-1
    if quick_orientation(n, adj, B): return False
    return not od_at_most(n, adj, B)

if __name__ == "__main__":
    if sys.argv[1] == "test":
        import networkx as nx
        tests = {"K4": nx.complete_graph(4), "K5": nx.complete_graph(5), "C6": nx.cycle_graph(6), "Petersen": nx.petersen_graph(), "K3,3": nx.complete_bipartite_graph(3, 3)}
        for name, G in tests.items():
            n = G.number_of_nodes(); adj = [sum(1 << u for u in G[v]) for v in range(n)]
            print(name, "od =", od(n, adj), "hamiltonian", hamiltonian(n, adj))
    else:
        lo, hi, w = map(int, sys.argv[2:5]); d = sys.argv[5] if len(sys.argv) > 5 else "3"
        res = search(range(lo, hi + 1), violates, geng_args=f"-c -d{d}", workers=w)
        print({n: (c, h) for n, (c, h) in res.items()})
