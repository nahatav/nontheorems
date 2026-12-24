"""WOWII 425e from first principles (no libraries). Usage: check_425e.py GRAPH6...
Claim: i(G) <= 4|Tmin(G)| + |E(G[D])|, D = neighbour dominators (v with N[u] subset N[v] for some u != v)."""
import sys
from itertools import combinations as C
def parse(s):
    n=ord(s[0])-63;b=[(ord(c)-63)>>k&1 for c in s[1:] for k in range(5,-1,-1)];A=[set() for _ in range(n)];p=0
    for j in range(n):
        for i in range(j):
            if b[p]:A[i].add(j);A[j].add(i)
            p+=1
    return A
for s in sys.argv[1:]:
    A=parse(s);n=len(A);V=range(n);seen={0};q=[0]
    for u in q:
        for w in A[u]-seen:seen.add(w);q.append(w)
    T=[sum(1 for a,b in C(sorted(A[v]),2) if b in A[a]) for v in V];tm=min(T);cnt=T.count(tm)
    N=[A[v]|{v} for v in V];Dp=[v for v in V if any(u!=v and N[u]<=N[v] for u in V)];e=sum(1 for a,b in C(Dp,2) if b in A[a])
    i=next(k for k in range(1,n+1) if any(all(b not in A[a] for a,b in C(S,2)) and len(set().union(*(N[x] for x in S)))==n for S in C(V,k)))
    print(f'{s} n={n} m={sum(map(len,A))//2} connected={len(seen)==n} degrees={sorted(map(len,A))} i={i} Tmin={tm} attained by {cnt}, D={Dp}, E(G[D])={e}: count reading {i}>{4*cnt+e} {i>4*cnt+e}; value reading {i}>{4*tm+e} {i>4*tm+e}')
