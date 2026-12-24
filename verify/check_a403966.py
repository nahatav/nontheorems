"""Exact check: A403966(1589) is divisible by 1709^2, so the conjecture "a(n) is squarefree (n >= 7)" is false.
a(n) = n# * sum_{k<n} k# * Bernoulli(k,1).  Integers and Fractions only.  Three routes:
 1. the whole integer a(n), Bernoulli numbers from sympy (as in the OEIS program);
 2. the same with Bernoulli numbers from the Akiyama-Tanigawa-free defining recurrence, modulo 1709^2;
 3. the listed OEIS terms, to show the definition is read correctly."""
import sys;sys.set_int_max_str_digits(0)
from fractions import Fraction as F
from math import comb,gcd
from sympy import bernoulli,isprime,Rational
OE=[0,1,3,11,11,49,49,493,493,-977,-977,26003,26003,-17220271,-17220271,1034880779,1034880779,-91134155267,-91134155267,270474111126277,270474111126277,-49511643756225593,-49511643756225593,12260563728762927911,12260563728762927911,-4296875745911250153319]
N,p=1589,1709
def terms(N,want):
    S=F(0);pr=1;out={}
    for n in range(0,N+1):
        if n and isprime(n):pr_n=pr*n
        else:pr_n=pr
        if n in want:
            v=pr_n*S;assert v.denominator==1;out[n]=int(v)
        pr=pr_n                                   # now n#
        b=F(1,2) if n==1 else (F(0) if n%2 else F(int(bernoulli(n).p),int(bernoulli(n).q)))
        S+=pr*b
    return out
t=terms(N+1,set(range(26))|{N,N+1});assert [t[i] for i in range(26)]==OE;print('listed terms reproduced: 26')
a=t[N];print('a(1589): digits',len(str(abs(a))),' a mod 1709^2 =',a%p**2,' 1709 prime:',isprime(p),' a mod 1709^3 =',a%p**3)
print('a(1590) equal to a(1589):',t[N+1]==a);assert a!=0 and a%p**2==0
# route 2: sum_{j<=m} C(m+1,j) B_j = 0 modulo p^2 (p does not divide m+1 <= 1589 < p)
m2=p*p;B=[1]
for m in range(1,N):
    s=sum(comb(m+1,j)%m2*B[j] for j in range(m) if j<2 or j%2==0)%m2;B.append(-s*pow(m+1,-1,m2)%m2)
B[1]=-B[1]%m2;S=0;pr=1
for k in range(N):
    if isprime(k):pr=pr*k%m2
    S=(S+pr*B[k])%m2
print('route 2: S(1589) mod 1709^2 =',S);assert S==0
