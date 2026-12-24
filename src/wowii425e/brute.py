"""graph6 on stdin (nauty-geng -c n): which (c,k,d) occur with |Tmin| = 1, i >= c+1+k, e(G[D]) <= k ?  Independent of sat.py."""
import sys
found=set()
for s in sys.stdin:
    s=s.strip();n=ord(s[0])-63;A=[0]*n;p=0
    for j in range(n):
        for i in range(j):
            if (ord(s[1+p//6])-63)>>(5-p%6)&1:A[i]|=1<<j;A[j]|=1<<i
            p+=1
    T=[sum(bin(A[v]&A[u]).count('1') for u in range(n) if A[v]>>u&1) for v in range(n)];m=min(T)
    if T.count(m)>1:continue
    d=bin(A[T.index(m)]).count('1');N=[A[v]|1<<v for v in range(n)];full=(1<<n)-1
    best=[n]
    def go(dom,k):
        if k>=best[0]:return
        r=full&~dom
        if not r:best[0]=k;return
        v=(r&-r).bit_length()-1
        for u in range(n):
            if N[v]>>u&1 and r>>u&1:go(dom|N[u],k+1)
    go(0,0)
    D=[v for v in range(n) if any(u!=v and N[u]&~N[v]==0 for u in range(n))];ed=sum(1 for a in D for b in D if a<b and A[a]>>b&1)
    for c in(1,2,3):
        for k in(0,1,2):
            if best[0]>=c+1+k and ed<=k:found.add((c,k,d))
print(sorted(found))
