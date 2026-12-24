"""slices.py PART SECONDS : Ferroni-McGinnis Conj 5.12, equal bounds: h*-polynomial of {0<=x_i<=r, sum=k} in R^n real-rooted."""
import sys,time;sys.path.insert(0,'src/roots')
from math import comb
from gp import real_roots
def H(r,n,k):
    L=[sum((-1)**i*comb(n,i)*comb(m*k-i*(m*r+1)+n-1,n-1) for i in range(n+1) if m*k-i*(m*r+1)>=0) for m in range(n)]
    c=[sum((-1)**i*comb(n,i)*L[m-i] for i in range(m+1)) for m in range(n)]
    while c[-1]==0:c.pop()
    return c
if __name__=='__main__':
    assert H(1,4,2)==[1,2,1][:0]+H(1,4,2) and sum(H(1,4,2))==4 and sum(H(1,5,2))==11   # Eulerian numbers = hypersimplex volumes
    p=int(sys.argv[1]);t=time.time();n=4;c=0;bad=[]
    while time.time()-t<float(sys.argv[2]):
        for r in range(1,13):
            for k in range(1,r*n//2+1):
                if (k+r)%3==p:
                    h=H(r,n,k);c+=1;a,d=real_roots(h) if len(h)>2 else (0,0)
                    if a<d:bad.append((r,n,k,f'{a}/{d}'))
        n+=1
    print('slices part',p,'r<=12, n to',n-1,'triples',c,'failures',bad[:4])
