# Aouchiche-Hansen conjectures 3.2/3.3 (AGX after 15 years, G-2013-12): average distance vs minimum degree
import sys
from fractions import Fraction as F
from collections import deque
import itertools

def graph_a(q, d):
    # q copies of K_{d+1}; remove u_i v_i from copies 2..q-1; add v_i u_{i+1}, u u_2, v_{q-1} v
    n = q*(d+1)
    adj = [set() for _ in range(n)]
    def add(a,b): adj[a].add(b); adj[b].add(a)
    def rem(a,b): adj[a].discard(b); adj[b].discard(a)
    base = lambda i: (i-1)*(d+1)
    for i in range(1,q+1):
        for a,b in itertools.combinations(range(base(i),base(i)+d+1),2): add(a,b)
    if q == 2:
        add(base(1), base(2)); return adj
    u_ = {}; v_ = {}
    for i in range(2,q):
        u_[i] = base(i); v_[i] = base(i)+1; rem(u_[i], v_[i])
    for i in range(2,q-1): add(v_[i], u_[i+1])
    add(base(1), u_[2]); add(v_[q-1], base(q))
    return adj

def graph_b(q, d):
    # as (a) with K^1 and K^q replaced by H: K_{d+2} on w1..w_{d+2} minus w1w2, w1w3, w_i w_{i+1} for i=4,6,...,p+1
    p = d if d % 2 == 0 else d+1
    def H():
        e = set(itertools.combinations(range(d+2),2))
        e.discard((0,1)); e.discard((0,2))
        for i in range(4, p+2, 2):  # w_i w_{i+1}, 1-based i -> 0-based i-1, i
            e.discard((i-1, i))
        return e
    sizes = [d+2] + [d+1]*(q-2) + [d+2]
    offs = [0]
    for s in sizes: offs.append(offs[-1]+s)
    n = offs[-1]
    adj = [set() for _ in range(n)]
    def add(a,b): adj[a].add(b); adj[b].add(a)
    def rem(a,b): adj[a].discard(b); adj[b].discard(a)
    for idx in (0, q-1):
        for a,b in H(): add(offs[idx]+a, offs[idx]+b)
    for i in range(1, q-1):
        for a,b in itertools.combinations(range(offs[i], offs[i]+d+1),2): add(a,b)
    u1 = offs[0]; vq = offs[q-1]   # w1 of each H
    if q == 2:
        add(u1, vq); return adj
    for i in range(1, q-1):
        rem(offs[i], offs[i]+1)
    for i in range(1, q-2): add(offs[i]+1, offs[i+1])
    add(u1, offs[1]); add(offs[q-2]+1, vq)
    return adj

def avgdist(adj):
    n = len(adj); tot = 0
    for s in range(n):
        dist = [-1]*n; dist[s] = 0; dq = deque([s])
        while dq:
            x = dq.popleft()
            for y in adj[x]:
                if dist[y] < 0: dist[y] = dist[x]+1; dq.append(y)
        assert min(dist) >= 0
        tot += sum(dist)
    return F(tot, n*(n-1))

def B2(n,d): return F(n+1,d+1) - F(4*d,n) + F(4*d*d-d-2,(d+1)*(n-1))
def B3(n,d): return F(n+1,d+1) - F(2*d*d-14*d+36,n) + F(12*d*d-75*d+150,(d+1)*(n-1))

for d in range(3, 13):
    for q in range(2, 7):
        A = graph_a(q,d); n = len(A); la = avgdist(A); md = min(len(s) for s in A)
        Bb = graph_b(q,d); nb = len(Bb); lb = avgdist(Bb); mdb = min(len(s) for s in Bb)
        print(f"d={d} q={q} (a) n={n} mindeg={md} l={float(la):.6f} l-B2={float(la-B2(n,d)):+.2e} l-B3={float(la-B3(n,d)):+.2e} | (b) n={nb} mindeg={mdb} l-B3={float(lb-B3(nb,d)):+.2e}")
