"""Strict Erdos-Szekeres exceptions (no prime p>i dividing gcd(C(n,i),C(n,j))) in sparse families.
i=2,n=2^k : every j is 0 or 1 mod each prime power of 2^k-1, so CRT lists all candidates (complete).
i=3,n=3^k+1: only j=n/2 is tested (not complete). Exact integers throughout."""
import sys, itertools
from sympy import factorint, isprime
from sympy.ntheory.modular import crt
def dom(n,j,p):
    while j:
        if j%p>n%p: return False
        j//=p; n//=p
    return True
lo,hi,step=map(int,sys.argv[1:4])
for k in range(lo,hi,step):
    n=2**k; f=factorint(n-1)
    if len(f)>1:
        ms=[p**a for p,a in f.items()]
        J=sorted({int(crt(ms,r)[0]) for r in itertools.product((0,1),repeat=len(ms))})
        g=[j for j in J if 2<j<=n//2 and all(dom(n,j,p) for p in f)]
        print(f'i=2 n=2^{k} omega={len(f)} exceptions={len(g)}',g[:3],flush=True)
    n=3**k+1; P=set(factorint(n))|set(factorint(n-2))
    if all(dom(n,n//2,p) for p in P if p>3): print(f'i=3 n=3^{k}+1 j=n/2 EXCEPTION',flush=True)
