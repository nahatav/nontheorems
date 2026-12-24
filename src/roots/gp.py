"""Independence polynomials of generalized Petersen graphs GP(n,k) (exact integers) and their number of real roots (exact Sturm count).
Conjecture 4.1 of arXiv 2601.03293: for n >= 2k+1 the polynomial has only real roots iff k is even."""
import sys
def indep(n,k):
    """frontier DP around the cycle; polynomials packed into big integers with 2n+8 bits per coefficient"""
    B=2*n+8;x=1<<B;tot=0
    # state = outer bit of last column, last k inner bits; fix the first column's outer bit and the first k inner bits
    for o0 in(0,1):
        for f in range(1<<k):  # f bit i = inner vertex i
            if o0 and f&1:continue
            st={(o0,f&1):x**(o0+(f&1))}   # history bits: newest inner bit = bit 0
            for c in range(1,n):
                nw={}
                for (o,h),p in st.items():
                    for i in((f>>c&1,) if c<k else (0,1)):
                        if c>=k and i and h>>(k-1)&1:continue
                        nh=(h<<1|i)&((1<<k)-1)
                        for q in(0,1):
                            if q and(o or i):continue
                            key=(q,nh);nw[key]=nw.get(key,0)+(p<<(B*(q+i)))
                st=nw
            for (o,h),p in st.items():
                if o and o0:continue
                if any(h>>(k-1-i)&1 and f>>i&1 for i in range(k)):continue  # inner edges i ~ i-k: column n-k+i holds bit k-1-i of h
                tot+=p
    r=[]
    while tot:r.append(tot&(x-1));tot>>=B
    return r
def real_roots(c):
    """number of distinct real roots, and of distinct complex roots, by a primitive integer Sturm chain (c = coefficients, constant first)"""
    from math import gcd
    from functools import reduce
    prim=lambda p:(lambda g:[a//g for a in p])(abs(reduce(gcd,p)))
    a=prim(c);b=prim([i*v for i,v in enumerate(c)][1:]);ch=[a,b]
    while len(ch[-1])>1:
        u,v=ch[-2][:],ch[-1];lv=v[-1];s=1
        while len(u)>=len(v):
            t=u[-1];d=len(u)-len(v);m=abs(lv);t=t if lv>0 else -t
            u=[m*z for z in u]
            for i,z in enumerate(v):u[i+d]-=t*z
            while u and u[-1]==0:u.pop()
            if not u:break
        if not u:break
        ch.append(prim([-z for z in u]))
    sg=lambda p,inf:(1 if p[-1]>0 else -1)*(-1 if inf<0 and len(p)%2==0 else 1)
    var=lambda L:sum(x!=y for x,y in zip(L,L[1:]))
    return var([sg(p,-1) for p in ch])-var([sg(p,1) for p in ch]),len(a)-1-(len(ch[-1])-1)
if __name__=='__main__':
    for k in range(1,int(sys.argv[1])+1):
        out=[]
        for n in range(2*k+1,int(sys.argv[2])+1):
            c=indep(n,k);r,d=real_roots(c);out.append(f'{n}:{r}/{d}'+('' if (r==d)==(k%2==0) else '*'))
        print('k',k,' '.join(out),flush=True)
