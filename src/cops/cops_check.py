"""Independent check of cops.c: attacking-robber and classic game values by an explicit game graph and attractor
computation (written separately, different state encoding: ordered cop tuples, with None for removed cops).
usage: cops_check.py k attack < graphs.g6   prints graph6 and whether k cops win"""
import sys, itertools, networkx as nx
from collections import defaultdict
def cops_win(G, k, attack):
    V = list(G.nodes()); N = {v: [v] + list(G[v]) for v in V}
    # states: (cops tuple with None for removed, robber, turn) turn 0 = cops to move, 1 = robber to move
    cop_tuples = list(itertools.product(V + [None], repeat=k))
    def norm(t): return tuple(sorted(t, key=lambda x: (x is None, x)))
    cop_tuples = sorted(set(norm(t) for t in cop_tuples), key=str)
    succ = {}; pred = defaultdict(list); win = set()
    for C in cop_tuples:
        alive = [c for c in C if c is not None]
        for r in V:
            if r in alive: win.add((C, r, 0)); win.add((C, r, 1)); continue
            if not alive: succ[(C, r, 0)] = []; succ[(C, r, 1)] = []; continue
            # cops to move
            moves = set()
            for choice in itertools.product(*[N[c] for c in alive]):
                moves.add((norm(tuple(choice) + (None,) * (k - len(alive))), r, 1))
            succ[(C, r, 0)] = list(moves)
            # robber to move
            rm = []
            for w in N[r]:
                if w in alive:
                    if not attack: continue
                    lst = list(alive); lst.remove(w)
                    rm.append((norm(tuple(lst) + (None,) * (k - len(lst))), w, 0))
                else: rm.append((C, w, 0))
            succ[(C, r, 1)] = rm
    for s, L in succ.items():
        for t in L: pred[t].append(s)
    # attractor for cops
    cnt = {s: len(L) for s, L in succ.items()}
    stack = list(win)
    while stack:
        t = stack.pop()
        for s in pred[t]:
            if s in win: continue
            if s[2] == 0: win.add(s); stack.append(s)
            else:
                cnt[s] -= 1
                if cnt[s] == 0: win.add(s); stack.append(s)
    for C in itertools.combinations_with_replacement(V, k):
        C = norm(C)
        if all((C, r, 0) in win for r in V if r not in C): return True
    return False
if __name__ == "__main__":
    k, attack = int(sys.argv[1]), int(sys.argv[2])
    for line in sys.stdin:
        line = line.strip()
        if not line: continue
        G = nx.from_graph6_bytes(line.encode()); print(line, cops_win(G, k, attack), flush=True)
