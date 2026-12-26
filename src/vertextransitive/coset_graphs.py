"""Coset graphs Cos(G, H, D): vertices the left cosets gH, gH ~ gdH for d in D, D a union of double cosets with
D = D^-1 and D/H of size 3 or 4. Every vertex-transitive graph arises this way (Sabidussi). Output: 'name graph6'.
Usage: coset.py minv maxv seed"""
import sys, random, itertools, networkx as nx
def mul(p, q): return tuple(p[i] for i in q)
def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
def closure(gens, cap=10 ** 6):
    e = tuple(range(len(gens[0]))); G = {e}; fr = [e]
    while fr:
        nw = []
        for x in fr:
            for g in gens:
                y = mul(g, x)
                if y not in G: G.add(y); nw.append(y)
        fr = nw
        if len(G) > cap: return None
    return G
def psl(p, pgl=False):
    pts = list(range(p)) + ['inf']; ix = {x: i for i, x in enumerate(pts)}
    def mob(a, b, c, d):
        def f(x):
            if x == 'inf': return 'inf' if c == 0 else (a * pow(c, -1, p)) % p
            den = (c * x + d) % p
            return 'inf' if den == 0 else ((a * x + b) * pow(den, -1, p)) % p
        return tuple(ix[f(x)] for x in pts)
    gens = [mob(1, 1, 0, 1), mob(0, p - 1, 1, 0)]
    if pgl:
        g = next(a for a in range(2, p) if len({pow(a, k, p) for k in range(p - 1)}) == p - 1); gens.append(mob(g, 0, 0, 1))
    return gens
def sym(n, alt):
    c = tuple(list(range(1, n)) + [0]); t = (1, 0) + tuple(range(2, n))
    if not alt: return [c, t]
    a = (1, 2, 0) + tuple(range(3, n))
    if n % 2: return [c, a]
    c2 = tuple(list(range(2, n)) + [1]); c2 = (0,) + tuple(range(2, n)) + (1,)
    return [c2, a]
def groups():
    only = sys.argv[4].split(',') if len(sys.argv) > 4 else None
    out = {}
    for p in (7, 11, 13, 17, 19, 23): out[f'PSL2_{p}'] = psl(p)
    for p in (7, 11, 13): out[f'PGL2_{p}'] = psl(p, True)
    out['A6'] = sym(6, True); out['S6'] = sym(6, False); out['A7'] = sym(7, True); out['S5'] = sym(5, False); out['A5'] = sym(5, True)
    return {k: v for k, v in out.items() if only is None or k in only}
def main():
    minv, maxv, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); random.seed(seed)
    for gname, gens in groups().items():
        Gs = closure(gens); G = list(Gs); N = len(G); e = tuple(range(len(gens[0])))
        subs = {}
        for x in G:
            H = closure([x])
            if N // max(len(H), 1) <= maxv: subs[frozenset(H)] = 1
        for _ in range(3000):
            x, y = random.choice(G), random.choice(G)
            H = closure([x, y], cap=N // minv)
            if H is not None and len(H) < N and minv <= N // len(H) <= maxv: subs[frozenset(H)] = 1
        subs = [H for H in subs if minv <= N // len(H) <= maxv and N % len(H) == 0]
        made = 0
        for H in subs:
            Hl = list(H); key = {}; reps = []
            for g in [e] + G:
                if g in key: continue
                c = [mul(g, h) for h in Hl]; i = len(reps); reps.append(g)
                for y in c: key[y] = i
            nv = len(reps)
            # suborbits: orbits of H acting on cosets by left multiplication
            seen = {}; orbs = []
            for i in range(1, nv):
                if i in seen: continue
                o = {key[mul(h, reps[i])] for h in Hl}
                for j in o: seen[j] = len(orbs)
                orbs.append(sorted(o))
            if 0 in seen: pass
            blocks = []; used = set()
            for k, o in enumerate(orbs):
                if k in used: continue
                ik = seen[key[inv(reps[o[0]])]]
                used.add(k); used.add(ik)
                pts = o if ik == k else o + orbs[ik]
                if len(pts) <= 4: blocks.append(pts)
            for r in (1, 2, 3):
                for comb in itertools.combinations(blocks, r):
                    D = [j for b in comb for j in b]
                    if len(D) not in (3, 4): continue
                    Gr = nx.Graph(); Gr.add_nodes_from(range(nv))
                    for i, g in enumerate(reps):
                        for j in D: Gr.add_edge(i, key[mul(g, reps[j])])
                    if nx.is_connected(Gr) and all(d == len(D) for _, d in Gr.degree()):
                        print(f'{gname}_H{len(H)}_{made}', nx.to_graph6_bytes(Gr, header=False).decode().strip()); made += 1
        print(gname, N, 'subgroups', len(subs), 'graphs', made, file=sys.stderr, flush=True)
main()
