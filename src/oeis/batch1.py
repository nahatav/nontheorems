"""Direct tests of recent, lightly tested OEIS conjectures.  usage: batch1.py sqf N | fib K | tri N | hankel N"""
import sys
from fractions import Fraction as F
from sympy import primerange,isprime
def sqf(N):
    # A403965/6: a(n) = n# * Sum_{k<n} k# * B_k, B_1 = -1/2 or +1/2; claimed squarefree
    B=[F(1)]+[F(0)]*N
    # tangent-number recurrence for even Bernoulli numbers
    m=N//2+1;T=[0]*(m+2);T[1]=1
    for k in range(2,m+1):T[k]=(k-1)*T[k-1]
    for k in range(2,m+1):
        for j in range(k,m+1):T[j]=(j-k)*T[j-1]+(j-k+2)*T[j]
    for n in range(1,m+1):
        if 2*n<=N:B[2*n]=F((-1)**(n-1)*2*n*T[n],(4**n)*(4**n-1))
    assert B[2]==F(1,6) and B[12]==F(-691,2730)
    P=list(primerange(2,200000));sq=[p*p for p in P]
    for sg,name in((-1,'A403965'),(1,'A403966')):
        B[1]=F(sg,2);S=F(0);pr=1;prim=[1]*(N+1)
        for k in range(1,N+1):
            if isprime(k):pr*=k
            prim[k]=pr
        vals=[];bad=[]
        for n in range(0,N+1):
            if n>0:S+=prim[n-1]*B[n-1]
            v=prim[n]*S
            assert v.denominator==1
            v=int(v);vals.append(v)
            if v:
                f=[P[i] for i,q in enumerate(sq) if v%q==0]
                if f:bad.append((n,f))
            else:bad.append((n,'zero'))
        print(name,'first terms',vals[:10],'\n  not squarefree:',bad[:40],'count',len(bad),'of',N)
def fib(K):
    # A403235: k with (F_{i+k-1}F_{i+k}-F_{i-1}F_i)/k integral for some i; claimed: no p^n, n>=2, p != 5
    def ok(k):
        a,b=1%k,0;f=[0,1%k]   # f = F_0.. over one period
        x,y=0,1%k
        L=[x]
        while True:
            x,y=y,(x+y)%k
            if x==0 and y==1%k:break
            L.append(x)
        p=len(L)
        for i in range(1,p+1):
            if (L[(i+k-1)%p]*L[(i+k)%p]-L[(i-1)%p]*L[i%p])%k==0:return i
        return 0
    print('A403235 first:',[k for k in range(1,130) if ok(k)][:64])
    hits=[]
    for p in primerange(2,int(K**.5)+1):
        q=p*p
        while q<=K:
            if p!=5:
                i=ok(q)
                if i:hits.append((p,q,i))
            q*=p
    print('prime powers found:',hits[:20],len(hits))
def tri(N):
    import numpy as np
    from math import isqrt
    seen=np.zeros(N+1,dtype=bool)
    # n - 2x^2 = y z with x<y<z : for each x,y sweep z
    for x in range(1,isqrt(N)):
        if 2*x*x+(x+1)*(x+2)>N:break
        y=x+1
        while 2*x*x+y*(y+1)<=N and y<=x+400:seen[2*x*x+y*(y+1)::y]=True;y+=1
    left=[int(n) for n in np.nonzero(~seen)[0]];bad=[]
    for n in left:
        f=False;x=1
        while not f and 2*x*x+(x+1)*(x+2)<=n:
            r=n-2*x*x;y=x+1
            while y*y<r:
                if r%y==0:f=True;break
                y+=1
            x+=1
        if not f:bad.append(n)
    print('A394038 zeros up to',N,':',bad[-12:],len(bad),'undecided after sweep',len(left))
def hankel(N):
    # A402949: Hankel determinants of overpartition numbers, tested mod primes (nonzero mod p => nonzero); LDU without pivoting via Berlekamp-Massey-like Lanczos would hide zeros, so do plain elimination of leading minors
    import numpy as np
    from math import prod
    def run(p,M):
        L=2*M+2;c=[1]+[0]*(L-1);c=np.array(c,dtype=np.int64)
        for k in range(1,L):
            for i in range(k,L):c[i]=(c[i]+c[i-k])%p
            c2=c.copy()
            for i in range(L-1,k-1,-1):c2[i]=(c[i]+c[i-k])%p
            c=c2
        A=np.array([[c[i+j] for j in range(M)] for i in range(M)],dtype=np.int64);piv=[]
        for k in range(M):
            d=int(A[k,k])%p;piv.append(d)
            if d==0:return c[:8],piv
            inv=pow(d,-1,p);f=(A[k+1:,k]*inv)%p
            A[k+1:,k:]=(A[k+1:,k:]-np.outer(f,A[k,k:]))%p
        return c[:8],piv
    c,pv=run(998244353,30);print('overpartitions',list(c));d=1;ds=[]
    for x in pv:d=d*x%998244353;ds.append(d if d<998244353//2 else d-998244353)
    print('A402949 mod p:',ds)
{'sqf':sqf,'fib':fib,'tri':tri,'hankel':hankel}[sys.argv[1]](int(sys.argv[2]))
