"""Unrestricted partitions of n: is the star (partitions containing 1) a largest intersecting family?  Merge partitions with equal sets of parts (weights),
max flow from sets without 1 to disjoint sets with 1. Flow = total weight without 1  =>  star optimal.
Optional third argument: keep at most that many random neighbours per set (deficit 0 is still a proof; a positive deficit then means nothing)."""
import sys,time,numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow
def supports(n):
    D={(0,0):1}                       # (sum, support) -> count
    for p in range(n,0,-1):
        E=dict(D)
        for (s,m),c in D.items():
            t=s+p
            while t<=n:
                q=(t,m|1<<p);E[q]=E.get(q,0)+c;t+=p
        D={(s,m):c for (s,m),c in E.items() if s==n or p>1}
    return {m:c for (s,m),c in D.items() if s==n}
cap=int(sys.argv[3]) if len(sys.argv)>3 else None;rng=np.random.default_rng(1)
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    t=time.time();V=supports(n);A=[x for x in V if not x&2];B=np.array([x for x in V if x&2],dtype=np.int64);r,c,w=[],[],[]
    na,nb=len(A),len(B);wa=sum(V[x] for x in A)
    for i,x in enumerate(A):
        J=np.nonzero((B&x)==0)[0]
        if cap and len(J)>cap:J=rng.choice(J,cap,replace=False)
        r.append(np.full(len(J),i+1));c.append(J+na+1);w.append(np.full(len(J),V[x]))
    r+= [np.zeros(na,int),np.arange(nb)+na+1];c+=[np.arange(na)+1,np.full(nb,na+nb+1)];w+=[np.array([V[x] for x in A]),np.array([V[int(x)] for x in B])]
    r,c,w=map(np.concatenate,(r,c,w));f=maximum_flow(csr_matrix((w.astype(np.int32),(r,c)),shape=(na+nb+2,)*2),0,na+nb+1).flow_value
    print('n',n,'partitions',sum(V.values()),'supports',len(V),'without 1:',wa,'edges',len(w),'deficit',wa-f,'sec',round(time.time()-t,1),flush=True)
