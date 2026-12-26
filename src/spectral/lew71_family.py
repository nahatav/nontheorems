"""Lew Conjecture 7.1: the hub-and-pendant family of the near-extremal graphs at 10 and 11 vertices.
Two adjacent hubs joined to a threshold core, each hub with its own pendant vertex; prints the smallest slack
found over random and structured cores for each order up to the argument."""
import numpy as np, itertools, random, sys
def slack(A):
    n=len(A); d=A.sum(1); m=d.sum()/2; ev=np.sort(np.linalg.eigvalsh(np.diag(d)-A))[::-1]
    ds=np.sort(d)[::-1]; S=np.cumsum(ev); best=(9e9,0)
    for k in range(1,n+1):
        ms=np.minimum(ds[:k],k).sum(); s=m+k/2+ms/2-S[k-1]
        if s<best[0]: best=(s,k)
    return best
def threshold(seq):
    # seq of 0/1: add isolated (0) or dominating (1) vertex
    n=len(seq); A=np.zeros((n,n),int)
    for i,b in enumerate(seq):
        if b: A[i,:i]=A[:i,i]=1
    return A
def build(core):
    c=len(core); n=c+4; A=np.zeros((n,n),int)
    A[:c,:c]=core; h1,h2,p1,p2=c,c+1,c+2,c+3
    for h in (h1,h2): A[h,:c]=A[:c,h]=1
    A[h1,h2]=A[h2,h1]=1; A[h1,p1]=A[p1,h1]=1; A[h2,p2]=A[p2,h2]=1
    return A
random.seed(1)
best_by_n={}
for c in range(3,int(sys.argv[1])):
    best=(9e9,None)
    seqs=[tuple(random.randint(0,1) for _ in range(c)) for _ in range(400)] + [tuple([0]*(c-j)+[1]*j) for j in range(c+1)] + [tuple([1]+[0]*(c-1-j)+[1]*j) for j in range(c)]
    for s in seqs:
        v,k=slack(build(threshold(s)))
        if v<best[0]: best=(v,k,s)
    print(c+4, '%.6f k=%d'%(best[0],best[1]), ''.join(map(str,best[2])), flush=True)
