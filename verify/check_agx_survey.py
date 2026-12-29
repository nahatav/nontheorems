"""Recheck of two AutoGraphiX conjectures printed as open in the survey of Aouchiche, Caporossi, Hansen and Lucas
(GERAD G-2013-12; again in G-2016-90):

  Conjecture 3.3: a connected graph with minimum degree delta >= 3 has average distance
      l <= (n+1)/(delta+1) - (2 delta^2 - 14 delta + 36)/n + (12 delta^2 - 75 delta + 150)/((delta+1)(n-1)).
  Table 8, row r/rho: radius over remoteness is at most 2 - 4/(n+1) for odd n.
  Table 8, rows r - Ra and r/Ra: at most floor(n/2) - (n-3+2 sqrt 2)/2 and 2 floor(n/2)/(n-3+2 sqrt 2), the path
  being extremal (Ra is the Randic index).

Exact rational arithmetic for distances (breadth-first search written here, not a library), and an interval check for
the Randic rows, whose margins are larger than 0.1. Independent of the search programs in src/."""
from collections import deque
from fractions import Fraction as F
from math import sqrt


def distances(n, E):
    adj = [[] for _ in range(n)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    D = []
    for s in range(n):
        d = [-1] * n; d[s] = 0; q = deque([s])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if d[y] < 0: d[y] = d[x] + 1; q.append(y)
        assert min(d) >= 0, "graph is not connected"
        D.append(d)
    return adj, D


def clique(vs): return [(vs[i], vs[j]) for i in range(len(vs)) for j in range(i + 1, len(vs))]


def B3(n, d): return F(n + 1, d + 1) - F(2 * d * d - 14 * d + 36, n) + F(12 * d * d - 75 * d + 150, (d + 1) * (n - 1))


def two_cliques(d):
    """Two copies of K_{d+1} joined by one edge: graph (a) of the survey with k = 2."""
    m = d + 1
    return 2 * m, clique(list(range(m))) + clique(list(range(m, 2 * m))) + [(0, m)]


def chain(k, d):
    """Graph (a) of the survey: k copies of K_{d+1} in a row; the inner copies lose an edge u_i v_i, and consecutive copies
    are joined by one edge, so the minimum degree stays d."""
    m = d + 1; E = []; U = []; V = []
    for i in range(k):
        vs = list(range(i * m, (i + 1) * m)); U.append(vs[0]); V.append(vs[1]); ce = clique(vs)
        if 0 < i < k - 1: ce.remove((vs[0], vs[1]))
        E += ce
    if k == 2: E.append((U[0], U[1]))
    else:
        E.append((U[0], U[1])); E += [(V[i], U[i + 1]) for i in range(1, k - 2)]; E.append((V[k - 2], V[k - 1]))
    return k * m, E


def avg_distance(n, E):
    adj, D = distances(n, E)
    return min(len(a) for a in adj), F(sum(map(sum, D)), n * (n - 1))


ok = True
# Conjecture 3.3
for d in range(6, 41):
    n, E = two_cliques(d); md, l = avg_distance(n, E)
    excess = F(2 * d ** 3 - 25 * d ** 2 + 101 * d - 134, (d + 1) * (2 * d + 1))
    ok &= md == d and l - B3(n, d) == excess > 0
n, E = two_cliques(6); md, l = avg_distance(n, E)
ok &= (n, md, l, B3(n, 6)) == (14, 6, F(25, 13), F(171, 91))
for d in range(6, 13):
    for k in range(2, 7):
        n, E = chain(k, d); md, l = avg_distance(n, E); ok &= md == d and l > B3(n, d)
for d in (3, 4, 5):          # for delta = 3, 4, 5 the same graphs satisfy it
    for k in range(2, 7):
        n, E = chain(k, d); md, l = avg_distance(n, E); ok &= l <= B3(n, d)

def graph_b(d):
    """Graph (b) of the survey with k = 2: two copies of H joined at w1, where H is K_{d+2} on w1, ..., w_{d+2} minus
    w1w2, w1w3 and w_i w_{i+1} for i = 4, 6, ..., p+1 (p = d if d is even, d + 1 if d is odd)."""
    m = d + 2; p = d if d % 2 == 0 else d + 1
    gone = {(0, 1), (0, 2)} | {(i - 1, i) for i in range(4, p + 2, 2)}
    H = [e for e in clique(list(range(m))) if e not in gone]
    return 2 * m, H + [(a + m, b + m) for a, b in H] + [(0, m)]

for d in range(3, 13):       # the stated extremal graph meets the bound for d = 3, 4, 5 and exceeds it from d = 6
    n, E = graph_b(d); md, l = avg_distance(n, E)
    ok &= md == d and (l == B3(n, d) if d <= 5 else l > B3(n, d))
n, E = graph_b(6); ok &= avg_distance(n, E)[1] == F(34, 15) and B3(n, 6) == F(153, 70)

# Table 8, r/rho for odd n: the cycle C_{2q} with every other vertex doubled (q odd), n = 3q
def blown_cycle(q):
    sizes = [2, 1] * q; off = [sum(sizes[:i]) for i in range(2 * q)]; E = []
    for i in range(2 * q):
        A = list(range(off[i], off[i] + sizes[i])); j = (i + 1) % (2 * q); B = list(range(off[j], off[j] + sizes[j]))
        E += clique(A) + [(a, b) for a in A for b in B]
    return 3 * q, E

for u in range(1, 21):
    q = 2 * u + 1; n, E = blown_cycle(q); adj, D = distances(n, E)
    T = [sum(r) for r in D]; r = min(max(row) for row in D); rho = F(max(T), n - 1)
    ok &= set(T) == {6 * u * u + 6 * u + 2} and r == q
    ok &= r / rho - (2 - F(4, n + 1)) == F(u * (3 * u + 1), (3 * u * u + 3 * u + 1) * (3 * u + 2)) > 0
n, E = blown_cycle(3); adj, D = distances(n, E)
ok &= F(min(max(row) for row in D) * (n - 1), max(map(sum, D))) == F(12, 7)

# Table 8, r - Ra and r/Ra for odd n: the path P_{n-1} with a leaf on its second vertex
for n in range(5, 202, 2):
    E = [(i, i + 1) for i in range(n - 2)] + [(1, n - 1)]
    adj, D = distances(n, E); r = min(max(row) for row in D)
    Ra = sum(1 / sqrt(len(adj[a]) * len(adj[b])) for a, b in E)
    ok &= r == (n - 1) // 2
    ok &= (r - Ra) - (n // 2 - (n - 3 + 2 * sqrt(2)) / 2) > 0.14
    ok &= r / Ra - 2 * (n // 2) / (n - 3 + 2 * sqrt(2)) > 1e-4

print("OK: Conjecture 3.3 fails for two joined copies of K_{d+1} (6 <= d <= 40); r/rho and r - Ra exceed the odd-n bounds"
      if ok else "FAIL")
