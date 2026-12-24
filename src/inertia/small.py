"""Exhaustive: largest n_(-1,0)(G) and n-(G)+n-(co-G) over all graphs of order n (graph6 on stdin)."""
import sys,numpy as np
from itertools import islice
n=int(sys.argv[1]);iu=[(i,j) for j in range(1,n) for i in range(j)];I=np.eye(n);J=np.ones((n,n));b3=(-1,'');b2=(-1,'');cnt=0
I0=np.array([a for a,_ in iu]);J0=np.array([b for _,b in iu])
while True:
    L=list(islice(sys.stdin.buffer,40000))
    if not L:break
    R=np.frombuffer(b''.join(L),np.uint8).reshape(len(L),-1)[:,1:-1]-63;B=((R[:,:,None]>>np.arange(5,-1,-1))&1).reshape(len(L),-1)[:,:len(iu)]
    A=np.zeros((len(L),n,n));A[:,I0,J0]=B;A[:,J0,I0]=B;w=np.linalg.eigvalsh(A);v=np.linalg.eigvalsh(J-I-A);t=1e-10
    x=((w>-1+t)&(w<-t)).sum(1);y=(w<-t).sum(1)+(v<-t).sum(1);cnt+=len(L)
    for z,b in ((x,3),(y,2)):
        h=int(z.argmax());m=(int(z[h]),L[h].decode().strip())
        if b==3 and m[0]>b3[0]:b3=m
        if b==2 and m[0]>b2[0]:b2=m
print(f"n={n} graphs {cnt}: max in (-1,0) {b3[0]} (bound {(n-1)/2}) {b3[1]};  max n-(G)+n-(co-G) {b2[0]} (bound {1.5*(n-1)}) {b2[1]}",flush=True)
