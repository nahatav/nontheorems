"""Direct simulation from the definitions of A100113 and A352187 (no shared code with src/oeis/greedy.cpp)."""
from math import gcd
from sympy import isprime,factorint
def run(squarefree,N):
    a=[1,2];un=[m for m in range(3,8*N) if not squarefree or all(e==1 for e in factorint(m).values())]
    while len(a)<N:
        i=next((i for i,m in enumerate(un) if gcd(m,a[-1])>1 and (squarefree or gcd(m,a[-2])==1)),None) if squarefree or set(factorint(a[-1]))-set(factorint(a[-2])) else None
        if i is None:i=next(i for i,m in enumerate(un) if gcd(m,a[-1])>1)
        a.append(un.pop(i))
    return a
N=3000
A=run(True,N);print('A100113',A[:25]);print('  exceptions',[p for i,p in enumerate(A[:-1]) if isprime(p) and i and (A[i-1]!=2*p or A[i+1]!=3*p)])
B=run(False,N);print('A352187',B[:26]);seen=set();c2=[];c3=[];pr=set()
for i,m in enumerate(B[:-2]):
    if isprime(m) and any(k not in seen for k in range(1,m)):c2.append(m)
    for p in factorint(m):
        if p not in pr:
            pr.add(p)
            if p>2 and (m,B[i+1],B[i+2])!=(2*p,p,3*p):c3.append((p,m,B[i+1],B[i+2]))
    seen.add(m)
print('  claim 2 exceptions',c2,' claim 3 exceptions (p > 2)',c3)
