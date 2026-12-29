"""Two triangles joined by a path against the path-complete graph with the same n and m = n + 1 (Belhaiza et al. 2005,
Conjecture 1.1). Prints both algebraic connectivities and their difference for 7 <= n <= 40."""
import numpy as np


def alg(n, E):
    L = np.zeros((n, n))
    for a, b in E: L[a, b] = L[b, a] = -1; L[a, a] += 1; L[b, b] += 1
    return np.linalg.eigvalsh(L)[1]


for n in range(7, 41):
    tt = [(0, 1), (1, 2), (0, 2), (n - 3, n - 2), (n - 2, n - 1), (n - 3, n - 1)] + [(i, i + 1) for i in range(2, n - 3)]
    # path-complete with m = n + 1: t = n - 3, p = 2, i.e. a triangle {0,1,2}, path 0, 3, 4, ..., n-1, and edge 3-1
    pc = [(0, 1), (1, 2), (0, 2), (0, 3), (3, 1)] + [(i, i + 1) for i in range(3, n - 1)]
    assert len(tt) == len(pc) == n + 1
    a, b = alg(n, tt), alg(n, pc)
    print(n, '%.9f %.9f %.3e' % (a, b, b - a), 'two triangles lower' if a < b - 1e-12 else 'NOT LOWER')
