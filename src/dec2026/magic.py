"""magic.py SEED SECONDS N : Conj 4.3 of arXiv 2612.20745: P_G(y)=sum over connected vertex sets I of y_I Delta_I is magic positive for all positive integer y.
Lattice points (Postnikov, Permutohedra Thm 11.3): sum over G-draconian (a_I), sum a = n-1, of prod C(y_I+a_I-1,a_I), with y_[n] replaced by y_[n]+1.
Ehrhart L(t), d=n-1, magic coefficients c: L(t)=sum c_i t^i (1+t)^(d-i)."""
import sys,random,time
from itertools import combinations,product
from fractions import Fraction as Q
from math import comb
def connected_sets(n,E):
    out=[]
    for S in range(1,1<<n):
        if S&(S-1)==0:continue
        seen=S&-S
        while True:
            t=seen
            for a,b in E:
                if S>>a&1 and S>>b&1 and (seen>>a&1 or seen>>b&1):t|=1<<a|1<<b
            if t==seen:break
            seen=t
        if seen==S:out.append(S)
    return out
def draconian(n,B):
    """all multisets of n-1 sets from B with |union of any k of them| >= k+1, as lists of (index,multiplicity)"""
    res=[]
    def rec(i,left,cur,un):   # un: list of (union,count) of all nonempty subcollections, kept as dict union->max count
        if left==0:res.append(cur);return
        if i==len(B):return
        rec(i+1,left,cur,un)
        for a in range(1,left+1):
            new=dict(un);ok=True
            for u,c in list(un.items())+[(0,0)]:
                v=u|B[i];k=c+a
                if bin(v).count('1')<k+1:ok=False;break
                if new.get(v,0)<k:new[v]=k
            if not ok:break
            rec(i+1,left-a,cur+[(i,a)],new)
    rec(0,n-1,[],{});return res
def ehr(n,D,y,full,t):
    s=0
    for d in D:
        p=1
        for i,a in d:p*=comb(t*y[i]+(i==full)+a-1,a)
        s+=p
    return s
def magic(n,D,y,full):
    d=n-1;L=[ehr(n,D,y,full,t) for t in range(d+1)]         # values 0..d, L(0)=1
    P=[Q(0)]*(d+1)
    for i in range(d+1):                                      # interpolate
        q=[Q(1)];den=1
        for j in range(d+1):
            if j!=i:q=[(q[k-1] if k else 0)-j*(q[k] if k<len(q) else 0) for k in range(len(q)+1)];den*=i-j
        for k in range(d+1):P[k]+=Q(L[i],den)*q[k]
    c=[Q(0)]*(d+1)                                            # sum p_k t^k ((1+t)-t)^(d-k)
    for k in range(d+1):
        for r in range(d-k+1):c[k+r]+=P[k]*(-1)**r*comb(d-k,r)
    return c
def brute(n,B,y,t):
    f={S:sum(t*y[i] for i in range(len(B)) if B[i]&~S==0) for S in range(1<<n)};tot=f[(1<<n)-1];hi=[tot-f[(1<<n)-1&~(1<<i)] for i in range(n)]
    return sum(1 for x in product(*(range(h+1) for h in hi)) if sum(x)==tot and all(sum(x[i] for i in range(n) if S>>i&1)>=f[S] for S in range(1<<n)))
if __name__=='__main__':
    seed,secs,n=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]);R=random.Random(seed);T=time.time()
    for m,E in((3,[(0,1),(1,2),(0,2)]),(4,[(0,1),(1,2),(2,3),(3,0)])):
        B=connected_sets(m,E);D=draconian(m,B);f=B.index((1<<m)-1);y=[R.randint(1,2) for _ in B]
        assert all(ehr(m,D,y,f,t)==brute(m,B,y,t) for t in range(3)),(m,y)
    tests=0;best=None;hits=[]
    while time.time()-T<secs:
        E=[(i,(i+1)%n) for i in range(n)] if R.random()<.3 else [(R.randrange(i),i) for i in range(1,n)]
        for _ in range(R.choice([0,1,1,2,3])):
            a,b=sorted(R.sample(range(n),2))
            if (a,b) not in E and (b,a) not in E:E.append((a,b))
        B=connected_sets(n,E)
        if len(B)>(26 if n==5 else 24 if n==6 else 20):continue
        D=draconian(n,B);f=B.index((1<<n)-1)
        def score(y):
            c=magic(n,D,y,f);tests_.append(1);return min(float(v/comb(n-1,i)) for i,v in enumerate(c) if i),c
        tests_=[];y=[R.choice([1,1,1,1,2,5,30]) for _ in B];s,c=score(y);t0=time.time()
        while time.time()-t0<min(8,secs/6):
            z=y[:]
            for _ in range(R.randint(1,3)):z[R.randrange(len(z))]=R.choice([1,1,1,2,3,10,100])
            s2,c2=score(z)
            if s2<=s:y,s,c=z,s2,c2
            if s<0:hits.append((n,E,[(bin(B[i])[2:].zfill(n),v) for i,v in enumerate(y) if v>1],[str(v) for v in c]));break
        tests+=len(tests_)
        if best is None or s<best[0]:best=(s,E,[(bin(B[i])[2:].zfill(n),v) for i,v in enumerate(y) if v>1],[str(v) for v in c])
    print('seed',seed,'n',n,'tests',tests,'hits',len(hits),hits[:2],'\n  smallest',best)
