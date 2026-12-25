"""Exhaustive graph search: stream every graph of an order from nauty's geng and test a property, in parallel.

    from nontheorems.graphs import search
    def fails(n, adj):                    # adj[v] is a bitmask of v's neighbours
        ...return True for a counterexample
    hits = search(range(4, 10), fails, geng_args="-c", workers=6)

Graphs are passed as (n, adjacency bitmasks), which is fast to test in pure Python and easy to convert:
to_networkx(n, adj) gives a networkx graph. Work is split with geng's res/mod option, so nothing is stored."""
import shutil, subprocess
from multiprocessing import Pool

def parse_graph6(s):
    s = s.strip()
    if s.startswith(">>graph6<<"):
        s = s[10:]
    b = [c - 63 for c in s.encode()]
    if b[0] < 63:
        n, data = b[0], b[1:]
    else:                                 # orders 63 to 258047
        n, data = (b[1] << 12) | (b[2] << 6) | b[3], b[4:]
    adj, k = [0] * n, 0
    for j in range(1, n):
        for i in range(j):
            if data[k // 6] >> (5 - k % 6) & 1:
                adj[i] |= 1 << j; adj[j] |= 1 << i
            k += 1
    return n, adj

def to_graph6(n, adj):
    bits = [(adj[i] >> j) & 1 for j in range(1, n) for i in range(j)]
    bits += [0] * (-len(bits) % 6)
    head = [n] if n < 63 else [63, n >> 12 & 63, n >> 6 & 63, n & 63]
    return bytes(x + 63 for x in head + [int("".join(map(str, bits[i:i + 6])), 2) for i in range(0, len(bits), 6)]).decode()

def to_networkx(n, adj):
    import networkx as nx
    G = nx.empty_graph(n)
    G.add_edges_from((i, j) for i in range(n) for j in range(i + 1, n) if adj[i] >> j & 1)
    return G

def geng_binary():
    for name in ("geng", "nauty-geng"):
        if shutil.which(name):
            return name
    raise FileNotFoundError("nauty's geng was not found: install nauty (apt install nauty, brew install nauty, or the Docker image)")

def geng(n, geng_args="", res=None, mod=None):
    """Yield graph6 strings of all graphs of order n (one per isomorphism class), filtered by geng flags such as -c, -t, -b, -d2."""
    cmd = [geng_binary(), "-q"] + geng_args.split() + [str(n)] + ([f"{res}/{mod}"] if mod else [])
    with subprocess.Popen(cmd, stdout=subprocess.PIPE, text=True) as p:
        for line in p.stdout:
            yield line.strip()

def _worker(job):
    n, geng_args, res, mod, predicate, limit = job
    hits, count = [], 0
    for g6 in geng(n, geng_args, res, mod):
        count += 1
        if predicate(*parse_graph6(g6)):
            hits.append(g6)
            if limit and len(hits) >= limit:
                break
    return n, count, hits

def search(orders, predicate, geng_args="", workers=4, limit_per_part=None, log=print):
    """Test predicate(n, adj) on every graph of each order; return {n: (graphs tested, [graph6 of hits])}.
    predicate must be a top-level function (it is sent to worker processes). limit_per_part stops each worker after that many hits."""
    out = {}
    with Pool(workers) as pool:
        for n in orders:
            parts = pool.map(_worker, [(n, geng_args, r, workers, predicate, limit_per_part) for r in range(workers)])
            out[n] = (sum(c for _, c, _ in parts), [h for _, _, hs in parts for h in hs])
            log(f"n={n}: {out[n][0]} graphs, {len(out[n][1])} hits")
    return out
