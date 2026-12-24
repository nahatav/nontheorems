"""arXiv 2604.09491 Conj 1.3: D*={1,p^2,pq,q^2,p^2q^2,pq^3} is the unique energy maximiser of ICG(p^2 q^3, D). Exact integers, all 2047 divisor sets."""
import sys,time
def primes(a,k):
    o=[];n=a
    while len(o)<k:
        if n>1 and all(n%d for d in range(2,int(n**.5)+1)):o.append(n)
        n+=1
    return o
def test(p,q,extra=False):
    ph=lambda r,s:1 if s==0 else r**(s-1)*(r-1)
    ram=lambda r,s,t:ph(r,s) if t>=s else -r**(s-1) if t==s-1 else 0   # Ramanujan sum c_{r^s}(r^t)
    D=[(a,b) for a in range(3) for b in range(4) if (a,b)!=(2,3)];J=[(a,b) for a in range(3) for b in range(4)]
    w=[ph(p,2-a)*ph(q,3-b) for a,b in J];col=[[ram(p,2-x,a)*ram(q,3-y,b) for a,b in J] for x,y in D]
    st=[D.index(z) for z in((0,0),(2,0),(1,1),(0,2),(2,2),(1,3))];sm=sum(1<<i for i in st);E=[0]*2048;L=[None]*2048;L[0]=[0]*12
    for m in range(1,2048):
        i=(m&-m).bit_length()-1;L[m]=[x+y for x,y in zip(L[m&(m-1)],col[i])];E[m]=sum(x*abs(y) for x,y in zip(w,L[m]))
    b=max(E[1:]);A=[m for m in range(1,2048) if E[m]==b];r=sorted(E,reverse=True)[1]
    return A==[sm],[[f'p^{D[i][0]}q^{D[i][1]}' for i in range(11) if m>>i&1] for m in A],E[sm]/b,r/b
if __name__=='__main__':
    t=time.time();P=primes(3,12)+primes(100,2)+primes(1000,2)+primes(10**4,1)+primes(10**6,1);n=0;mn=0;bad=[]
    for p in P:
        for q in P:
            if p!=q and time.time()-t<70:
                ok,A,e,s=test(p,q);n+=1;mn=max(mn,s)
                if not ok:bad.append((p,q,A,e))
    print(n,'pairs; failures',bad[:6],len(bad),'closest runner-up ratio',mn)
