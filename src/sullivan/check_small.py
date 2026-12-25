"""Independent check of Sullivan's conjecture on all labelled orientations of all graphs with n <= 5 vertices.
usage: python src/sullivan/check_small.py N"""
import itertools, sys
n = int(sys.argv[1]); pairs = list(itertools.combinations(range(n), 2)); seen = 0; bad = 0
for mask in itertools.product((0, 1, 2), repeat=len(pairs)):      # 0 no edge, 1 i->j, 2 j->i
    out = [set() for _ in range(n)]; inn = [set() for _ in range(n)]
    for (i, j), c in zip(pairs, mask):
        if c == 1: out[i].add(j); inn[j].add(i)
        elif c == 2: out[j].add(i); inn[i].add(j)
    seen += 1
    if not any(len(set().union(*[out[u] for u in out[v]]) - out[v] - {v}) >= len(inn[v]) for v in range(n)): bad += 1
print(f"n={n}: {seen} labelled oriented graphs, {bad} with no Sullivan vertex")
