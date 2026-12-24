"""Look for the smallest counterexample: graphs of order n = b*m + c with a cyclic symmetry of order m (b free orbits, c fixed points).
Tabu/annealing on edge orbits; objective = total distance of the k best eigenvalues from (-1,0), k = floor((n-1)/2)+1. usage: climb.py SEED SECONDS nlo nhi"""
import numpy as np,sys,time
seed,T,lo,hi=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);R=np.random.default_rng(seed);t0=time.time();best={};d=0.004;done=set();want=[int(x) for x in sys.argv[5].split(",")] if len(sys.argv)>5 else list(range(lo,hi+1))
def orbits(m,b,c):
    n=b*m+c;s=lambda v:v//m*m+(v%m+1)%m if v<b*m else v;seen=set();O=[]
    for i in range(n):
        for j in range(i+1,n):
            if (i,j) in seen:continue
            o=[];x,y=i,j
            while (min(x,y),max(x,y)) not in seen:e=(min(x,y),max(x,y));seen.add(e);o.append(e);x,y=s(x),s(y)
            O.append(np.array(o))
    return n,O
def score(A,k):
    w=np.linalg.eigvalsh(A);D=np.maximum(0,np.maximum(w+d,-1+d-w));D.sort(axis=1);return D[:,:k].sum(1),((w>-1+1e-7)&(w<-1e-7)).sum(1)
def g6(A):
    n=len(A);b=[int(A[i,j]) for j in range(1,n) for i in range(j)];b+=[0]*(-len(b)%6);return chr(63+n)+''.join(chr(63+int(''.join(map(str,b[i:i+6])),2)) for i in range(0,len(b),6))
while time.time()-t0<T:
    left=[x for x in want if x not in done]
    if not left:break
    n=int(R.choice(left));ms=[(m,(n-c)//m,c) for c in range(0,4) for m in range(2,n+1) if (n-c)%m==0 and (n-c)//m<=9];m,b,c=ms[R.integers(len(ms))];n,O=orbits(m,b,c);k=(n-1)//2+1
    F=np.zeros((len(O),n,n))
    for a,o in enumerate(O):F[a,o[:,0],o[:,1]]=F[a,o[:,1],o[:,0]]=1
    A=(F*(R.random(len(O))<R.uniform(.3,.7))[:,None,None]).sum(0);temp=0.15;tabu=np.zeros(len(O))
    cur=score(A[None],k)[0][0]
    for it in range(120):
        pick=R.permutation(len(O))[:60];X=np.abs(A[None]-F[pick]);s,q=score(X,k);h=int(q.argmax())
        if q[h]>best.get(n,(-1,))[0]:best[n]=(int(q[h]),m,b,c,g6(X[h]));
        if 2*q[h]>n-1:print("COUNTEREXAMPLE n",n,"count",int(q[h]),"bound",(n-1)/2,"m,b,c",m,b,c,g6(X[h]),flush=True);done.add(n);break
        z=s+temp*R.gumbel(size=len(s))*-1+1e3*(tabu[pick]>it);j=int(z.argmin());A=X[j];tabu[pick[j]]=it+4;temp*=.97

print("seed",seed,"best by order",{n:(v[0],(n-1)/2)+v[1:4] for n,v in sorted(best.items())})
