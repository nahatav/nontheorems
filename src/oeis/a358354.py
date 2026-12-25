"""OEIS A358354: a(n) = n for n <= 3; then a(n) = least m not already in the sequence with rad(m) = rad(rad(a(n-3)) + rad(a(n-1))).
Conjecture (De Vlieger, 2025): a(n) is squarefree for n > 60. usage: python a358354.py N"""
import sys
from sympy import factorint
from math import prod
N=int(sys.argv[1]);rad=lambda m:prod(factorint(m)) if m>1 else 1
a=[None,1,2,3];used={1,2,3};R={1:1,2:2,3:3}
DATA=[1,2,3,4,8,5,7,9,16,27,6,32,25,11,13,12,17,30,18,23,53,59,82,15,74,78,93,167,35,64,169,24,128,45,21,529,38,3481,164,60,89,57,87,22,79,166,94,173,339,433,606,105,538,286,391,929,75,406,1335,90,218,1553]
def least_with_rad(r):
    # numbers with radical r, in increasing order: r * (products of primes of r); search small multipliers
    ps=sorted(factorint(r));cand=[r];seen={r};i=0
    import heapq;h=[r]
    while h:
        m=heapq.heappop(h)
        if m not in used:return m
        for p in ps:
            q=m*p
            if q not in seen:seen.add(q);heapq.heappush(h,q)
bad=[]
for n in range(4,N+1):
    r=rad(R[a[n-3]]+R[a[n-1]]);m=least_with_rad(r);a.append(m);used.add(m);R[m]=r
    if n>60 and m!=r:bad.append((n,m,r))
    if n%250==0:print('n',n,'a(n)',m,'max so far',max(a[1:]),flush=True)
assert a[1:len(DATA)+1]==DATA,'data mismatch'
print('data reproduced',len(DATA));print('non-squarefree terms after 60:',len(bad),bad[:10])
