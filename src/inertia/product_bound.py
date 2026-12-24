"""Where does the integrality argument prove n>=0(G)*n>=0(co-G) >= n ?   (see problems/inertia-product.md)
Assume a = n>=0(G) <= b = n>=0(co-G) and ab <= n-1.  Eigenvalues of A(G): a values >= 0, s <= b values <= -1, N = n-a-s in (-1,0).
Product over eigenvalues other than 0,-1 of |x(x+1)| is a positive integer, so the sum of logs is >= 0.  Upper bound it by
   a' log X(X+1) + s' log Y(Y-1) + N log t(1-t),   a' X = T,  s' Y + (s-s') + N t = T,  T <= sqrt(a (n(n-1) - s'Y^2))
(concavity makes equal values optimal in each group).  margin = maximum of this; margin < 0 proves the case."""
import numpy as np,sys
def margin(n,a):
    b=(n-1)//a
    if b<a:return -np.inf
    s=np.arange(0,b+1)
    if len(s)>400:s=np.unique(np.concatenate([np.linspace(0,b,300).astype(int),np.arange(max(0,b-60),b+1)]))
    best=-np.inf;t=np.linspace(.02,.98,97)[None,:]
    for s1 in s:
        N=n-a-s1;sp=np.arange(0,s1+1) if s1<=150 else np.unique(np.linspace(0,s1,151).astype(int));sp=sp[:,None].astype(float)
        T=np.sqrt(a*n*(n-1.0))*np.ones((len(sp),97))
        for _ in range(3):            # tighten T by the squares used by the s' values (monotone: start from the largest T, stay above the fixed point)
            Y=np.where(sp>0,(T-(s1-sp)-N*t)/np.maximum(sp,1),0)
            # feasible maximum: T^2/a + s' Y^2 <= n(n-1); largest T by solving the quadratic exactly
        c=(s1-sp)+N*t;p=np.where(sp>0,1/np.maximum(sp,1),0)
        # T^2/a + p (T-c)^2 = n(n-1)
        qa=1/a+p;qb=-2*p*c;qc=p*c*c-n*(n-1.0);D=qb*qb-4*qa*qc;ok=D>=0;T=np.where(ok,(-qb+np.sqrt(np.maximum(D,0)))/(2*qa),0)
        Y=np.where(sp>0,(T-c)/np.maximum(sp,1),0);ok&=(sp==0)&(T>=c-1e-9)|(sp>0)&(Y>1)
        X=max
        apr=np.arange(0,a+1) if a<=60 else np.unique(np.linspace(0,a,61).astype(int))
        P=np.full(T.shape,-np.inf)
        for k in apr:
            if k==0:P=np.maximum(P,np.where(T<=1e-9,0,-np.inf));continue
            x=np.maximum(T,1e-300)/k;P=np.maximum(P,k*np.log(x*(x+1)))
        with np.errstate(all='ignore'):V=P+np.where(sp>0,sp*np.log(np.maximum(Y,1+1e-12)*np.maximum(Y-1,1e-300)),0)+N*np.log(t*(1-t))
        V=np.where(ok,V,-np.inf);best=max(best,V.max())
    return best
if __name__=="__main__":
    for a in (2,3,4,5,6,8,10,14,20,30):
        fail=[];n=a*a+1;last=None;miss=0
        grid=sorted(set(list(range(a*a+1,a*a+140))+[int(a*a+140*1.25**k) for k in range(1,28)]))
        res=[(n,margin(n,a)) for n in grid];bad=[n for n,m in res if m>=0]
        print("a",a,"largest n on the grid not excluded:",max(bad) if bad else None,"; margins/n at the end",[(n,round(m/n,4)) for n,m in res[-3:]],flush=True)
