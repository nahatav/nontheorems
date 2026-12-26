"""Independent check of verify/results/partitions_n_k.json: list all partitions of n into k parts as tuples (sympy), keep those whose set of parts is stored, test every pair."""
import json,sys,itertools as I
from sympy.utilities.iterables import partitions
for f in sys.argv[1:]:
    J=json.load(open(f));n,k=J['n'],J['k'];W={tuple(s) for s in J['supports']};P=[tuple(sorted(i for i,m in p.items() for _ in range(m))) for p in partitions(n,m=k) if sum(p.values())==k]
    assert len(set(P))==len(P) and all(sum(p)==n and len(p)==k for p in P);F=[p for p in P if tuple(sorted(set(p))) in W];star=sum(1 in p for p in P)
    ok=all(set(a)&set(b) for a,b in I.combinations(F,2));print(f'n={n} k={k}: {len(P)} partitions, star {star}, family {len(F)}, pairwise intersecting {ok}, larger than star {len(F)>star}; without a 1: {[p for p in F if 1 not in p]}')
