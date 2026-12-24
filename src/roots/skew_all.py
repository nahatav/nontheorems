"""skew_all.py SEED SECONDS : natural (n) and ordinary (o) descent polynomials of SYT of skew shapes, exact; two-row shapes exhaustively (part SEED of 6), then random 3-5 row shapes."""
import sys,random,time;sys.path.insert(0,'src/roots')
import numpy as np
from gp import real_roots
def descents(lam,mu):
    r=len(lam);N=sum(lam)-sum(mu);B=80;res=[]
    for mode in 'no':
        st={(tuple(mu),-1):1}
        for _ in range(N):
            nw={}
            for (s,l),p in st.items():
                for i in range(r):
                    if s[i]<lam[i] and (i==0 or s[i-1]>s[i]):   # cell (i,s_i) is addable: the cell above is filled (s_{i-1} >= s_i+1) ; mu guarantees columns
                        d=l>=0 and (i<l if mode=='n' else i>l);t=s[:i]+(s[i]+1,)+s[i+1:];k=(t,i);nw[k]=nw.get(k,0)+(p<<B if d else p)
            st=nw
        c=[];p=sum(st.values())
        while p:c.append(p&((1<<B)-1));p>>=B
        while c and c[0]==0:c.pop(0)
        res.append(c)
    return res
def suspicious(c):  # quick float screen, then exact
    if len(c)<4:return False
    r=np.roots([float(x) for x in c[::-1]]);return bool((abs(r.imag)>1e-9*abs(r)).any())
if __name__=='__main__':
    seed,secs=int(sys.argv[1]),float(sys.argv[2]);R=random.Random(seed);t=time.time();n=0;hit=[]
    def go(lam,mu):
        global n;n+=1
        for md,c in zip('no',descents(lam,mu)):
            if suspicious(c):
                r,d=real_roots(c)
                if r<d:hit.append((sum(lam)-sum(mu),md,lam,mu,f'{r}/{d}'))
    if seed<6:
        i=0
        for tot in range(8,41):
            for m in range(2,tot-1):
                for c in range(1,min(m,tot-m)+1):
                    i+=1
                    if i%6==seed and time.time()-t<secs*.6:go((tot-m+m-c,m),(m-c,0));last=tot
        print('two-row up to',last,'shapes',n,'natural hits',[h for h in hit if h[1]=='n'][:3],flush=True)
    while time.time()-t<secs:
        r=R.randint(3,5);N=R.randint(14,30);mu=[0]*r;lam=[0]*r
        # random connected skew shape built from the bottom row up
        L=[R.randint(1,2*N//r) for _ in range(r)];mu[-1]=0;lam[-1]=L[-1]
        for i in range(r-2,-1,-1):mu[i]=R.randint(max(mu[i+1],lam[i+1]-R.randint(1,3)),max(mu[i+1],lam[i+1]-1)) if lam[i+1]>mu[i+1] else mu[i+1];lam[i]=max(lam[i+1],mu[i]+L[i])
        if sum(lam)-sum(mu)<=32:go(tuple(lam),tuple(mu))
    hit.sort();print(seed,n,'shapes; natural',[h for h in hit if h[1]=='n'][:4],'| ordinary',len([h for h in hit if h[1]=='o']),[h for h in hit if h[1]=='o'][:3])
