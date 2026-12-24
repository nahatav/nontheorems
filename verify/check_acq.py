"""Independent check of "T_n has no partition into K footprints" (arXiv 2612.32412): shares no code with src/dec2026.
Cells are triangles given by their three lattice points. Footprints come from the merge rule (a stack moves onto a neighbouring stack at least as high),
built bottom-up as (cells, root) pairs, not by playing the game. Weights are integers over a common denominator, checked on every footprint.
Cells are scanned column by column, not row by row. usage: check_acq.py N K"""
import sys
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csc_matrix
n,K=int(sys.argv[1]),int(sys.argv[2])
cells=[frozenset([(i,j),(i+1,j),(i,j+1)]) for i in range(n) for j in range(n-i)]+[frozenset([(i+1,j),(i,j+1),(i+1,j+1)]) for i in range(n) for j in range(n-1-i)]
assert len(cells)==n*n
cells.sort(key=lambda t:(sum(p[0] for p in t),sum(p[1] for p in t)));ix={t:i for i,t in enumerate(cells)}
edge={}
for t in cells:
    for p in t:edge.setdefault(t-{p},[]).append(ix[t])
nb=[set() for _ in cells]
for v in edge.values():
    if len(v)==2:nb[v[0]].add(v[1]);nb[v[1]].add(v[0])
# S[k] = set of (bitmask, root) such that the k tokens of the mask can be gathered on the root
S={1:{(1<<i,i) for i in range(n*n)}};by={1:{i:[1<<i] for i in range(n*n)}}
for k in range(2,17):
    new=set()
    for b in range(1,k//2+1):                    # the last move brings a stack of b onto one of k-b >= b
        for m,r in S[k-b]:
            for q in nb[r]:
                for m2 in by[b].get(q,()):
                    if not m&m2:new.add((m|m2,r))
    S[k]=new;by[k]={}
    for m,r in new:by[k].setdefault(r,[]).append(m)
    if not new:break
F=sorted({m for k in S for m,_ in S[k]});print("n",n,"footprint positions",len(F),"largest",max(bin(m).count("1") for m in F))
bits=lambda m:[i for i in range(n*n) if m>>i&1]
B=[bits(m) for m in F];A=csc_matrix((np.ones(sum(map(len,B))),([i for b in B for i in b],[j for j,b in enumerate(B) for _ in b])),shape=(n*n,len(F)))
y=linprog(-np.ones(n*n),A_ub=A.T,b_ub=np.ones(len(F)),bounds=(None,None),method="highs-ipm").x
Q=10**6;w=[int(np.floor(v*Q))-1 for v in y];cost=[Q-sum(w[i] for i in b) for b in B];assert min(cost)>=0   # exact integers from here on
lim=K*Q-sum(w);print("exact loss allowed",Fraction(lim,Q),float(Fraction(lim,Q)))
at=[[] for _ in cells]
for m,b,c in zip(F,B,cost):
    if c<=lim:at[b[0]].append((m,c))
cur={0:0};peak=1
for p in range(n*n):
    nx={}
    for s,c in cur.items():
        if s>>p&1:
            if nx.get(s,lim+1)>c:nx[s]=c
            continue
        for m,d in at[p]:
            if c+d<=lim and not s&m:
                t=s|m
                if nx.get(t,lim+1)>c+d:nx[t]=c+d
    cur=nx;peak=max(peak,len(cur))
    if not cur:print(f"T_{n} cannot be partitioned into {K} or fewer footprints (search died at cell {p} of {n*n}, peak {peak} states)");break
else:print(f"T_{n} CAN be partitioned into {K} footprints or fewer, peak {peak}")
