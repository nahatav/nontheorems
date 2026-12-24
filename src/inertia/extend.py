"""Orders 10 and 11.  Input: all graphs of order 9 (graph6).  Keep those meeting a bound with equality (4 in (-1,0), or negative sum 12) and add a vertex in all 2^9 ways.
Interlacing: deleting a vertex lowers n_(-1,0) by at most 1 and n- by at most 1, so any counterexample of order 10 arises this way and any of order 11 contains one of order 10."""
import sys,numpy as np
n=9;iu=[(i,j) for j in range(1,n) for i in range(j)];I0=[a for a,_ in iu];J0=[b for _,b in iu];t=1e-10   # nonzero distances from 0 and -1 exceed 1e-9 at order <= 10 (integer products), rounding error is about 1e-14
L=sys.stdin.buffer.read().split();R=np.array([list(g[1:]) for g in L],dtype=np.int64)-63;B=((R[:,:,None]>>np.arange(5,-1,-1))&1).reshape(len(L),-1)[:,:36]
def both(A):
    m=A.shape[-1];w=np.linalg.eigvalsh(A);v=np.linalg.eigvalsh(np.ones((m,m))-np.eye(m)-A);return ((w>-1+t)&(w<-t)).sum(1),(w<-t).sum(1)+(v<-t).sum(1)
A=np.zeros((len(L),n,n));A[:,I0,J0]=B;A[:,J0,I0]=B;x=[];y=[]
for i in range(0,len(L),40000):a,b=both(A[i:i+40000]);x.append(a);y.append(b)
x=np.concatenate(x);y=np.concatenate(y);print("order 9 graphs",len(L),"with 4 in (-1,0):",int((x==4).sum()),"more:",int((x>4).sum()),"; negative sum 12:",int((y==12).sum()),"more:",int((y>12).sum()))
N=((np.arange(512)[:,None]>>np.arange(9))&1).astype(float);m3=m2=0
for i in np.where((x>=4)|(y>=12))[0]:
    E=np.zeros((512,10,10));E[:,:9,:9]=A[i];E[:,9,:9]=N;E[:,:9,9]=N;a,b=both(E);m3=max(m3,int(a.max()));m2=max(m2,int(b.max()))
print("order 10: largest count in (-1,0) among extensions",m3,"(5 needed); largest negative sum",m2,"(14 needed)")
