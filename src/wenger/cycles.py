"""Wang-Lazebnik-Thomason conjecture (as stated in arXiv 2612.38329, Conjecture 1): for a prime power q >= 3 and
1 <= n <= q-1, the Wenger graph W_n(q) has a cycle of length 2k for every 4 <= k <= q^(n+1), k != 5.
arXiv 2612.38329 proves 4 <= k <= (2q+1)q^(n-1) and k = q^(n+1); this script searches for the remaining lengths.
Point (p) ~ line [l] iff p_j + l_j = p_1 l_{j-1} for 2 <= j <= n+1.  Each cycle found is re-checked edge by edge.
usage: python cycles.py q n [seconds per length]"""
import sys, itertools, random, time

def field(q):
    if q in (2, 3, 5, 7, 11, 13):
        return list(range(q)), (lambda a, b: (a + b) % q), (lambda a, b: a * b % q)
    if q == 4:   # GF(4) = F2[x]/(x^2+x+1); elements 0..3 as bit vectors
        def mul(a, b):
            r = 0
            for i in range(2):
                if b >> i & 1: r ^= a << i
            if r & 4: r ^= 0b111
            return r
        return list(range(4)), (lambda a, b: a ^ b), mul
    raise SystemExit("q not supported")

def wenger(q, n):
    F, add, mul = field(q); neg = {a: next(b for b in F if add(a, b) == 0) for a in F}
    pts = list(itertools.product(F, repeat=n + 1)); idx = {p: i for i, p in enumerate(pts)}; N = len(pts)
    adj = [[] for _ in range(2 * N)]
    for p in pts:
        for l1 in F:                       # given p and l1, the rest of the line is determined
            l = [l1]
            for j in range(1, n + 1):
                l.append(add(mul(p[0], l[j - 1]), neg[p[j]]))
            u, v = idx[p], N + idx[tuple(l)]
            adj[u].append(v); adj[v].append(u)
    return adj, pts, (add, mul, neg)

def find_cycle(adj, L, seconds, rng):
    """Randomised DFS for a cycle of exactly L vertices through vertex 0 (the graph is vertex-transitive on each side
    and edge-transitive, so this loses nothing). Prunes with BFS distance back to 0."""
    V = len(adj); dist = [-1] * V; dist[0] = 0; q = [0]
    for x in q:
        for y in adj[x]:
            if dist[y] < 0: dist[y] = dist[x] + 1; q.append(y)
    deadline = time.time() + seconds
    while time.time() < deadline:
        path = [0]; on = [False] * V; on[0] = True; nodes = 0
        def go():
            nonlocal nodes
            nodes += 1
            if nodes > 200000: return None
            x = path[-1]; left = L - len(path)
            nb = adj[x][:]; rng.shuffle(nb)
            for y in nb:
                if y == 0 and left == 0 and len(path) > 2: return list(path)
                if on[y] or dist[y] > left: continue
                if left == 0: continue
                path.append(y); on[y] = True
                r = go()
                if r: return r
                path.pop(); on[y] = False
            return None
        sys.setrecursionlimit(10000)
        r = go()
        if r: return r
    return None

def check(adj, cyc):
    return len(set(cyc)) == len(cyc) and all(cyc[(i + 1) % len(cyc)] in adj[cyc[i]] for i in range(len(cyc)))

if __name__ == "__main__":
    q, n = int(sys.argv[1]), int(sys.argv[2]); sec = float(sys.argv[3]) if len(sys.argv) > 3 else 60
    adj, pts, _ = wenger(q, n); V = len(adj)
    assert all(len(a) == q for a in adj), "not q-regular"
    lo = (2 * q + 1) * q ** (n - 1) + 1; hi = q ** (n + 1) - 1
    print(f"W_{n}({q}): {V} vertices; open half-lengths {lo}..{hi}", flush=True)
    rng = random.Random(1); missing = []
    for k in list(range(4, 10)) + list(range(lo, hi + 1)):
        if k == 5: continue
        c = find_cycle(adj, 2 * k, sec, rng)
        ok = c is not None and check(adj, c)
        print(f"  2k = {2*k}: {'found' if ok else 'NOT FOUND in ' + str(sec) + ' s'}", flush=True)
        if not ok: missing.append(k)
    print("missing half-lengths:", missing)
