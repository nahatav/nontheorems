"""Exact graph invariants by integer programming (HiGHS), following the WOWII definitions page."""
import networkx as nx, numpy as np, itertools as I
from fractions import Fraction as Fr
from scipy.optimize import milp, LinearConstraint, Bounds
def ilp(c,rows,n,fix={}):
    """minimise c.x over 0/1 x; rows = (coeff dict, lo, hi). Returns (value, x) or None."""
    A=np.zeros((max(len(rows),1),n));lo=np.full(len(A),-np.inf);hi=np.full(len(A),np.inf)
    for r,(d,l,h) in enumerate(rows):
        for k,v in d.items():A[r,k]+=v
        lo[r],hi[r]=l,h
    lb=np.zeros(n);ub=np.ones(n)
    for k,v in fix.items():lb[k]=ub[k]=v
    s=milp(c,constraints=LinearConstraint(A,lo,hi),integrality=np.ones(n),bounds=Bounds(lb,ub),options={'mip_rel_gap':0})
    if s.x is None:return None
    x=np.round(s.x).astype(int);y=A@x
    assert (y>=lo-1e-9).all() and (y<=hi+1e-9).all()
    return int(np.dot(c,x)),x
INF=np.inf
def rel(G):return nx.convert_node_labels_to_integers(G)
def gamma(G):
    G=rel(G);n=len(G);return 0 if n==0 else ilp(np.ones(n),[({**{u:1 for u in G[v]},v:1},1,INF) for v in G],n)[0]
def gamma_t(G):G=rel(G);n=len(G);return ilp(np.ones(n),[({u:1 for u in G[v]},1,INF) for v in G],n)[0]
def gamma_2(G):G=rel(G);n=len(G);return ilp(np.ones(n),[({**{u:1 for u in G[v]},v:2},2,INF) for v in G],n)[0]
def idom(G):
    G=rel(G);n=len(G);return ilp(np.ones(n),[({u:1,v:1},0,1) for u,v in G.edges]+[({**{u:1 for u in G[v]},v:1},1,INF) for v in G],n)[0]
def alpha(G):G=rel(G);n=len(G);return 0 if n==0 else -ilp(-np.ones(n),[({u:1,v:1},0,1) for u,v in G.edges],n)[0]
def alpha_2(G):
    G=rel(G);n=len(G);return -ilp(-np.ones(n),[({**{u:1 for u in G[v]},v:G.degree(v)},-INF,1+G.degree(v)) for v in G],n)[0]
def mu(G):return len(nx.max_weight_matching(G,maxcardinality=True))
def crit_union(G):
    """Union of all maximum critical independent sets."""
    V=list(G);G=rel(G);n=len(G);R=[({n+w:1,v:-1},0,INF) for v in G for w in G[v]]+[({u:1,v:1},0,1) for u,v in G.edges]
    c=np.r_[-np.ones(n),np.ones(n)];d=-ilp(c,R,2*n)[0]
    R.append(({**{v:1 for v in range(n)},**{n+v:-1 for v in range(n)}},d,INF));c2=np.r_[-np.ones(n),np.zeros(n)];a=-ilp(c2,R,2*n)[0]
    R.append(({v:1 for v in range(n)},a,INF));return [V[v] for v in range(n) if ilp(c2,R,2*n,{v:1}) is not None]
def WP(G):
    d=sorted(k for _,k in G.degree);n=len(d);return max(k for k in range(1,n+1) if k+d[k-1]<=n)
def hh_first_zero(G):
    d=sorted((k for _,k in G.degree),reverse=True);k=0
    while 0 not in d:
        t=d.pop(0);k+=1
        for j in range(t):d[j]-=1
        d.sort(reverse=True)
    return k
def lam_comp(G,v):  # independence number of the neighbourhood of v in the complement = clique number of G-N[v]
    H=G.subgraph(set(G)-set(G[v])-{v});return max((len(c) for c in nx.find_cliques(H)),default=0)
def tri(G):return nx.triangles(G)
def k4(G):return {v:sum(1 for c in I.combinations(G[v],3) if all(G.has_edge(a,b) for a,b in I.combinations(c,2))) for v in G}
def ndom(G):
    N={v:set(G[v])|{v} for v in G};return [v for v in G if any(N[u]<=N[v] for u in G[v])]
def dist_avg(G,A):
    x=[d for a in A for d in nx.single_source_shortest_path_length(G,a).values() if d>0];return Fr(sum(x),len(x))
def ceil(x):return -((-x)//1)
