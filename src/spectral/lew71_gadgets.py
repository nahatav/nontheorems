"""Lew Conjecture 7.1: gadget variants (1 to 4 hubs, up to 3 pendant-like vertices on one or two hubs, empty or
complete core of up to 15 vertices); prints the smallest nonzero slacks and the number of negative ones."""
import numpy as np, itertools, sys
def slack(A):
    n=len(A); d=A.sum(1); m=d.sum()/2; ev=np.sort(np.linalg.eigvalsh(np.diag(d)-A))[::-1]
    ds=np.sort(d)[::-1]; S=np.cumsum(ev); best=(9e9,0)
    for k in range(1,n+1):
        ms=np.minimum(ds[:k],k).sum(); s=m+k/2+ms/2-S[k-1]
        if s<best[0]: best=(s,k)
    return best
def build(c, t, pend, hub_adj=True, core_edges=None):
    # core of c vertices (empty or complete), t hubs adjacent to all core vertices (and to each other if hub_adj),
    # pend: list of tuples, each a pendant-like vertex given by the set of hubs it is adjacent to
    n=c+t+len(pend); A=np.zeros((n,n),int)
    if core_edges=='K': A[:c,:c]=1-np.eye(c,dtype=int)
    for h in range(c,c+t):
        A[h,:c]=A[:c,h]=1
        if hub_adj:
            for h2 in range(c,c+t):
                if h2!=h: A[h,h2]=1
    for i,S in enumerate(pend):
        v=c+t+i
        for h in S: A[v,c+h]=A[c+h,v]=1
    return A
res=[]
for c in range(0,16):
  for t in range(1,5):
    hubs=range(t)
    options=[S for r in (1,2) for S in itertools.combinations(hubs,r)]
    for npend in range(1,4):
      for pend in itertools.combinations_with_replacement(options,npend):
        for ha in (True,False):
          for ce in (None,'K'):
            A=build(c,t,list(pend),ha,ce)
            if len(A)<4: continue
            s,k=slack(A)
            if s<1e-9 and s>-1e-9: continue
            res.append((s,len(A),k,c,t,pend,ha,ce))
res.sort(key=lambda r: r[0])
for r in res[:15]: print('%.7f n=%d k=%d core=%d%s hubs=%d pend=%s hubadj=%s'%(r[0],r[1],r[2],r[3],'K' if r[7] else 'I',r[4],r[5],r[6]))
print('negative:', sum(1 for r in res if r[0]<-1e-9), 'of', len(res))
