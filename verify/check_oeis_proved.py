"""Numerical checks for the short proofs in problems/oeis-conjectures.md (A072041, A394407, A256386)."""
from collections import Counter
from sympy import isprime,totient,divisor_count,primerange,factorint
# A072041: listed terms against brute force, and the rule "count is 7-smooth or in the exceptional list"
OE=[1,0,22,33,44,55,66,77,88,99,1111,-1,2552,-1,2662,3443,2772,-1,2882,-1,2992,3663,-1,-1,3773,5445,-1,3883,4664,-1,3993,-1,4774,-1,-1,5665,4884,-1,-1,-1,4994,-1,6666,-1,-1,5885,-1,-1,6776,7667,5995,-1,-1,-1,6886]
B=2*10**6;C=Counter(k+int(str(k)[::-1]) for k in range(B));first={}
for N in sorted(N for N in C if N<B):first.setdefault(C[N],N)
assert all((first.get(n,-1) if n else 1)==v for n,v in enumerate(OE));sm=lambda n:max(factorint(n),default=1)<=7
print('A072041: 55 listed terms agree; other counts below',B,':',{n:first[n] for n in sorted(first) if not sm(n)})
assert all(sm(n) or n in(67,68,521,524,528,530,536,544,641,642,664,668) for n in first if n<1000)
# A394407: no m < p with 2 phi(m) = (p-1) tau(m), p != 3 prime
L=3000;v=[(int(totient(m)),int(divisor_count(m))) for m in range(1,L)]
print('A394407 exceptions p <',L,':',[p for p in primerange(2,L) if any(2*f==(p-1)*t for f,t in v[:p-1])])
# A256386 from the definition, against "t, t+2, (t-1)/2, (t+3)/2 all prime"
M=700000;ok=bytearray(M+4)
for a in range(3,int((M+4)**.5)+2):
    for b in range(a,(M+3)//a+1):ok[a*b-1]=1
A=[m for m in range(2,M) if not(ok[m-2] or ok[m-1] or ok[m+1] or ok[m+2])]
P=[t for t in range(9,M,2) if isprime(t) and isprime(t+2) and isprime((t-1)//2) and isprime((t+3)//2)]
print('A256386:',A[:14]);assert [m for m in A if m>8]==P;print('  equal to the prime description for 8 < m <',M,'(',len(P),'terms )')
