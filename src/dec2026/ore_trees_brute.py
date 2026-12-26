"""Brute-force control for ore_trees.c: enumerate all spanning trees (via edge subsets of size n-1) on
small graphs and test condition (T) for every nonempty even S.  Usage: python brute.py < graphs.g6"""
import sys, itertools
def parse(l):
    n=ord(l[0])-63; bits=[]
    for ch in l[1:]: v=ord(ch)-63; bits+= [(v>>(5-i))&1 for i in range(6)]
    E=[]; k=0
    for j in range(1,n):
        for i in range(j):
            if bits[k]: E.append((i,j))
            k+=1
    return n,E
def ore(n,E):
    A=set(E); d=[0]*n
    for i,j in E: d[i]+=1; d[j]+=1
    return all((i,j) in A or d[i]+d[j]>=n+1 for i in range(n) for j in range(i+1,n)), d
tot=fail=0
for l in sys.stdin:
    l=l.strip()
    if not l: continue
    n,E=parse(l); ok,d=ore(n,E)
    if not ok and 'x' not in sys.argv: continue
    degseqs=set()
    for T in itertools.combinations(E,n-1):
        p=list(range(n))
        def f(x):
            while p[x]!=x: x=p[x]
            return x
        good=True
        for i,j in T:
            a,b=f(i),f(j)
            if a==b: good=False;break
            p[a]=b
        if not good: continue
        dd=[0]*n
        for i,j in T: dd[i]+=1; dd[j]+=1
        if all(x in (1,2,3) for x in dd): degseqs.add(tuple(dd))
    for S in range(1,1<<n):
        if bin(S).count('1')%2: continue
        tot+=1
        if not any(all(((dd[v] in (1,3)) if S>>v&1 else dd[v]==2) for v in range(n)) for dd in degseqs):
            fail+=1; print('FAIL',l,hex(S))
print('# sets',tot,'failures',fail)
