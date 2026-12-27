"""Barrett-Evans-Hall-Kempton Conjecture 1 on twin blow-ups of small templates.

A template T (connected, diameter 3 or 4) has each vertex i replaced by a class of s_i vertices, either a clique or an
independent set; classes of adjacent template vertices are completely joined. The Laplacian spectrum of the blow-up is
the spectrum of the quotient Laplacian together with, for each class with s_i >= 2, the eigenvalue ext_i + c_i s_i
(multiplicity s_i - 1), where ext_i is the number of vertices in neighbouring classes. A blow-up keeps distances of at
least 1 between template vertices and puts twins at distance 1 or 2, so a class is far (eccentricity >= 3) exactly when
its template vertex is.

    python src/laplacian/bekh_blowup.py check      # compare with direct computation on 200 explicit graphs
    python src/laplacian/bekh_blowup.py random 7 90 12
    python src/laplacian/bekh_blowup.py climb 7 200 16
"""
import itertools, math, random, sys, time
import numpy as np, networkx as nx

def f(n, k):
    return (n - k + 1 - math.sqrt((n - k + 1) ** 2 - 4 * (n - 2 * k))) / 2

def margin(A, D, s, c):
    """lambda_2(blow-up) - f_n(k); also returns lambda_2, n, k."""
    t = len(s); ext = A @ s
    Q = np.diag(ext + c * (s - 1)).astype(float) - A * s[None, :] - np.diag(c * (s - 1))
    r = np.sqrt(s); S = (Q * r[:, None]) / r[None, :]; S = (S + S.T) / 2
    ev = list(np.linalg.eigvalsh(S)) + [ext[i] + c[i] * s[i] for i in range(t) if s[i] >= 2]
    ev.sort(); n = int(s.sum()); k = sum(int(s[i]) for i in range(t) if D[i].max() >= 3) / 2
    return ev[1] - f(n, k), ev[1], n, k

def templates(tmax):
    for T in nx.graph_atlas_g():
        t = T.number_of_nodes()
        if 4 <= t <= tmax and nx.is_connected(T) and nx.diameter(T) in (3, 4):
            yield (nx.to_graph6_bytes(T, header=False).decode().strip(), nx.to_numpy_array(T, dtype=np.int64),
                   np.array(nx.floyd_warshall_numpy(T)))

def explicit(T, s, c):
    G = nx.Graph(); cls = []; v = 0
    for i in range(len(s)): cls.append(range(v, v + s[i])); v += s[i]
    G.add_nodes_from(range(v))
    for i in range(len(s)):
        if c[i]: G.add_edges_from(itertools.combinations(cls[i], 2))
    for i, j in T.edges(): G.add_edges_from((a, b) for a in cls[i] for b in cls[j])
    return G

def check():
    rng = random.Random(5)
    for trial in range(200):
        T = nx.path_graph(4 + trial % 2); t = len(T)
        s = np.array([rng.randint(1, 4) for _ in range(t)]); c = np.array([rng.randint(0, 1) for _ in range(t)])
        _, l2, n, k = margin(nx.to_numpy_array(T, dtype=np.int64), np.array(nx.floyd_warshall_numpy(T)), s, c)
        G = explicit(T, s, c)
        l2d = np.sort(np.linalg.eigvalsh(nx.laplacian_matrix(G).toarray().astype(float)))[1]
        kd = sum(1 for v, e in nx.eccentricity(G).items() if e >= 3) / 2
        assert abs(l2d - l2) < 1e-8 and kd == k
    print("OK: quotient formula matches direct computation on 200 blow-ups")

def sizes(rng, t, n):
    s = np.diff([0] + sorted(rng.sample(range(1, n), t - 1)) + [n])
    return np.array([1 if rng.random() < 0.5 else v for v in s]) if rng.random() < 0.6 else s

def run_random(tmax, nmax, samples):
    rng = random.Random(7); cnt = 0; viol = []; near = (9, None); t0 = time.time()
    for g, A, D in templates(tmax):
        t = len(A)
        for c in itertools.product((0, 1), repeat=t):
            c = np.array(c)
            for _ in range(samples):
                s = sizes(rng, t, rng.randint(t, nmax)); mg, _, n, k = margin(A, D, s, c); cnt += 1
                if mg < -1e-9: viol.append((mg, g, tuple(s), tuple(c)))
                elif 1e-9 < mg < near[0]: near = (mg, (g, n, k, tuple(map(int, s)), tuple(map(int, c))))
    print(cnt, "blow-ups in %.0fs; violations:" % (time.time() - t0), len(viol), viol[:3])
    print("smallest positive margin:", near)

def climb(A, D, s, c, nmax):
    best = margin(A, D, s, c)[0]; t = len(s)
    while True:
        moves = []
        for i in range(t):
            for d in (1, -1, 5, -5):
                u = s.copy(); u[i] += d
                if u[i] >= 1 and u.sum() <= nmax: moves.append(u)
            for j in range(t):
                if i != j and s[i] > 1:
                    u = s.copy(); u[i] -= 1; u[j] += 1; moves.append(u)
        v, u = min(((margin(A, D, u, c)[0], tuple(u)) for u in moves))
        if v < best - 1e-13: best, s = v, np.array(u)
        else: return best, s

def run_climb(tmax, nmax, starts):
    rng = random.Random(11); out = []; t0 = time.time()
    for g, A, D in templates(tmax):
        t = len(A); cs = list(itertools.product((0, 1), repeat=t)); rng.shuffle(cs)
        for c in cs[:starts]:
            c = np.array(c); mg, s = climb(A, D, np.array([rng.randint(1, 15) for _ in range(t)]), c, nmax)
            _, _, n, k = margin(A, D, s, c)
            if mg < -1e-9: print("VIOLATION", mg, g, s, c)
            elif mg > 1e-9: out.append((mg, g, n, k, tuple(map(int, s)), tuple(map(int, c))))
    out.sort(); print("%.0fs" % (time.time() - t0))
    for r in out[:8]: print("%.3e %s n=%d k=%.1f sizes=%s clique=%s" % r)

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    if mode == "check": check()
    elif mode == "random": run_random(*map(int, sys.argv[2:5]))
    else: run_climb(*map(int, sys.argv[2:5]))
