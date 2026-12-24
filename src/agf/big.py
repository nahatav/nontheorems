"""Certified interval bounds for invariants of large graphs; a statement fails only if lower(LHS) > upper(RHS).
Bounds used (all rigorous, eigenvalues numeric with a safety margin):
 gamma>=slater, gamma_t>=sub_total, Roman>=2n/(D+1), double Roman>=3n/(D+1) (D>=2), min maximal matching>=max(m/(2D-1),nu/2)
 burning: sum of the largest balls of radius 0..T-1 < n  =>  b>T;  b<=radius+1
 well-splitting: Haemers' separation bound with parts >= N/3;  PSD forcing Z+ >= treewidth >= ws-1 and >= min degree; Z,Zc,Zt >= Z+
 upper bounds come from explicit sets (greedy dominating / independent / forcing sets, checked by construction)."""
import sys,json,math,random,hashlib,itertools as it,numpy as np,networkx as nx
from fractions import Fraction as Fr
from stmts import load
import inv,fam
inf=float('inf')
class V:
    def __init__(s,lo,hi=None):s.lo=lo;s.hi=lo if hi is None else hi
    def __add__(s,o):o=o if isinstance(o,V) else V(o);return V(s.lo+o.lo,s.hi+o.hi)
    __radd__=__add__
    def __mul__(s,c):return V(s.lo*c,s.hi*c) if c>=0 else V(s.hi*c,s.lo*c)
    __rmul__=__mul__
    def __neg__(s):return V(-s.hi,-s.lo)
    def __repr__(s):f=lambda x:str(round(float(x),4)) if x not in(inf,-inf) else '?';return f(s.lo) if s.lo==s.hi else f'[{f(s.lo)},{f(s.hi)}]'
def forcing(A,S):
    n=len(A);B=np.zeros(n,bool);B[list(S)]=1
    while 1:
        w=(A[:,~B]).sum(1);f=[v for v in np.where(B&(w==1))[0]]
        if not f:return B
        for v in f:B|=A[v]>0
def bounds(G,cls_only=False,sp=True,R=random.Random(0)):
    X=inv.Inv(G);G=X.G;n=X.n;A=X.A;d=X.d;D=int(d.max());m=X['size'];B={}
    for k in 'order size maximum_degree minimum_degree average_degree slater sub_total_domination_number annihilation_number residue harmonic_index radius diameter average_shortest_path_length clique_number'.split():B[k]=V(X[k])
    dist=X.dist();sl=X['slater']
    if n<=400:B['triameter']=V(X['triameter'])
    else:
        a,b=np.unravel_index(dist.argmax(),dist.shape);B['triameter']=V(int(dist[a,b]+(dist[a]+dist[b]).max()),3*X['diameter'])
    # greedy dominating set, repaired variants
    def greedy(M):
        un=np.ones(n,bool);S=[]
        while un.any():
            c=M[:,un].sum(1);c=c+np.random.rand(n)*.5;v=int(c.argmax());S.append(v);un&=M[v]==0
        return S
    g=min((greedy(A+X.I) for _ in range(5)),key=len);t=min((greedy(A) for _ in range(5)),key=len)
    B['domination_number']=V(sl,len(g));B['total_domination_number']=V(max(2,X['sub_total_domination_number']),len(t));B['roman_domination_number']=V(max(-(-2*n//(D+1)),sl+1),min(2*len(g),n))
    B['double_roman_domination_number']=V(max(-(-3*n//(D+1)) if D>1 else 0,3),3*len(g))
    # independent sets (random greedy maximal)
    best=0;ind=n
    for _ in range(20):
        p=np.random.permutation(n);bl=np.zeros(n,bool);c=0
        for v in p:
            if not bl[v]:c+=1;bl|=(A[v]>0);bl[v]=1
        best=max(best,c);ind=min(ind,c)
    nu=X['matching_number'];w=np.linalg.eigvalsh(A.astype(float));ah=n-nu
    if D==d.min():ah=min(ah,int(n*(-w[0])/(D-w[0])+1e-6))
    B['independence_number']=V(best,ah);B['vertex_cover_number']=V(n-ah,n-best);B['independent_domination_number']=V(sl,ind)
    B['matching_number']=V(nu);B['edge_cover_number']=V(n-nu)
    mm=n
    E=list(G.edges)
    for _ in range(20):
        random.shuffle(E);u=set();c=0
        for a,b in E:
            if a not in u and b not in u:u|={a,b};c+=1
        mm=min(mm,c)
    B['min_maximal_matching_number']=V(max(-(-m//(2*D-1)),(nu+1)//2),mm)
    om=X['clique_number'];gc=min(max(nx.greedy_color(G,strategy=q).values())+1 for q in('DSATUR','largest_first'));B['chromatic_number']=V(om if m==0 or X['bipartite'] or om>2 else 3,2 if X['bipartite'] else gc)
    B['vertex_clique_cover_number']=V(n-nu) if om==2 else V(max(best,-(-n//om)),n-nu)
    T=0;s=0;mx=[int((dist<=r).sum(1).max()) for r in range(X['radius']+1)]
    for r in range(len(mx)):
        s+=mx[r]
        if s<n:T=r+1
        else:break
    B['burning_number']=V(T+1,X['radius']+1)
    for k in('outer_connected_domination_number','restrained_domination_number'):B[k]=V(sl,n)
    # spectral
    L=np.diag(d)-A;l=np.linalg.eigvalsh(L.astype(float));a2,ln=l[1],l[-1];wl=1
    rho=((ln-a2)/(ln+a2))**2+1e-9
    for s in range(1,n):   # is |S|=s impossible?  any split of N=n-s vertices has a part a with (N-2)/3<=a<=(N+1)/2 ... use the least product
        N=n-s;a=max(1,(N-2)//3);b=N-a
        if N<9 or a*b<=rho*(n-a)*(n-b):break
        wl=s+1
    B['well_splitting_number']=V(wl,n);zl=max(int(d.min()),wl-1,1)
    zs=n
    if n<=700:
        for _ in range(3):   # greedy zero forcing: grow from a vertex, always adding the neighbours needed by the cheapest vertex
            S={R.randrange(n)};C=forcing(A,S)
            while not C.all():
                w1=A[:,~C].sum(1).astype(float);w1[w1==0]=99;w1[~C]+=1;v=int((w1+np.random.rand(n)*.3).argmin())
                if not C[v]:S.add(v);C[v]=1
                nb=np.where((A[v]>0)&~C)[0]
                S|=set(map(int,nb[1:]));C[nb[1:]]=1;C=forcing(A,np.where(C)[0])
            zs=min(zs,len(S))
    B['positive_semidefinite_zero_forcing_number']=V(zl,zs);B['zero_forcing_number']=V(zl,zs);B['connected_zero_forcing_number']=V(zl,n);B['total_zero_forcing_number']=V(max(2,zl),n)
    B['power_domination_number']=V(1,min(len(g),zs));B['two_forcing_number']=V(1,zs)
    e=1e-7;f=lambda x:V(x-e,x+e)
    B['algebraic_connectivity']=f(a2);B['largest_laplacian_eigenvalue']=f(ln);B['spectral_radius']=f(w[-1]);B['second_largest_adjacency_eigenvalue']=f(w[-2]);B['smallest_adjacency_eigenvalue']=f(w[0]);B['zero_adjacency_eigenvalues_count']=V(int((abs(w)<1e-7).sum()))
    return X,B
class DD(dict):
    def __missing__(s,k):return V(-inf,inf)
def check(G,L,name,hits,big=60):
    X,B=bounds(G);B=DD(B);n=X.n;cl={}
    for s in L:
        ok=True
        for c in s['cls']:
            if c not in cl:cl[c]=(False if c=='cograph' and n>big else bool(X[c]))
            if not cl[c]:ok=False;break
        if not ok:continue
        a,b=eval(s['l'],{'I':B,'Fr':Fr}),eval(s['r'],{'I':B,'Fr':Fr});a=a if isinstance(a,V) else V(a);b=b if isinstance(b,V) else V(b)
        if a.lo>b.hi+1e-6 and (s['text'] not in hits or hits[s['text']][0]>n):hits[s['text']]=(n,name,{k:str(B[k]) for k in s['names']})
def hubcycles(k,L):
    G=nx.Graph()
    for i in range(k):nx.add_cycle(G,['c']+[(i,j) for j in range(L-1)])
    return G
def pool():
    for k,L_ in it.product((2,4,8,14,20),(4,5,6,8,10,12,16,20,24)):yield f'{k} cycles C{L_} at a hub',hubcycles(k,L_)
    for d_ in range(3,9):
        for n in (24,40,60,100,200,400,900):yield f'random {d_}-regular n={n} seed 1',nx.random_regular_graph(d_,n,seed=1)
    for n in (6,10,16,30,60,120,250):
        H=nx.random_regular_graph(3,n,seed=1);yield f'line graph of random cubic n={n} seed 1',nx.line_graph(H);yield f'random cubic n={n} seed 1, vertices to triangles',fam.tri_replace(H);yield f'line graph of random 5-regular n={n} seed 1',nx.line_graph(nx.random_regular_graph(5,n,seed=1))
        for q in (3,4,5):
            G=nx.Graph();R=random.Random(1)
            while not (len(G)==2*n and all(x==q for _,x in G.degree)):
                G=nx.Graph()
                ps=[]
                while len(ps)<q:
                    p=list(range(n));R.shuffle(p)
                    if all(p[i]!=o[i] for o in ps for i in range(n)) or n<8 and False:ps.append(p)
                    elif q>3 and len(ps)==q-1:ps=ps  # retry the last permutation
                for p in ps:G.add_edges_from((i,n+p[i]) for i in range(n))
            yield f'random bipartite {q}-regular n={2*n} seed 1',G
    for n in range(5,80):yield f'C{n}',nx.cycle_graph(n);yield f'P{n}',nx.path_graph(n)
    for a in (3,4,6,10,16):
        yield f'grid {a}x{a}',nx.convert_node_labels_to_integers(nx.grid_2d_graph(a,a));yield f'triangular grid {a}',nx.convert_node_labels_to_integers(nx.triangular_lattice_graph(a,2*a))
        yield f'prism C{2*a}',nx.circular_ladder_graph(2*a);yield f'torus {a}x{a}',nx.convert_node_labels_to_integers(nx.grid_2d_graph(a,a,periodic=True));yield f'long prism {6*a}',nx.circular_ladder_graph(6*a);yield f'hex {a}',nx.convert_node_labels_to_integers(nx.hexagonal_lattice_graph(a,a))
        for q in (2,3,5):yield f'C{2*a+1}[K{q}]',fam.blow(nx.cycle_graph(2*a+1),[q]*(2*a+1),[True]*(2*a+1));yield f'C{4*a}[{q}K1]',fam.blow(nx.cycle_graph(4*a),[q]*4*a,[False]*4*a)
        yield f'binary tree depth {min(a,8)}',nx.balanced_tree(2,min(a,8));yield f'cubic tree-like {a}',nx.full_rary_tree(3,a*a)
    for a in range(2,9):yield f'K{a},{a}',nx.complete_bipartite_graph(a,a);yield f'K{a+1}',nx.complete_graph(a+1);yield f'star {a}',nx.star_graph(a);yield f'Q{min(a,8)}',nx.convert_node_labels_to_integers(nx.hypercube_graph(min(a,8)))
if __name__=='__main__':
    S,part,parts=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);M=json.load(open(S+'/mentioned.json',encoding='utf8'));L=[s for s in load(S) if s['text'] not in M];np.random.seed(0);random.seed(0);H={}
    import time;t=time.time()
    for i,(nm,G) in enumerate(pool()):
        if i%parts!=part:continue
        if time.time()-t>95:print('stopped early at',i,nm);break
        G=nx.convert_node_labels_to_integers(nx.Graph(G))
        if not nx.is_connected(G):continue
        check(G,L,nm,H)
    json.dump(H,open(f'{S}/big_{part}.json','w',encoding='utf8'),ensure_ascii=False)
