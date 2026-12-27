"""Mean subtree order under edge addition, arXiv 1911.05794 Conjecture 1.2: every connected non-complete graph G has a
non-edge uv with mu(G + uv) > mu(G). margin(A) returns max over non-edges of mu(G + uv) - mu(G) and mu(G).

Every subtree of G is a spanning tree of G[S] for its vertex set S, so mu(G) = sum |S| tau(G[S]) / sum tau(G[S]) over
all subsets S (tau: number of spanning trees, by the matrix-tree theorem). Adding uv changes only the S containing u and v.
Floating point (determinants rounded to integers), so it is practical to about 16 vertices.

    python src/subtree/near_complete.py NMAX     # K_n minus a sparse graph H, the closest cases at small n
"""
import numpy as np, itertools, networkx as nx
def subset_tau(A):
    n=len(A); N=1<<n
    idx=np.arange(N); pc=np.array([bin(i).count('1') for i in range(N)])
    tau=np.zeros(N)
    bits=((idx[:,None]>>np.arange(n))&1).astype(bool)
    for k in range(1,n+1):
        Ss=np.flatnonzero(pc==k)
        if k==1: tau[Ss]=1; continue
        V=np.array([np.flatnonzero(bits[s]) for s in Ss])     # (#, k)
        sub=A[V[:,:,None],V[:,None,:]].astype(float)            # (#,k,k)
        L=np.einsum('bij->bi',sub)[:,:,None]*np.eye(k)-sub
        tau[Ss]=np.round(np.linalg.det(L[:,1:,1:]))
    return tau, pc, bits
def margin(A):
    n=len(A); tau,pc,bits=subset_tau(A); a=tau.sum(); b=(tau*pc).sum(); mu=b/a; best=(-9,None)
    for u,v in itertools.combinations(range(n),2):
        if A[u,v]: continue
        B=A.copy(); B[u,v]=B[v,u]=1
        Ss=np.flatnonzero(bits[:,u]&bits[:,v])
        # tau of B[S] for these S
        k_groups={}
        d=np.zeros(len(Ss))
        for k in set(pc[Ss]):
            sel=np.flatnonzero(pc[Ss]==k); S=Ss[sel]
            V=np.array([np.flatnonzero(bits[s]) for s in S]); sub=B[V[:,:,None],V[:,None,:]].astype(float)
            L=np.einsum('bij->bi',sub)[:,:,None]*np.eye(k)-sub
            d[sel]=np.round(np.linalg.det(L[:,1:,1:]))-tau[S]
        p=a+d.sum(); q=b+(d*pc[Ss]).sum(); g=q/p-mu
        if g>best[0]: best=(g,(u,v))
    return best[0], mu
FAMILIES = {
    "perfect matching": lambda n: [(2 * i, 2 * i + 1) for i in range(n // 2)],
    "one edge": lambda n: [(0, 1)],
    "two disjoint edges": lambda n: [(0, 1), (2, 3)],
    "path P3": lambda n: [(0, 1), (1, 2)],
    "triangle": lambda n: [(0, 1), (1, 2), (0, 2)],
    "star K_{1,3}": lambda n: [(0, 1), (0, 2), (0, 3)],
    "matching on half the vertices": lambda n: [(2 * i, 2 * i + 1) for i in range(n // 4)],
    "Hamilton cycle": lambda n: [(i, (i + 1) % n) for i in range(n)],
    "Hamilton path": lambda n: [(i, i + 1) for i in range(n - 1)],
    "clique on half the vertices": lambda n: [(i, j) for i in range(n // 2) for j in range(i)],
    "disjoint triangles": lambda n: [e for t in range(n // 3) for e in [(3 * t, 3 * t + 1), (3 * t + 1, 3 * t + 2), (3 * t, 3 * t + 2)]],
}

if __name__ == "__main__":
    import sys
    for n in range(6, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 15):
        rows = []
        for name, f in FAMILIES.items():
            A = np.ones((n, n), dtype=np.int64) - np.eye(n, dtype=np.int64)
            for u, v in f(n): A[u, v] = A[v, u] = 0
            if nx.is_connected(nx.from_numpy_array(A)): rows.append((margin(A)[0], name))
        rows.sort()
        print(n, "; ".join("%s %.3e" % (nm, g) for g, nm in rows[:3]), flush=True)
