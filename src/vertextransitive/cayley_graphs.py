"""Cayley graphs of non-abelian permutation groups, as 'name graph6' lines (deduplicated later by nauty-labelg).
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
def groups(maxo):
    out = {}
    for n in (range(16, maxo // 2 + 1) if 'D' in sys.argv[3:] else []):
        out[f'D{2*n}'] = [perm_from_map(lambda i: (i + 1) % n, n), perm_from_map(lambda i: (-i) % n, n)]
    for p in [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]:
        for k in range(3, p):
            if (p - 1) % k or p * k > maxo or p * k < 32: continue
            g = next(a for a in range(2, p) if all(pow(a, (p - 1) // q, p) != 1 for q in range(2, p) if (p - 1) % q == 0 and all(q % r for r in range(2, q))))
            r = pow(g, (p - 1) // k, p)
            out[f'F{p}x{k}'] = [perm_from_map(lambda i: (i + 1) % p, p), perm_from_map(lambda i: (r * i) % p, p)]
    out['A5'] = [cyc(5), (1, 2, 0, 3, 4)]                    # (01234), (012)
    out['S5'] = [cyc(5), (1, 0, 2, 3, 4)]
    S4 = [cyc(4, 0, 6), (1, 0, 2, 3, 4, 5)]; z2 = (0, 1, 2, 3, 5, 4)
    out['S4xZ2'] = [S4[0], S4[1], z2]
    for k in (3, 4, 5, 6, 7, 8, 9, 10):
        if 12 * k > maxo: continue
        tot = 4 + k; a = list(range(tot)); a[0], a[1], a[2] = 1, 2, 0; b = list(range(tot)); b[0], b[1], b[2], b[3] = 1, 0, 3, 2
        out[f'A4xZ{k}'] = [tuple(a), tuple(b), cyc(k, 4, tot)]
    out['A5xZ2'] = [tuple(list(cyc(5)) + [5, 6]), tuple([1, 2, 0, 3, 4, 5, 6]), (0, 1, 2, 3, 4, 6, 5)] if maxo >= 120 else None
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
        cnt = 0
        for S in sets:
            if len(closure(list(S)) or []) != len(G): continue
            H = nx.Graph()
            for g in G:
                for s in S: H.add_edge(idx[g], idx[mul(g, s)])
            print(f'{name}_{len(S)}_{cnt}', nx.to_graph6_bytes(H, header=False).decode().strip()); cnt += 1
        print(name, len(G), 'sets', len(sets), 'connected', cnt, file=sys.stderr)
main()
