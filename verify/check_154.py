"""WOWII 154 from first principles: Ls(G) >= (1 + max |radial circle|) / min |radial circle|.
Radial circle of a center c = vertices at distance rad(G) from c.  Ls = n - (minimum connected dominating set), n > 2.
Usage: check_154.py [GRAPH6...]   (no argument: the hand-built graph)"""
import sys
from itertools import combinations as C
def parse(s):
    n=ord(s[0])-63;b=[(ord(c)-63)>>k&1 for c in s[1:] for k in range(5,-1,-1)];A=[set() for _ in range(n)];p=0
    for j in range(n):
        for i in range(j):
            if b[p]:A[i].add(j);A[j].add(i)
            p+=1
    return A
def g6(A):
    n=len(A);b=[int(i in A[j]) for j in range(n) for i in range(j)];b+=[0]*(-len(b)%6)
    return chr(63+n)+''.join(chr(63+int(''.join(map(str,b[i:i+6])),2)) for i in range(0,len(b),6))
def dist(A,v):
    d={v:0};q=[v]
    for u in q:
        for w in A[u]:
            if w not in d:d[w]=d[u]+1;q.append(w)
    return d
def conn(A,S):
    S=set(S);s=[next(iter(S))];seen=set(s)
    while s:
        for w in A[s.pop()]:
            if w in S and w not in seen:seen.add(w);s.append(w)
    return len(seen)==len(S)
def gamma_c(A):
    n=len(A);N=[A[v]|{v} for v in range(n)]
    for k in range(1,n+1):
        for S in C(range(n),k):
            if len(set().union(*(N[v] for v in S)))==n and conn(A,S):return k,S
def report(A):
    n=len(A);D=[dist(A,v) for v in range(n)];assert all(len(d)==n for d in D)
    e=[max(d.values()) for d in D];r=min(e);cs={v:sum(x==r for x in D[v].values()) for v in range(n) if e[v]==r}
    k,S=gamma_c(A);L=n-k;M,m=max(cs.values()),min(cs.values())
    print(f'n={n} edges={sum(map(len,A))//2} radius={r} circle sizes by center={cs} gamma_c={k} {S} Ls={L}  claim {L} >= {1+M}/{m}: {L*m>=1+M}');return L*m<1+M
def grid(q,t,Q):
    names=['c','a','b','z','p']+[('r',i) for i in range(q+t)]+[('s',k) for k in range(Q)]+[('x',i,k) for i in range(q+t) for k in range(Q)]
    I={v:i for i,v in enumerate(names)};A=[set() for _ in names]
    def E(u,v):A[I[u]].add(I[v]);A[I[v]].add(I[u])
    E('c','a');E('c','b');E('a','z');E('z','p')
    for i in range(q+t):
        E('b' if i<q else 'a',('r',i))
        if i<q:E(('r',i),('s',i))
        for k in range(Q):E(('r',i),('x',i,k));E(('s',k),('x',i,k))
    for k in range(Q):E('z',('s',k))
    return A
if __name__=='__main__':
    if len(sys.argv)>1:
        for s in sys.argv[1:]:report(parse(s))
    else:
        A=grid(2,1,4);print(g6(A));report(A)
