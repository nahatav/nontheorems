"""Writes site/data.js: the counterexample graphs of notes/, with a drawing for each, for the figures on the project page.
usage: python docs/figures/make_site_data.py"""
import itertools, json, math, os, networkx as nx, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def fit(G, pos):
    """Scale a layout into the unit square, centred, keeping its proportions; vertices in label order."""
    P = np.array([pos[v] for v in sorted(G)], float); lo, hi = P.min(0), P.max(0); s = (hi - lo).max()
    return (P - (lo + hi) / 2) / s + 0.5

def clearance(G, P):
    """The least distance between two vertices, or between a vertex and an edge it is not on."""
    V = sorted(G); at = dict(zip(V, P)); best = min(np.linalg.norm(at[a] - at[b]) for a, b in itertools.combinations(V, 2))
    for u, w in G.edges():
        d = at[w] - at[u]
        for v in V:
            if v not in (u, w):
                t = min(1, max(0, (at[v] - at[u]) @ d / (d @ d))); best = min(best, np.linalg.norm(at[v] - at[u] - t * d))
    return best

def layout(G, seeds=300):
    C = [nx.kamada_kawai_layout(G), nx.circular_layout(G)] + [nx.spring_layout(G, seed=s, iterations=120) for s in range(seeds)]
    if nx.check_planarity(G)[0]: C.append(nx.kamada_kawai_layout(G, pos=nx.planar_layout(G)))
    return max((fit(G, p) for p in C), key=lambda P: clearance(G, P))

def named(G, pos=None, **extra):
    P = fit(G, pos) if pos else layout(G)
    return dict(n=len(G), edges=sorted(sorted(e) for e in G.edges()), pos=[[round(float(x), 3), round(1 - float(y), 3)] for x, y in P], **extra)

g6 = lambda s: nx.from_graph6_bytes(s)
mt12 = g6(b"K?opuIu\\fQZG")                                             # 5-regular, minimally 2-tough, 12 vertices
bowtie = nx.Graph([(0, 1), (0, 2), (1, 2), (0, 3), (0, 4), (3, 4)])
tree = nx.Graph([(0, 1), (1, 2), (2, 3), (3, 4), (3, 5)])
comb = nx.Graph([(i, i + 1) for i in range(4)] + [(i, i + 5) for i in range(5)])
smith = g6(b"FEhf?"); ring = {v: (math.sin(math.pi * k / 3), math.cos(math.pi * k / 3)) for k, v in enumerate([0, 3, 1, 5, 2, 4])}
agf = g6(b"KJ?GY?B?[?o@")
median = nx.disjoint_union(nx.petersen_graph(), nx.convert_node_labels_to_integers(
    nx.cartesian_product(nx.complete_graph(4), nx.complete_graph(4))))   # Petersen graph and the 4 x 4 rook's graph
mpos = {k: (1.4 * math.cos(math.radians(90 - 72 * k)), -1.4 * math.sin(math.radians(90 - 72 * k))) for k in range(5)}
mpos.update({k + 5: (0.7 * math.cos(math.radians(90 - 72 * k)), -0.7 * math.sin(math.radians(90 - 72 * k))) for k in range(5)})
mpos.update({10 + 4 * i + j: (2.4 + 0.95 * j, -1.42 + 0.95 * i) for i in range(4) for j in range(4)})
# Pictures for the results that others published first (registry/findings.yaml, pic:)
p4 = nx.path_graph(4)
friend = nx.Graph([(0, a) for a in range(1, 9)] + [(2 * i + 1, 2 * i + 2) for i in range(4)])   # friendship graph F_4
fpos = {0: (0, 0), **{1 + k: (math.cos(math.radians(22.5 + 45 * k)), math.sin(math.radians(22.5 + 45 * k))) for k in range(8)}}
def arms(*X, at=0):
    """T(X): a centre with arms of X_i - 1 vertices, vertices numbered from at."""
    E, c = [], at + 1
    for a in X:
        p = at
        for _ in range(a - 1): E.append((p, c)); p = c; c += 1
    return E
spider = nx.Graph(arms(6, 3, 3) + arms(5, 5, 2, at=10))   # T(6,3,3) and T(5,5,2), order 10
spos = {0: (0, 0), **{k: (k, 0) for k in range(1, 6)}, 6: (-.7, .7), 7: (-1.4, 1.4), 8: (-.7, -.7), 9: (-1.4, -1.4),
        10: (0, -3.4), 11: (1, -3.4), 12: (2, -3.4), 13: (3, -3.4), 14: (4, -3.4), 15: (-1, -3.4), 16: (-2, -3.4), 17: (-3, -3.4), 18: (-4, -3.4), 19: (0, -2.4)}
gp = nx.Graph([(i, (i + 1) % 9) for i in range(9)] + [(i, 9 + i) for i in range(9)] + [(9 + i, 9 + (i + 2) % 9) for i in range(9)])  # GP(9,2)
gpos = {i: (math.sin(2 * math.pi * i / 9), math.cos(2 * math.pi * i / 9)) for i in range(9)}
gpos.update({9 + i: (.55 * math.sin(2 * math.pi * i / 9), .55 * math.cos(2 * math.pi * i / 9)) for i in range(9)})
def tiling(path):
    """The 73 parts of the triangle of side 23 (verify/results/triangular), each cell coloured so touching parts differ."""
    L = [l for l in open(os.path.join(ROOT, path)).read().split("\n") if l.strip()]; n = int(L[0])
    part = {tuple(map(int, q.split(","))): k for k, l in enumerate(L[1:]) for q in l.split()}
    nb = lambda r, c: [(r, c - 1), (r, c + 1), (r + 1, c + 1) if c % 2 == 0 else (r - 1, c - 1)]
    touch = {k: set() for k in range(len(L) - 1)}
    for (r, c), k in part.items():
        for q in nb(r, c):
            if q in part and part[q] != k: touch[k].add(part[q])
    col = {}
    for k in sorted(touch, key=lambda k: -len(touch[k])): col[k] = min(set(range(5)) - {col[j] for j in touch[k] if j in col})
    return dict(tri=n, col=[col[part[(r, c)]] for r in range(n) for c in range(2 * r + 1)])
zomb = nx.Graph([(0, 1), (1, 2), (2, 0), (3, 0), (3, 1), (4, 0), (4, 3), (5, 1), (5, 3), (6, 1), (6, 2), (7, 1), (7, 6),
                 (8, 2), (8, 6), (9, 2), (9, 0), (10, 2), (10, 9), (11, 0), (11, 9)])   # 12-vertex chordal graph (pranprann)
row, ca = [0] * 30 + [1] + [0] * 30, []
for t in range(10):                                        # rule 137 from one cell (A267514), middle 21 columns shown
    ca += [[x - 20, t] for x, c in enumerate(row) if c and 20 <= x <= 40]
    row = [(137 >> (4 * row[x - 1] + 2 * row[x] + row[(x + 1) % 61])) & 1 for x in range(61)]
kk7 = nx.disjoint_union(nx.complete_graph(7), nx.complete_graph(7)); kk7.add_edge(0, 7)   # two K7 joined by an edge
kpos = {**{i: (-1.25 - math.cos(2 * math.pi * i / 7), math.sin(2 * math.pi * i / 7)) for i in range(7)},
        **{7 + i: (1.25 + math.cos(2 * math.pi * i / 7), math.sin(2 * math.pi * i / 7)) for i in range(7)}}
c6 = nx.Graph(); cs = [[0, 1], [2], [3, 4], [5], [6, 7], [8]]          # C6 with positions 0, 2, 4 doubled
for i in range(6):
    c6.add_edges_from(itertools.combinations(cs[i], 2)); c6.add_edges_from((a, b) for a in cs[i] for b in cs[(i + 1) % 6])
cpos = {}
for i in range(6):
    for j, v in enumerate(cs[i]):
        t = math.radians(90 - 60 * i) + (0.24 if j else -0.24) * (len(cs[i]) == 2)
        cpos[v] = (math.cos(t), -math.sin(t))
tt7 = nx.Graph([(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (4, 6)])   # two triangles through a middle vertex
tpos = {0: (-1.9, .6), 1: (-1.9, -.6), 2: (-1, 0), 3: (0, 0), 4: (1, 0), 5: (1.9, .6), 6: (1.9, -.6)}
qpi10 = g6(b"ICQRDitlW")                                                   # q1 * pi = 18.017 > 18 on 10 vertices
qpos = {**{v: (math.cos(2 * math.pi * i / 6 + math.pi / 6), math.sin(2 * math.pi * i / 6 + math.pi / 6)) for i, v in enumerate([7, 9, 3, 5, 0, 8])},
        2: (1.9, 0), 6: (2.8, 0), 1: (3.7, 0), 4: (4.6, 0)}
dc87 = nx.path_graph(8); dpos = {i: (i * 0.55, 0) for i in range(8)}      # double comet, 5 and 4 leaves (shape of DC(8, 7))
for i in range(5):
    t = math.pi / 2 + math.pi * (i + 0.5) / 5; dc87.add_edge(0, 8 + i); dpos[8 + i] = (0.8 * math.cos(t), 0.8 * math.sin(t))
for i in range(4):
    t = -math.pi / 2 + math.pi * (i + 0.5) / 4; dc87.add_edge(7, 13 + i); dpos[13 + i] = (3.85 + 0.8 * math.cos(t), 0.8 * math.sin(t))
f9 = nx.complete_graph(6); f9.add_edges_from([(6, 0), (6, 1), (6, 2), (6, 3), (6, 7), (7, 8)])   # F_9, distance energy
f9pos = {**{v: (math.cos(math.pi / 3 * k + math.pi / 6), math.sin(math.pi / 3 * k + math.pi / 6)) for k, v in enumerate([0, 1, 4, 5, 2, 3])},
         6: (1.9, 0), 7: (2.8, 0), 8: (3.7, 0)}
skew = [[x, 0] for x in range(6, 15)] + [[x, 1] for x in range(8)]                                 # skew shape (15,8)/(6)

# Pictures for the remaining rows: the counterexample where there is one, otherwise the object the result is about
def side(*Gs, gap=1.2):
    """Several drawn graphs side by side: (graph, positions) pairs, shifted apart, relabelled in order."""
    H, P, x0 = nx.Graph(), {}, 0
    for G, pos in Gs:
        off = len(H); H.add_nodes_from(range(off, off + len(G))); H.add_edges_from((off + u, off + v) for u, v in G.edges())
        lo = min(pos[v][0] for v in G); P.update({off + v: (pos[v][0] - lo + x0, pos[v][1]) for v in G})
        x0 = max(P.values())[0] + gap
    return H, P
star = lambda k: (nx.star_graph(k), {0: (0, 0), **{i: (math.cos(2 * math.pi * i / k + math.pi / 2), math.sin(2 * math.pi * i / k + math.pi / 2)) for i in range(1, k + 1)}})
line = lambda k: (nx.path_graph(k), {i: (0.8 * i, 0) for i in range(k)})
gao, gaopos = side(star(4), line(5))                                        # S_5 and P_5, where ABC + RABC reverses
kite = nx.complete_graph(5); kite.add_edges_from([(4, 5), (5, 6), (6, 7), (7, 8)])   # Ki(9, 5)
kitepos = {**{i: (math.cos(2 * math.pi * i / 5), math.sin(2 * math.pi * i / 5)) for i in range(5)}, **{5 + j: (1.9 + 0.9 * j, 0) for j in range(4)}}
neck = nx.Graph(); npos = {}                                                 # R(5, 3) of the Cameron-Mol note
for i in range(3):
    neck.add_edges_from(e for e in itertools.combinations(range(5 * i, 5 * i + 5), 2) if e != (5 * i, 5 * i + 1))
    neck.add_edge(5 * i + 1, 5 * ((i + 1) % 3))
    c = math.radians(90 - 120 * i); u = (math.cos(c), math.sin(c)); w = (-u[1], u[0])
    for v, (r, s) in zip(range(5 * i, 5 * i + 5), [(0.95, 0.55), (0.95, -0.55), (1.55, 0.42), (1.55, -0.42), (2.15, 0)]):
        npos[v] = (r * u[0] + s * w[0], -(r * u[1] + s * w[1]))
assert nx.is_isomorphic(neck, g6(b"N?`CQGoa``TOPSTOED?"))
k13, p4b = side(star(3), line(4))                                           # K_{1,3} and P_4, Conjecture 5.3
split = nx.Graph([(a, b) for a in range(3) for b in range(a + 1, 8)])       # S_{8,5}: a triangle joined to 5 vertices
splitpos = {0: (-0.9, 0.9), 1: (0, 1.2), 2: (0.9, 0.9), **{3 + j: (-1.6 + 0.8 * j, -0.8) for j in range(5)}}
odd7 = line(7)
q8 = nx.Graph(); Q8 = ["1", "i", "j", "k", "-1", "-i", "-j", "-k"]           # Cayley graph of Q8 on i and j
mul = {("i", "i"): "-1", ("i", "j"): "k", ("j", "i"): "-k", ("j", "j"): "-1", ("k", "i"): "j", ("k", "j"): "-i"}
def qm(a, b):
    s = a.startswith("-"); a = a.lstrip("-")
    r = b if a == "1" else mul[(a, b)]
    return ("-" + r).replace("--", "") if s else r
for a in Q8:
    for b in "ij": q8.add_edge(Q8.index(a), Q8.index(qm(a, b)))
cyc, cpos2 = side((nx.cycle_graph(3), {i: (math.cos(2 * math.pi * i / 3 + math.pi / 2), math.sin(2 * math.pi * i / 3 + math.pi / 2)) for i in range(3)}),
                  (nx.cycle_graph(5), {i: (1.15 * math.cos(2 * math.pi * i / 5 + math.pi / 2), 1.15 * math.sin(2 * math.pi * i / 5 + math.pi / 2)) for i in range(5)}))
wheel = nx.wheel_graph(7); wpos = {0: (0, 0), **{i: (math.cos(math.pi * i / 3), math.sin(math.pi * i / 3)) for i in range(1, 7)}}
deg4 = nx.Graph(arms(3, 3, 2, 4)); d4pos = {0: (0, 0), 1: (1, 0), 2: (2, 0), 3: (0, 1), 4: (0, 2), 5: (-1, 0), 6: (0, -1), 7: (0, -2), 8: (0, -3)}
pet = nx.petersen_graph(); ppos = {k: (math.cos(math.radians(90 + 72 * k)), math.sin(math.radians(90 + 72 * k))) for k in range(5)}
ppos.update({k + 5: (0.5 * math.cos(math.radians(90 + 72 * k)), 0.5 * math.sin(math.radians(90 + 72 * k))) for k in range(5)})
cube = nx.hypercube_graph(3); cube = nx.convert_node_labels_to_integers(cube, ordering="sorted")
cubepos = {v: (b[0] + 0.45 * b[2], b[1] + 0.35 * b[2]) for v, b in enumerate(sorted(itertools.product((0, 1), repeat=3)))}
ferrers = lambda shape: [[x, y] for y, r in enumerate(shape) for x in range(r)]
primes = [p for p in range(2, 400) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
NAMED = dict(
    bowtie=named(bowtie, {0: (0, 0), 1: (-1, .6), 2: (-1, -.6), 3: (1, .6), 4: (1, -.6)}),
    tree=named(tree, {0: (0, 0), 1: (1, 0), 2: (2, 0), 3: (3, 0), 4: (3.8, .7), 5: (3.8, -.7)}),
    comb=named(comb, {**{i: (i, 0) for i in range(5)}, **{i + 5: (i, -1) for i in range(5)}}),
    smith=named(smith, {**ring, 6: (0, 0)}),
    wowii=named(g6(b"K_??ww[XJNNd")), wocjan=named(g6(b"KCOapYS^Txzr")), agf=named(agf, nx.kamada_kawai_layout(agf)), median=named(median, mpos),
    p4=named(p4, {i: (i, 0) for i in range(4)}), wow154=named(g6(b"WqC`A?SC__A?@G@C?`?GG?g?AO?CO?CG?@_??S??AO??G_?")),
    wow308=named(g6(b"L~]?Y?@G??a??@")), friend=named(friend, fpos), spider=named(spider, spos), gp92=named(gp, gpos),
    trigrid=tiling("verify/results/triangular/T23_73.txt"), zombie21=named(zomb), ca137=dict(cells=ca), skew=dict(cells=skew),
    tower=dict(dots=120, cols=20, mark=[18, 78]), kk7=named(kk7, kpos), c6dbl=named(c6, cpos), tt7=named(tt7, tpos), qpi10=named(qpi10, qpos), dc87=named(dc87, dpos), f9=named(f9, f9pos), gao=named(gao, gaopos), kite=named(kite, kitepos), cops13=named(g6(b"L?ABEagE`gH``c")), necklace=named(neck, npos),
    cubic30=named(g6(b"]^??W]GP?????B?B_??????K??w?p??G_?????????@_??F????????????W???F???W_?_?P?")), lap10=named(g6(b"I??E@_Ki?")),
    zombie22=named(g6(b"H?bB@`S")), zumk=dict(dots=730, cols=40, mark=[174, 457, 599, 720]), path7=named(*odd7), k13p4=named(k13, p4b),
    split85=named(split, splitpos), star5=named(*star(5)), wow7=dict(dots=141, cols=20, mark=[18, 43, 97, 112, 118, 136]),
    oeis2=dict(dots=120, cols=20, mark=[1, 2, 3, 4, 7, 10, 58]), q8=named(q8), rgood=dict(dots=400, cols=25, mark=[p - 1 for p in primes if 61 <= p <= 397]),
    cycles=named(cyc, cpos2), ferrers=dict(cells=ferrers([6, 5, 3, 3, 1])), cube=named(cube, cubepos), deg4=named(deg4, d4pos),
    petersen=named(pet, ppos), c2n=dict(dots=51, cols=10, mark=list(range(29, 51))), overpart=dict(cells=ferrers([5, 4, 4, 2, 1])), wheel=named(wheel, wpos),
    mtough12=named(mt12, nx.circular_layout(mt12)))
with open(os.path.join(ROOT, "site", "data.js"), "w", encoding="utf8", newline="\n") as f:
    f.write("// Written by docs/figures/make_site_data.py\nconst NAMED = " + json.dumps(NAMED, separators=(",", ":")) + ";\n")
print(", ".join(NAMED))
