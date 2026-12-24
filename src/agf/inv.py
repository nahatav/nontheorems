"""Exact invariants (graphcalc definitions) for AutoGraphForge statements on connected graphs. Integer programs via HiGHS."""
import numpy as np,networkx as nx
from fractions import Fraction as Fr
from scipy.optimize import milp,LinearConstraint,Bounds
def ilp(c,A,lo,hi=None):
    n=len(c);r=milp(c,constraints=LinearConstraint(A,lo,np.inf if hi is None else hi),integrality=np.ones(n),bounds=Bounds(0,1),options=dict(time_limit=3))
    if r.status!=0:raise TimeoutError
    return int(round(r.fun))
class Inv(dict):
    def __init__(s,G):
        G=nx.convert_node_labels_to_integers(G);s.G=G;s.n=len(G);s.A=nx.to_numpy_array(G,dtype=int);s.d=s.A.sum(1);s.I=np.eye(s.n,dtype=int)
    def __missing__(s,k):
        try:v=getattr(s,'f_'+k)()
        except (AttributeError,TimeoutError) as e:
            if isinstance(e,AttributeError) and hasattr(s,'f_'+k):raise
            v=None
        s[k]=v;return v
    f_nontrivial=lambda s:s.n>1
    f_connected=lambda s:True
    f_order=lambda s:s.n
    f_size=lambda s:int(s.d.sum())//2
    f_maximum_degree=lambda s:int(s.d.max())
    f_minimum_degree=lambda s:int(s.d.min())
    f_average_degree=lambda s:Fr(int(s.d.sum()),s.n)
    f_regular=lambda s:s.d.min()==s.d.max()
    f_cubic=lambda s:s.d.min()==s.d.max()==3
    f_subcubic=lambda s:s.d.max()<=3
    f_eulerian=lambda s:not (s.d%2).any()
    f_bipartite=lambda s:nx.is_bipartite(s.G)
    f_chordal=lambda s:nx.is_chordal(s.G)
    f_tree=lambda s:nx.is_tree(s.G)
    f_planar=lambda s:nx.check_planarity(s.G)[0]
    f_triangle_free=lambda s:s['clique_number']<3
    f_K_4_free=lambda s:s['clique_number']<4
    f_claw_free=lambda s:all(max((len(c) for c in nx.find_cliques(nx.complement(s.G.subgraph(s.G[v])))),default=0)<3 for v in s.G)
    def f_cograph(s):
        def co(G):
            if len(G)<2:return True
            c=list(nx.connected_components(G))
            if len(c)==1:
                H=nx.complement(G);c=list(nx.connected_components(H))
                if len(c)==1:return False
            return all(co(G.subgraph(x).copy()) for x in c)
        return co(s.G)
    f_clique_number=lambda s:max(len(c) for c in nx.find_cliques(s.G))
    def dist(s):
        if not hasattr(s,'D'):s.D=np.array(nx.floyd_warshall_numpy(s.G)).astype(int)
        return s.D
    f_radius=lambda s:int(s.dist().max(1).min())
    f_diameter=lambda s:int(s.dist().max())
    f_average_shortest_path_length=lambda s:Fr(int(s.dist().sum()),s.n*(s.n-1))
    def f_triameter(s):
        D=s.dist();return int(max((D[i][:,None]+D[i][None,:]+D).max() for i in range(s.n))) if s.n>2 else None
    f_slater=lambda s:next(t for t in range(s.n+1) if t+sum(sorted(s.d)[::-1][:t])>=s.n)
    f_sub_total_domination_number=lambda s:next(t for t in range(s.n+1) if sum(sorted(s.d)[::-1][:t])>=s.n)
    f_annihilation_number=lambda s:max(t for t in range(s.n+1) if sum(sorted(s.d)[:t])<=s['size'])
    def f_residue(s):
        d=sorted(map(int,s.d),reverse=True)
        while d[0]:x=d.pop(0);d=sorted([y-1 for y in d[:x]]+d[x:],reverse=True)
        return len(d)
    f_harmonic_index=lambda s:sum(Fr(2,int(s.d[u]+s.d[v])) for u,v in s.G.edges)
    f_matching_number=lambda s:len(nx.max_weight_matching(s.G,maxcardinality=True))
    f_edge_cover_number=lambda s:s.n-s['matching_number']
    f_domination_number=lambda s:ilp(np.ones(s.n),s.A+s.I,1)
    f_total_domination_number=lambda s:ilp(np.ones(s.n),s.A,1)
    def f_independence_number(s):
        E=list(s.G.edges);M=np.zeros((len(E),s.n));
        for i,(u,v) in enumerate(E):M[i,u]=M[i,v]=1
        return -ilp(-np.ones(s.n),M,-np.inf,1)
    f_vertex_cover_number=lambda s:s.n-s['independence_number']
    def f_independent_domination_number(s):
        E=list(s.G.edges);M=np.zeros((len(E),s.n));
        for i,(u,v) in enumerate(E):M[i,u]=M[i,v]=1
        return ilp(np.ones(s.n),np.vstack([s.A+s.I,-M]),np.r_[np.ones(s.n),-np.ones(len(E))])
    f_restrained_domination_number=lambda s:ilp(np.ones(s.n),np.vstack([s.A+s.I,s.I-s.A]),np.r_[np.ones(s.n),1-s.d])
    f_roman_domination_number=lambda s:ilp(np.r_[np.ones(s.n),2*np.ones(s.n)],np.hstack([s.I,s.I+s.A]),1)
    f_double_roman_domination_number=lambda s:ilp(np.r_[2*np.ones(s.n),3*np.ones(s.n)],np.hstack([2*s.I+s.A,2*s.I+2*s.A]),2)
    def f_min_maximal_matching_number(s):
        E=list(s.G.edges);m=len(E)
        if m>260:return None
        M=np.array([[1 if set(e)&set(f) else 0 for f in E] for e in E]);V=np.array([[1 if v in e else 0 for e in E] for v in range(s.n)])
        return ilp(np.ones(m),np.vstack([M,-V]),np.r_[np.ones(m),-np.ones(s.n)])
    def f_burning_number(s):
        D=s.dist();T=1
        while True: # T rounds: source of round t covers radius T-t. Repeating a burnt source only helps less, so covering suffices.
            if sum(min(s.n,int((D<=r).sum(1).max())) for r in range(T))>=s.n:
                M=np.hstack([(D<=r).astype(int) for r in range(T)]);R=np.zeros((T,s.n*T))
                for r in range(T):R[r,r*s.n:(r+1)*s.n]=-1
                r=milp(np.zeros(s.n*T),constraints=LinearConstraint(np.vstack([M,R]),np.r_[np.ones(s.n),-np.ones(T)],np.inf),integrality=np.ones(s.n*T),bounds=Bounds(0,1),options=dict(time_limit=3))
                if r.status==0:return max(T,1)
                if r.status!=2:raise TimeoutError
            T+=1
    def f_chromatic_number(s):
        lo=s['clique_number'];hi=min(max(nx.greedy_color(s.G,strategy=t).values())+1 for t in ('DSATUR','largest_first','smallest_last'))
        if s['bipartite']:return 2 if s.n>1 else 1
        return lo if lo==hi else None
    def f_vertex_clique_cover_number(s):
        if s['chordal'] or s['cograph'] or s['bipartite']:return s['independence_number']
        if s['triangle_free']:return s['edge_cover_number']
        return None
    def rainbow(s,k): # graphcalc's version: a coloured vertex has ONE colour (differs from the textbook definition)
        n=s.n;R=[];lo=[]
        c=np.ones(n*k);O=np.zeros((n,n*k))
        for v in range(n):O[v,[v*k+i for i in range(k)]]=-1
        for i in range(k):
            M=np.zeros((n,n*k));M[:,i::k]=s.A;R.append(M-O)   # sum_{u in N(v)} f(u,i) + coloured(v) >= 1
        return ilp(c,np.vstack(R+[O]),np.r_[np.ones(n*k),-np.ones(n)])
    f_two_rainbow_domination_number=lambda s:s.rainbow(2)
    f_three_rainbow_domination_number=lambda s:s.rainbow(3)
