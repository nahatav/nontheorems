"""Certificates that Borg's star conjecture holds below its first failures (arXiv 1304.6563).
part 1: k-part partitions, every n <= 28 except (8,3): networkx Hopcroft-Karp matching, or an exact maximum clique (integers) when no perfect matching exists.
part 2 (args: all a b): unrestricted partitions, a <= n <= b: a flow is computed, then its feasibility and total are rechecked in integers."""
import sys,itertools as I,numpy as np,networkx as nx
from collections import Counter
def gen(n,k,lo=1):                    # nondecreasing tuples
    if k==1:
        if n>=lo:yield (n,)
        return
    for a in range(lo,n//k+1):
        for r in gen(n-a,k-1,a):yield (a,)+r
if sys.argv[1]!='all':
    a,b=int(sys.argv[1]),int(sys.argv[2]);M=C=0;bad=[]
    for n in range(a,b+1):
        for k in range(2,n+1):
            P=[frozenset(p) for p in gen(n,k)];U=[i for i,p in enumerate(P) if 1 not in p];W=[i for i,p in enumerate(P) if 1 in p]
            G=nx.Graph();G.add_nodes_from(U);G.add_nodes_from(W);G.add_edges_from((u,w) for u in U for w in W if not P[u]&P[w])
            if not U or len(nx.bipartite.hopcroft_karp_matching(G,U))==2*len(U):M+=1;continue
            c=Counter(P);H=nx.Graph();H.add_nodes_from((p,{'w':x}) for p,x in c.items());H.add_edges_from((p,q) for p,q in I.combinations(c,2) if p&q)
            v=nx.max_weight_clique(H,'w')[1];C+=1
            if v>len(W):bad.append((n,k,v,len(W)))
    print(f'n {a}..{b}: settled by matching {M}, by exact clique {C}, star beaten at (n,k,max,star):',bad)
else:
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import maximum_flow
    for n in range(int(sys.argv[2]),int(sys.argv[3])+1):
        c=Counter();st=[(n,n,0)]
        def rec(r,m,s):               # choose distinct parts with multiplicity
            if r==0:c[s]+=1;return
            for p in range(min(r,m),0,-1):
                if p==1:c[s|2]+=1;break
                for q in range(p,r+1,p):rec(r-q,p-1,s|1<<p)
        rec(n,n,0);A=[s for s in c if not s&2];B=[s for s in c if s&2];Bn=np.array(B);na,nb=len(A),len(B);rng=np.random.default_rng(7);r,d,w=[],[],[]
        for i,x in enumerate(A):
            J=np.nonzero((Bn&x)==0)[0]
            if len(J)>300:J=rng.choice(J,300,replace=False)
            r+=[i+1]*len(J);d+=(J+na+1).tolist();w+=[c[x]]*len(J)
        r+=[0]*na+list(range(na+1,na+nb+1));d+=list(range(1,na+1))+[na+nb+1]*nb;w+=[c[x] for x in A]+[c[x] for x in B]
        F=maximum_flow(csr_matrix((np.array(w,dtype=np.int32),(r,d)),shape=(na+nb+2,)*2),0,na+nb+1).flow.tocoo();o=Counter();i_=Counter();tot=0
        for u,v,f in zip(F.row.tolist(),F.col.tolist(),F.data.tolist()):
            if f>0 and 1<=u<=na<v<=na+nb:assert not A[u-1]&B[v-na-1];o[u]+=f;i_[v]+=f;tot+=f
        assert all(o[u]<=c[A[u-1]] for u in o) and all(i_[v]<=c[B[v-na-1]] for v in i_);W=sum(c[x] for x in A)
        print(f'n={n}: partitions {sum(c.values())}, star {sum(c[x] for x in B)}, without 1 {W}, matched {tot}, so every intersecting family has at most star + {W-tot}',flush=True)
