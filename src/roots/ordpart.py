"""Alexandersson's conjecture: O_{n,j}(t) (ordered set partitions, t marks blocks of size >= j) is real-rooted for j>=3. EGF 1/(1-B)."""
import sys,time;sys.path.insert(0,'src/roots')
from math import comb
from gp import real_roots
j0=int(sys.argv[1]);t0=time.time()
for j in range(j0,31,6):
    P=[[1]];bad=[];tb=time.time()
    for n in range(1,400):
        c=[0]*(n//j+1)
        for r in range(1,n+1):
            q=P[n-r];b=comb(n,r)
            for i,v in enumerate(q):c[i+(r>=j)]+=b*v
        P.append(c)
        if len(c)>2:
            r,d=real_roots(c)
            if r<d:bad.append((n,f'{r}/{d}'))
        if time.time()-tb>13:break
    print('j',j,'n to',n,'degree',len(c)-1,'failures',bad[:3],flush=True)
