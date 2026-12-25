"""Second independent check of WOWII 425e (written 25 Dec 2026): bitmask brute force from the archived WOWII definitions,
under both readings of neighbor dominators, on the two 12-vertex graphs and K_{m,m,m} plus a pendant. usage: python verify/recheck_425e.py"""
# Fresh check of WOWII 425e: i(G) <= 4|Tmin| + |E(G[D])|, from the archived WOWII definitions. Bitmask brute force.
import itertools, sys
def g6(s):
    n = ord(s[0]) - 63; bits = ''.join(f'{ord(c)-63:06b}' for c in s[1:]); adj = [0]*n; k = 0
    for j in range(n):
        for i in range(j):
            if bits[k] == '1': adj[i] |= 1 << j; adj[j] |= 1 << i
            k += 1
    return adj
def tripartite_pendant(m):
    n = 3*m + 1; adj = [0]*n
    for u in range(3*m):
        for v in range(3*m):
            if u // m != v // m: adj[u] |= 1 << v
    adj[0] |= 1 << (3*m); adj[3*m] |= 1
    return adj
def analyse(adj):
    n = len(adj); full = (1 << n) - 1
    seen = 1; fr = 1
    while fr:
        nx = 0
        for v in range(n):
            if fr >> v & 1: nx |= adj[v]
        fr = nx & ~seen; seen |= nx
    assert seen == full, "not connected"
    tri = [sum(1 for a in range(n) for b in range(a+1, n) if adj[v]>>a&1 and adj[v]>>b&1 and adj[a]>>b&1) for v in range(n)]
    tmin = sum(1 for v in range(n) if tri[v] == min(tri))
    N = [adj[v] | 1 << v for v in range(n)]
    dominators = [v for v in range(n) if any(u != v and N[u] & ~N[v] == 0 for u in range(n))]
    dominated  = [u for u in range(n) if any(u != v and N[u] & ~N[v] == 0 for v in range(n))]
    e = lambda S: sum(1 for a, b in itertools.combinations(S, 2) if adj[a] >> b & 1)
    best = None
    for k in range(1, n+1):
        for S in itertools.combinations(range(n), k):
            m = sum(1 << v for v in S)
            if any(adj[v] & m for v in S): continue
            dom = m
            for v in S: dom |= adj[v]
            if dom == full: best = k; break
        if best: break
    return best, tmin, e(dominators), e(dominated)
cases = [("K_??ww[XJNNd", g6("K_??ww[XJNNd")), ("Ko?BBHe]JrNd", g6("Ko?BBHe]JrNd"))] + [(f"K_(m,m,m)+pendant, m={m}", tripartite_pendant(m)) for m in (2,3,4,5)]
for name, adj in cases:
    i, t, ed, eu = analyse(adj)
    print(f"{name:26} n={len(adj):2} i={i} |Tmin|={t} E(G[dominators])={ed} E(G[dominated])={eu} "
          f"bound={4*t+ed} (other reading {4*t+eu})  violates: {i > 4*t+ed} / {i > 4*t+eu}")
