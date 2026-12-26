"""Lew's conjecture (arXiv 2508.04209, Conjecture 1.5): for a simplicial complex X, 1 <= r <= dim X, k >= 1,
    sum of the k largest eigenvalues of L_{r-1}^+(X)  <=  f_r(X) + C(k,2) + r k.
r = 1 is Brouwer's conjecture. Only the r-faces matter: the nonzero spectrum of L_{r-1}^+ = d_r d_r^T equals that of
L_r^- = d_r^T d_r, an f_r x f_r matrix with r+1 on the diagonal and +-1 for r-faces sharing an (r-1)-face."""
import itertools, numpy as np
from math import comb

def sign_in(face, sub):              # sign of sub = face minus one vertex in the boundary of face
    i = [v for v in face if v not in sub][0]; return (-1) ** face.index(i)

def boundary(faces):                 # d_r as a dict ridge -> {face index: sign}; faces are sorted tuples
    col = {}
    for j, f in enumerate(faces):
        for i in range(len(f)):
            ridge = f[:i] + f[i+1:]; col.setdefault(ridge, {})[j] = (-1) ** i
    return col

def down_lap(faces):
    m = len(faces); r1 = len(faces[0]); M = np.eye(m) * r1
    for ridge, d in boundary(faces).items():
        items = list(d.items())
        for (a, sa), (b, sb) in itertools.combinations(items, 2):
            M[a, b] += sa * sb; M[b, a] += sa * sb
    return M

def slacks(faces):
    """min over k of f_r + C(k,2) + r k - (top-k sum), with the minimising k."""
    m = len(faces); r = len(faces[0]) - 1
    ev = np.sort(np.linalg.eigvalsh(down_lap(faces)))[::-1]; s = np.cumsum(ev)
    best = min((m + comb(k, 2) + r * k - s[k-1], k) for k in range(1, m + 1))
    return best

def join(graph_edges, nv, r):        # G * sigma with |sigma| = r - 1: r-faces e + sigma
    sig = tuple(range(nv, nv + r - 1)); return [tuple(sorted(e)) + sig for e in graph_edges]

def split_graph(k, b):               # Lew's Brouwer-extremal graph: clique A (k), B independent, all A-B edges
    A = range(k); B = range(k, k + b)
    return [(u, v) for u, v in itertools.combinations(range(k + b), 2) if not (u >= k and v >= k)], k + b

if __name__ == '__main__':
    import sys
    # 1. Controls: equality on joins of split graphs; Brouwer slack on the graph itself.
    for r in (2, 3):
        for k in range(1, 6):
            for b in range(1, 7):
                E, nv = split_graph(k, b); F = join(E, nv, r)
                ev = np.sort(np.linalg.eigvalsh(down_lap(F)))[::-1]
                sl = len(F) + comb(k, 2) + r * k - ev[:k].sum()
                assert abs(sl) < 1e-8, (r, k, b, sl)
    print('control: equality for every join of a split graph, r = 2, 3, k <= 5, b <= 6')
    # 2. First-order test at each equality complex: every r-face that could be added or removed.
    worst_add = worst_rem = None
    for r in (2, 3):
        for k in range(1, 7):
            for b in range(1, 9):
                E, nv = split_graph(k, b); F = join(E, nv, r); m = len(F)
                L = down_lap(F); w, V = np.linalg.eigh(L); idx = np.argsort(w)[::-1][:k]
                # project boundary vectors in ridge space: u_i = d x_i / sqrt(lam_i)
                bd = boundary(F); ridges = sorted(bd); rid = {q: i for i, q in enumerate(ridges)}
                D = np.zeros((len(ridges), m))
                for q, d in bd.items():
                    for j, s in d.items(): D[rid[q], j] = s
                U = D @ V[:, idx] / np.sqrt(w[idx])
                tot = nv + r - 1
                Fs = set(F)
                for f in itertools.combinations(range(tot + 1), r + 1):   # one spare vertex allowed
                    vec = np.zeros(len(ridges)); outside = 0.0
                    for i in range(r + 1):
                        q = f[:i] + f[i+1:]; s = (-1) ** i
                        if q in rid: vec[rid[q]] = s
                    p = float(((U.T @ vec) ** 2).sum())
                    if f in Fs:
                        if worst_rem is None or p < worst_rem[0]: worst_rem = (p, r, k, b, f)
                    else:
                        if worst_add is None or p > worst_add[0]: worst_add = (p, r, k, b, f)
    print('largest ||P_k d(tau)||^2 over faces that could be added (> 1 would break it):', worst_add)
    print('smallest over faces that could be removed (< 1 would break it):', worst_rem)
