# For fixed n and m: minimum algebraic connectivity over all connected graphs (graph6 on stdin, from nauty-geng -c n m:m),
# compared with the path-complete graph(s) of Belhaiza et al. (2005) Definition 1.1.
import sys, numpy as np
n, m = int(sys.argv[1]), int(sys.argv[2])
iu = np.triu_indices(n, 1)
# graph6 bit order is column-wise upper triangle: (0,1),(0,2),(1,2),(0,3),...
pairs = [(i, j) for j in range(1, n) for i in range(j)]
I = np.array([p[0] for p in pairs]); J = np.array([p[1] for p in pairs]); nb = len(pairs)
def pc_list():
    out = []
    for t in range(1, n - 1):
        for p in range(1, n - t):
            if (n-t)*(n-t-1)//2 + p + t - 1 == m:
                k = n - t; A = np.zeros((n, n))
                A[:k, :k] = 1 - np.eye(k)
                path = [0] + list(range(k, n))
                for a, b in zip(path, path[1:]): A[a, b] = A[b, a] = 1
                for q in range(1, p): A[path[1], q] = A[q, path[1]] = 1
                out.append((t, p, np.linalg.eigvalsh(np.diag(A.sum(1)) - A)[1]))
    return out
best = 9.0; ties = []; cnt = 0
def flush(lines):
    global best, ties, cnt
    if not lines: return
    raw = np.frombuffer(b''.join(l[1:1 + (nb + 5)//6] for l in lines), dtype=np.uint8).reshape(len(lines), -1) - 63
    bits = np.unpackbits(raw[:, :, None], axis=2)[:, :, 2:].reshape(len(lines), -1)[:, :nb].astype(float)
    A = np.zeros((len(lines), n, n)); A[:, I, J] = bits; A[:, J, I] = bits
    L = -A; L[:, range(n), range(n)] = A.sum(2)
    a = np.linalg.eigvalsh(L)[:, 1]
    k = a.argmin(); cnt += len(lines)
    if a[k] < best - 1e-9: best = a[k]; ties = [lines[i].strip().decode() for i in np.where(a < a[k] + 1e-9)[0]]
    elif a[k] < best + 1e-9: ties += [lines[i].strip().decode() for i in np.where(a < best + 1e-9)[0]]
buf = []
for line in sys.stdin.buffer:
    buf.append(line)
    if len(buf) == 50000: flush(buf); buf = []
flush(buf)
pcs = pc_list(); pcmin = min(x[2] for x in pcs) if pcs else None
verdict = 'n/a (K_n)' if pcmin is None else ('FAIL' if best < pcmin - 1e-9 else ('TIE' if len(ties) > len(pcs) else 'ok'))
print(n, m, 'graphs', cnt, 'min %.9f' % best, 'minimisers', ties[:4], 'PC', [(t, p, round(v, 9)) for t, p, v in pcs], verdict, flush=True)
