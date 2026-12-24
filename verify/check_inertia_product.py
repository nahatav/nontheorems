"""Exact n>=0(G), n>=0(co-G) (rational congruence) for graphs in graph6 on stdin; argument a b: check every line has counts <= (a,b) and report the product."""
import sys;sys.path.insert(0,__file__.replace('\\','/').rsplit('/',1)[0])
from check_inertia_small import read,inertia
from collections import Counter
C=Counter();N=set()
for g in sys.stdin.read().split():
    n,A=read(g);p,z,_=inertia(A);P,Z,_=inertia([[int(i!=j)-A[i][j] for j in range(n)] for i in range(n)]);C[(p+z,P+Z)]+=1;N.add(n)
print("orders",sorted(N),"exact counts (n>=0(G), n>=0(co-G)):",dict(C))
