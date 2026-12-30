"""Cameron and Mol (arXiv 1911.05794, Conjecture 1.2): does some missing edge raise the mean subtree order?

Exact count of the subtrees N and of their total order S by a frontier dynamic program over the edges, written
independently of cycle_square.cpp (Kirchhoff cofactors over vertex sets). For the square of the n-cycle the
frontier stays small, so n up to about 70 is quick. Adding the chord {0, d} raises the mean if and only if
D = (S' - S) N - S (N' - N) > 0.

    python src/subtree/frontier.py 22 28        # squares of cycles, every chord d = 3 .. n/2
    python src/subtree/frontier.py --controls   # brute force over edge sets on small graphs
"""
from fractions import Fraction
def subtree_NS(n, edges):
    edges=[tuple(sorted(e)) for e in edges]
    order=sorted(edges, key=lambda e:(max(e), min(e)))  # edges by their later end
    last={}
    for i,(u,v) in enumerate(order): last[u]=i; last[v]=i
    states={((),(),False):(1,0)}  # (frontier vertices tuple, labels tuple, done) -> (cnt, sumv)
    def canon(fv,lab):
        m={};out=[]
        for l in lab:
            if l==0: out.append(0)
            else:
                if l not in m: m[l]=len(m)+1
                out.append(m[l])
        return tuple(out)
    for i,(u,v) in enumerate(order):
        new={}
        def add(k,c,s):
            if k in new: a,b=new[k]; new[k]=(a+c,b+s)
            else: new[k]=(c,s)
        for (fv,lab,done),(c,s) in states.items():
            fv=list(fv); lab=list(lab)
            for w in (u,v):
                if w not in fv: fv.append(w); lab.append(0)
            iu,iv=fv.index(u),fv.index(v)
            for take in (0,1):
                L=lab[:]; d=done
                if take:
                    if d: continue
                    a,b=L[iu],L[iv]
                    if a==0 and b==0: nl=max(L+[0])+1; L[iu]=L[iv]=nl
                    elif a==0: L[iu]=b
                    elif b==0: L[iv]=a
                    elif a==b: continue
                    else: L=[a if x==b else x for x in L]
                F=fv[:]; ss=s; ok=True
                for w in (u,v):
                    if last[w]==i and w in F:
                        j=F.index(w); lw=L[j]
                        del F[j]; del L[j]
                        if lw:
                            ss+=c
                            if lw not in L:
                                if any(L): ok=False; break
                                d=True
                if ok: add((tuple(F),canon(F,L),d),c,ss)
        states=new
    N=n; S=n
    for (fv,lab,done),(c,s) in states.items():
        if done: N+=c; S+=s
    return N,S
def csq(n): return [(i,(i+1)%n) for i in range(n)]+[(i,(i+2)%n) for i in range(n)]


def controls():
    import itertools
    import networkx as nx
    def brute(n, E):
        N = S = n
        for k in range(1, len(E) + 1):
            for sub in itertools.combinations(E, k):
                G = nx.Graph(list(sub))
                if nx.is_tree(G):
                    N += 1; S += G.number_of_nodes()
        return N, S
    for n in (6, 7, 8):
        E = csq(n)
        assert subtree_NS(n, E) == brute(n, E), n
        assert subtree_NS(n, E + [(0, 3)]) == brute(n, E + [(0, 3)]), n
    E = list(nx.petersen_graph().edges())
    assert subtree_NS(10, E) == brute(10, E)
    print("controls OK: squares of C6, C7, C8 with and without a chord, and the Petersen graph")


def scan(lo, hi):
    from fractions import Fraction
    for n in range(lo, hi + 1):
        E = csq(n); N, S = subtree_NS(n, E); best = None; raisers = []
        for d in range(3, n // 2 + 1):
            N2, S2 = subtree_NS(n, E + [(0, d)]); D = (S2 - S) * N - S * (N2 - N)
            r = Fraction(D, N * N2)
            if best is None or r > best[1]: best = (d, r)
            if D > 0: raisers.append(d)
        verdict = "counterexample" if not raisers else "raised by d = %s" % raisers
        print(n, "N", N, "S", S, verdict, "closest d", best[0], "gap %.6e" % float(best[1]), flush=True)


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--controls"]:
        controls()
    else:
        scan(int(sys.argv[1]), int(sys.argv[2]))
