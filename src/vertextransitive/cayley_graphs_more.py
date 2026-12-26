"""Cayley graphs of non-abelian groups (split metacyclic, dicyclic, GL(2,3), SL(2,3) x Z_k), as 'name graph6' lines (deduplicated later by nauty-labelg).
Cubic: {a, b, b^-1} with a an involution, and {a, b, c} three involutions; quartic: {a, a^-1, b, b^-1}.
Usage: cay.py maxorder [quartic]"""
import sys, itertools, random, networkx as nx
def mul(p, q): return tuple(p[i] for i in q)          # (p*q)(x) = p(q(x))
def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
def closure(gens):
    e = tuple(range(len(gens[0]))); G = {e}; fr = [e]
    while fr:
        nw = []
        for x in fr:
            for g in gens:
                y = mul(g, x)
                if y not in G: G.add(y); nw.append(y)
        fr = nw
        if len(G) > 5000: return None
    return sorted(G)
def cyc(n, shift=0, tot=None):
    tot = tot or n; p = list(range(tot))
    for i in range(n): p[shift + i] = shift + (i + 1) % n
    return tuple(p)
def perm_from_map(f, n): return tuple(f(i) for i in range(n))
def regular(elts, op, gens):
    """left-regular permutation representation of the given generators"""
    idx = {x: i for i, x in enumerate(elts)}
    return [tuple(idx[op(g, x)] for x in elts) for g in gens]
def groups(maxo):
    out = {}
    # split metacyclic Z_m x|_r Z_n, (i1,j1)(i2,j2) = (i1 + r^j1 i2, j1 + j2), r^n = 1 mod m, r != 1
    for m in range(3, maxo // 2 + 1):
        for n in range(2, maxo // m + 1):
            if m * n < 32 or m * n > maxo: continue
            seen = set()
            for r in range(2, m):
                if pow(r, n, m) != 1 or __import__('math').gcd(r, m) != 1: continue
                # r and its powers coprime to the order give isomorphic groups: keep the smallest representative
                cls = frozenset(pow(r, k, m) for k in range(1, n) if __import__('math').gcd(k, n) == 1)
                if cls & seen: continue
                seen |= cls
                if m * n == 2 * m and r == m - 1: continue            # dihedral, done earlier
                elts = [(i, j) for i in range(m) for j in range(n)]
                op = lambda x, y, m=m, n=n, r=r: ((x[0] + pow(r, x[1], m) * y[0]) % m, (x[1] + y[1]) % n)
                out[f'M{m}_{n}_{r}'] = regular(elts, op, [(1, 0), (0, 1)])
    # dicyclic Q_4k: a^2k = 1, b^2 = a^k, b a b^-1 = a^-1
    for k in range(8, maxo // 4 + 1):
        elts = [(i, j) for i in range(2 * k) for j in range(2)]
        op = lambda x, y, k=k: ((x[0] + (-1) ** x[1] * y[0] + k * x[1] * y[1]) % (2 * k), (x[1] + y[1]) % 2)
        out[f'Q{4*k}'] = regular(elts, op, [(1, 0), (0, 1)])
    # matrix groups over F_p as 2x2 tuples
    def mats(p, det_ok):
        return [(a, b, c, d) for a in range(p) for b in range(p) for c in range(p) for d in range(p) if det_ok((a * d - b * c) % p)]
    def mm(p): return lambda x, y: ((x[0]*y[0]+x[1]*y[2]) % p, (x[0]*y[1]+x[1]*y[3]) % p, (x[2]*y[0]+x[3]*y[2]) % p, (x[2]*y[1]+x[3]*y[3]) % p)
    out['GL2_3'] = regular(mats(3, lambda d: d != 0), mm(3), [(1, 1, 0, 1), (0, 1, 2, 0), (2, 0, 0, 1)])
    sl3 = mats(3, lambda d: d == 1)
    for k in (2, 3, 4, 5):
        if 24 * k > maxo: continue
        elts = [(x, j) for x in sl3 for j in range(k)]; M = mm(3)
        op = lambda x, y, k=k: (M(x[0], y[0]), (x[1] + y[1]) % k)
        out[f'SL2_3xZ{k}'] = regular(elts, op, [((1, 1, 0, 1), 0), ((0, 1, 2, 0), 0), ((1, 0, 0, 1), 1)])
    return {k: v for k, v in out.items() if v}
def main():
    maxo = int(sys.argv[1]); quartic = len(sys.argv) > 2
    random.seed(1)
    for name, gens in groups(maxo).items():
        G = closure(gens)
        if G is None or len(G) > maxo or len(G) < 32: continue
        idx = {g: i for i, g in enumerate(G)}; e = G[0] if G[0] == tuple(range(len(G[0]))) else tuple(range(len(G[0])))
        invs = [g for g in G if g != e and mul(g, g) == e]; others = [g for g in G if g != e and mul(g, g) != e]
        sets = set()
        for a in invs:
            for b in others: sets.add(frozenset([a, b, inv(b)]))
        trip = list(itertools.combinations(invs, 3))
        if len(trip) > 20000: trip = random.sample(trip, 20000)
        sets.update(frozenset(t) for t in trip)
        if quartic:
            ob = list(itertools.combinations(others, 2))
            if len(ob) > 20000: ob = random.sample(ob, 20000)
            for a, b in ob:
                S = frozenset([a, inv(a), b, inv(b)])
                if len(S) == 4: sets.add(S)
        sets = sorted(sets, key=lambda S: sorted(idx[x] for x in S))
        if len(sets) > 3000: sets = random.sample(sets, 3000)
        cnt = 0
        for S in sets:
            if len(closure(list(S)) or []) != len(G): continue
            H = nx.Graph()
            for g in G:
                for s in S: H.add_edge(idx[g], idx[mul(g, s)])
            print(f'{name}_{len(S)}_{cnt}', nx.to_graph6_bytes(H, header=False).decode().strip()); cnt += 1
        print(name, len(G), 'sets', len(sets), 'connected', cnt, file=sys.stderr)
main()
