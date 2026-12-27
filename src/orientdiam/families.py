"""Oriented diameter of chains of near-cliques, and of every degree-preserving edge switch of the tight ones.

Uses the SAT encoding of exact.py (CaDiCaL on PATH; run under WSL here). Families, for minimum degree d:
  linear k d  k blocks of d+1 vertices in a row: interior blocks are K_{d+1} minus two disjoint edges L1R1, L2R2, end
              blocks K_{d+1} minus one edge, and consecutive blocks are joined by R1-L1 and R2-L2. d-regular, Hamiltonian.
  cyclic k d  the paper's tight family: k copies of K_{d+1} minus an edge uv, v of each joined to u of the next.
Bound B = floor(3n/(d+1)). Each SAT answer is decoded and its diameter recomputed by BFS.

    python3 src/orientdiam/families.py chains
    python3 src/orientdiam/families.py switches      # 2-switches of cyclic chains, d = 4, 5
"""
import itertools, os, sys
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "exact.py")).read(); exec(src[:src.index("for line in sys.stdin")])

def linear_chain(k, d):
    E = set(); idx = lambda i, j: i * (d + 1) + j; ports = []
    for i in range(k):
        V = [idx(i, j) for j in range(d + 1)]; E |= set(itertools.combinations(V, 2))
        if i == 0: E.discard((V[0], V[1])); ports.append((None, None, V[0], V[1]))
        elif i == k - 1: E.discard((V[0], V[1])); ports.append((V[0], V[1], None, None))
        else: E -= {(V[0], V[2]), (V[1], V[3])}; ports.append((V[0], V[1], V[2], V[3]))
    for i in range(k - 1):
        E.add((ports[i][2], ports[i + 1][0])); E.add((ports[i][3], ports[i + 1][1]))
    return k * (d + 1), sorted(E)

def cyclic_chain(k, d):
    E = set(); idx = lambda i, j: i * (d + 1) + j
    for i in range(k):
        V = [idx(i, j) for j in range(d + 1)]; E |= set(itertools.combinations(V, 2)); E.discard((V[0], V[1]))
    for i in range(k): E.add(tuple(sorted((idx(i, 1), idx((i + 1) % k, 0)))))
    return k * (d + 1), sorted(E)

def hamiltonian_bt(n, E):
    nb = [[] for _ in range(n)]
    for u, v in E: nb[u].append(v); nb[v].append(u)
    seen = [False] * n; seen[0] = True
    def go(v, c):
        if c == n: return 0 in nb[v]
        for w in sorted(nb[v], key=lambda w: len(nb[w])):
            if not seen[w]:
                seen[w] = True
                if go(w, c + 1): return True
                seen[w] = False
        return False
    return go(0, 1)

def od(n, E, B):
    D, best = B, None
    while D >= 1:
        o = solve(n, E, D)
        if o is None: break
        dm = diameter(n, o); assert dm is not None and dm <= D; best, D = dm, dm - 1
    return best                      # None means od > B

def chains():
    for d in (3, 4, 5):
        for name, f, ks in (("linear", linear_chain, range(2, 7)), ("cyclic", cyclic_chain, range(3, 6))):
            for k in ks:
                n, E = f(k, d)
                if n > 26 or (name == "cyclic" and n > 24): continue
                B = 3 * n // (d + 1); o = od(n, E, B)
                print(name, "d=%d k=%d n=%d B=%d od=%s hamiltonian=%s" % (d, k, n, B, o if o is not None else ">B",
                      hamiltonian_bt(n, E)), flush=True)

def switches():
    for d, k in ((4, 3), (4, 4), (5, 3), (5, 4)):
        n, E = cyclic_chain(k, d); S = set(E); B = 3 * n // (d + 1); seen = set(); hits = []; tight = 0; discon = 0
        for (a, b), (c, e) in itertools.combinations(E, 2):
            if len({a, b, c, e}) < 4: continue
            for f1, f2 in (((a, c), (b, e)), ((a, e), (b, c))):
                f1, f2 = tuple(sorted(f1)), tuple(sorted(f2))
                if f1 in S or f2 in S: continue
                F = tuple(sorted((S - {(a, b), (c, e)}) | {f1, f2}))
                if F in seen: continue
                seen.add(F)
                if solve(n, list(F), B) is None:
                    if hamiltonian_bt(n, F): hits.append(F)
                    else: discon += 1
                elif solve(n, list(F), B - 1) is None: tight += 1
        print("cyclic d=%d k=%d n=%d B=%d: %d switches; od > B and Hamiltonian: %d; od > B, not Hamiltonian: %d; od = B: %d"
              % (d, k, n, B, len(seen), len(hits), discon, tight), flush=True)
        for F in hits: print("  CANDIDATE", F)

if __name__ == "__main__":
    chains() if (sys.argv[1:] or ["chains"])[0] == "chains" else switches()
