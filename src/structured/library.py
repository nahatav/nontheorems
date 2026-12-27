"""A library of structured graphs, far past the sizes of the exhaustive searches.

Every open conjecture about graph spectra or distances in the registry was checked on all small graphs (usually to 11
vertices). Inequalities of this kind often fail first on large symmetric graphs, so this library collects them:
circulants up to multiplier equivalence, generalized Petersen graphs, Kneser, Johnson, Hamming and Paley graphs,
incidence graphs of projective planes, products of all small connected graphs, coronas, line graphs, bipartite double
covers, complements, and the House of Graphs list where a local copy exists (data/house-of-graphs/raw, outside the repo).

    graphs(nmax) yields (name, A) with A a numpy 0/1 matrix.
"""
import itertools, math, re, sys
from pathlib import Path
import numpy as np
import networkx as nx

HOG = Path(__file__).resolve().parents[3] / "data" / "house-of-graphs" / "raw"

def from_edges(n, edges):
    A = np.zeros((n, n), dtype=np.int8)
    for u, v in edges:
        if u != v: A[u, v] = A[v, u] = 1
    return A

def nxA(G): return nx.to_numpy_array(G, nodelist=sorted(G.nodes()), dtype=np.int8)

def connected(A):
    n = len(A)
    if n == 0: return False
    seen, stack = {0}, [0]
    while stack:
        u = stack.pop()
        for v in np.flatnonzero(A[u]):
            if v not in seen: seen.add(int(v)); stack.append(int(v))
    return len(seen) == n

def complement(A): return (1 - A - np.eye(len(A), dtype=np.int8)).astype(np.int8)

# ---------------------------------------------------------------- House of Graphs (adjacency lists, 1-based)
def hog():
    if not HOG.exists(): return
    for f in sorted(HOG.glob("*.txt")):
        adj, k = [], 0
        for line in open(f, encoding="utf-8"):
            m = re.match(r"^(\d+):(.*)$", line.strip())
            if m and not re.match(r"^\d+:\s*[A-Za-z]", line.strip()):
                adj.append([int(x) - 1 for x in m.group(2).split()])
            elif adj:
                n = len(adj); A = np.zeros((n, n), dtype=np.int8)
                for u, nb in enumerate(adj):
                    for v in nb: A[u, v] = A[v, u] = 1
                k += 1; yield f"HoG:{f.stem}#{k}", A; adj = []
        if adj:
            n = len(adj); A = np.zeros((n, n), dtype=np.int8)
            for u, nb in enumerate(adj):
                for v in nb: A[u, v] = A[v, u] = 1
            k += 1; yield f"HoG:{f.stem}#{k}", A

# ---------------------------------------------------------------- circulants up to multiplier equivalence
def circulants(nmin, nmax):
    for n in range(nmin, nmax + 1):
        half = list(range(1, n // 2 + 1)); units = [u for u in range(1, n) if math.gcd(u, n) == 1]
        seen = set()
        for r in range(1, len(half) + 1):
            for S in itertools.combinations(half, r):
                canon = min(tuple(sorted({min(u * s % n, n - u * s % n) for s in S})) for u in units)
                if canon in seen: continue
                seen.add(canon)
                if math.gcd(n, *canon) != 1: continue                     # disconnected
                yield f"Circ{n}{list(canon)}", from_edges(n, [(i, (i + s) % n) for i in range(n) for s in canon])

def gen_petersen(nmax):
    for n in range(5, nmax // 2 + 1):
        for k in range(1, (n - 1) // 2 + 1):
            e = [(i, (i + 1) % n) for i in range(n)] + [(i, n + i) for i in range(n)] + [(n + i, n + (i + k) % n) for i in range(n)]
            yield f"GP({n},{k})", from_edges(2 * n, e)

def kneser_johnson(nmax):
    for n in range(4, 14):
        for k in range(2, n // 2 + 1):
            V = list(itertools.combinations(range(n), k))
            if len(V) > nmax: continue
            S = [set(v) for v in V]
            yield f"Kneser({n},{k})", from_edges(len(V), [(i, j) for i in range(len(V)) for j in range(i) if not (S[i] & S[j])])
            yield f"Johnson({n},{k})", from_edges(len(V), [(i, j) for i in range(len(V)) for j in range(i) if len(S[i] & S[j]) == k - 1])

def hamming(nmax):
    for d in range(2, 9):
        for q in range(2, 10):
            if q ** d > nmax: continue
            V = list(itertools.product(range(q), repeat=d))
            yield f"H({d},{q})", from_edges(len(V), [(i, j) for i in range(len(V)) for j in range(i) if sum(a != b for a, b in zip(V[i], V[j])) == 1])

def paley(nmax):
    for p in range(5, nmax + 1):
        if p % 4 == 1 and all(p % d for d in range(2, int(p ** 0.5) + 1)):
            Q = {x * x % p for x in range(1, p)}
            yield f"Paley({p})", from_edges(p, [(i, j) for i in range(p) for j in range(i) if (i - j) % p in Q])

def projective_planes(nmax):
    for q in (2, 3, 5, 7):
        pts = [(1, a, b) for a in range(q) for b in range(q)] + [(0, 1, a) for a in range(q)] + [(0, 0, 1)]
        N = len(pts)
        if 2 * N > nmax: continue
        e = [(i, N + j) for i, p in enumerate(pts) for j, l in enumerate(pts) if sum(x * y for x, y in zip(p, l)) % q == 0]
        yield f"PG(2,{q})-incidence", from_edges(2 * N, e)

def rook_triangular(nmax):
    for a in range(2, 20):
        for b in range(a, 20):
            if a * b <= nmax: yield f"Rook({a},{b})", nxA(nx.cartesian_product(nx.complete_graph(a), nx.complete_graph(b)))

# ---------------------------------------------------------------- products and other operations on small graphs
def small_connected(lo, hi):
    out = []
    for G in nx.graph_atlas_g():
        if lo <= G.number_of_nodes() <= hi and nx.is_connected(G): out.append(G)
    return out

def products(nmax):
    base = small_connected(2, 5)
    ops = (("x", nx.cartesian_product), ("t", nx.tensor_product), ("s", nx.strong_product), ("l", nx.lexicographic_product))
    for i, G in enumerate(base):
        for j, H in enumerate(base):
            if G.number_of_nodes() * H.number_of_nodes() > nmax: continue
            for name, op in ops:
                if name in "xts" and j < i: continue                          # commutative up to isomorphism
                P = nx.convert_node_labels_to_integers(op(G, H))
                yield f"G{i}{name}G{j}", nxA(P)

def coronas(nmax):
    base = small_connected(1, 6)
    for i, G in enumerate(base):
        for j, H in enumerate(base):
            nG, nH = G.number_of_nodes(), H.number_of_nodes()
            if nG < 2 or nG * (1 + nH) > nmax: continue
            P = nx.Graph(); P.add_edges_from(G.edges()); P.add_nodes_from(G.nodes())
            for v in G.nodes():
                off = nG + v * nH
                P.add_edges_from((off + a, off + b) for a, b in H.edges()); P.add_nodes_from(off + a for a in H.nodes())
                P.add_edges_from((v, off + a) for a in H.nodes())
            yield f"G{i}oG{j}", nxA(P)

def line_graph(A):
    E = [(int(u), int(v)) for u, v in zip(*np.nonzero(np.triu(A)))]
    return from_edges(len(E), [(a, b) for a in range(len(E)) for b in range(a) if set(E[a]) & set(E[b])])

def double_cover(A):
    n = len(A); B = np.zeros((2 * n, 2 * n), dtype=np.int8); B[:n, n:] = A; B[n:, :n] = A; return B

def mycielski(A):
    return nxA(nx.mycielskian(nx.from_numpy_array(A)))

# ---------------------------------------------------------------- everything
def base_graphs(nmax):
    yield from hog()
    yield from circulants(6, min(nmax, 30))
    yield from gen_petersen(nmax)
    yield from kneser_johnson(nmax)
    yield from hamming(nmax)
    yield from paley(nmax)
    yield from projective_planes(nmax)
    yield from rook_triangular(nmax)
    yield from products(nmax)
    yield from coronas(nmax)

def graphs(nmax=120, derived=True):
    seen = set()
    def key(A):
        d = np.sort(A.sum(0)); ev = np.round(np.linalg.eigvalsh(A.astype(float)), 6)
        return (len(A), int(A.sum()), d.tobytes(), ev.tobytes())        # cospectral graphs with equal degrees are merged
    def emit(name, A):
        if len(A) < 4 or len(A) > nmax: return None
        k = key(A)
        if k in seen: return None
        seen.add(k); return name, A
    for name, A in base_graphs(nmax):
        r = emit(name, A)
        if r is None: continue
        yield r
        if not derived: continue
        n, m = len(A), int(A.sum()) // 2
        for tag, f, ok in (("co", complement, n <= 60), ("L", line_graph, 0 < m <= 60 and connected(A)),
                           ("2x", double_cover, 2 * n <= nmax and connected(A)), ("M", mycielski, 2 * n + 1 <= nmax and n <= 12 and connected(A))):
            if ok:
                s = emit(f"{tag}[{name}]", f(A))
                if s: yield s

if __name__ == "__main__":
    import collections
    c = collections.Counter(); sizes = collections.Counter()
    for name, A in graphs(int(sys.argv[1]) if len(sys.argv) > 1 else 120):
        c[name.split("[")[0].split("(")[0].split(":")[0].rstrip("0123456789x#")] += 1; sizes[len(A) // 10 * 10] += 1
    print(sum(c.values()), "graphs"); print(dict(c)); print(sorted(sizes.items()))
