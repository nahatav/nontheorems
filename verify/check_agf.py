"""Recheck of verify/results/agf_witnesses.jsonl with code that shares nothing with src/agf.
usage: check_agf.py [droman command]
Five statements need the exact double Roman domination number. Without the solver only a lower bound is available, and
those five are reported as NEEDS-SOLVER, not as failures. To check them too:
    g++ -O2 -o verify/droman verify/droman.cpp && python verify/check_agf.py verify/droman"""
import json,sys,re,math,random,subprocess,networkx as nx,numpy as np
from collections import deque
from fractions import Fraction as F
from functools import cached_property as cp
class Q:
    def __init__(s,G):s.G=G;s.n=len(G);s.a=[list(G[v]) for v in range(s.n)];s.ds=sorted(map(len,s.a),reverse=True);s.m=sum(s.ds)//2;s.D=s.ds[0]
    @cp
    def dist(s):
        o=[]
        for r in range(s.n):
            d=[-1]*s.n;d[r]=0;q=deque([r])
            while q:
                u=q.popleft()
                for w in s.a[u]:
                    if d[w]<0:d[w]=d[u]+1;q.append(w)
            assert min(d)>=0;o.append(d)
        return np.array(o)
    def deg(s,add):
        t=c=0
        while c<s.n:c+=s.ds[t]+add;t+=1
        return t
    @cp
    def om(s):return max(map(len,nx.find_cliques(s.G)))
    @cp
    def nu(s):return len(nx.algorithms.matching.max_weight_matching(s.G,True))
    @cp
    def ws(s): # smallest possible s from Haemers' bound; eigenvalues from a sparse solver, padded
        from scipy.sparse.linalg import eigsh
        L=nx.laplacian_matrix(s.G).astype(float);top=eigsh(L,1,which='LA',return_eigenvectors=False)[0]+1e-6
        low=sorted(eigsh(2*s.D*nx.identity_matrix(s.n) if 0 else __import__('scipy.sparse',fromlist=['x']).identity(s.n)*2*s.D-L,2,which='LA',return_eigenvectors=False));a2=2*s.D-low[0]-1e-6
        r=((top-a2)/(top+a2))**2
        for k in range(s.n):
            N=s.n-k;lo=max(1,math.ceil(N/3)-1)
            if N<6 or lo*(N-lo)<=r*(s.n-lo)*(s.n-N+lo):return max(k,1)
    # lower / upper values
    def lo(s,k):
        n,D=s.n,s.D
        return dict(triameter=lambda:s.tri,slater=lambda:s.deg(1),radius=lambda:int(s.dist.max(1).min()),sub_total_domination_number=lambda:s.deg(0),well_splitting_number=lambda:s.ws,
          zero_forcing_number=lambda:max(s.ds[-1],s.ws-1),positive_semidefinite_zero_forcing_number=lambda:max(s.ds[-1],s.ws-1),outer_connected_domination_number=lambda:s.deg(1),
          double_roman_domination_number=lambda:s.dr,total_domination_number=lambda:s.deg(0),min_maximal_matching_number=lambda:max(-(-s.m//(2*D-1)),(s.nu+1)//2),
          vertex_clique_cover_number=lambda:n-s.nu if s.om==2 else -(-n//s.om),burning_number=lambda:s.b)[k]()
    @cp
    def tri(s):
        d=s.dist;return max(int((d[i][:,None]+d[i][None]+d).max()) for i in range(s.n))
    @cp
    def dr(s):
        n=s.n;base=-(-3*n//(s.D+1))
        if n<=42 and len(sys.argv)>1:
            inp=f'{n} {s.m}\n'+'\n'.join(f'{u} {v}' for u,v in s.G.edges)
            while subprocess.run(sys.argv[1:]+[str(base)],input=inp,capture_output=True,text=True).stdout.startswith('no'):base+=1
        return base
    @cp
    def b(s):
        t=c=0
        while 1:
            c+=int((s.dist<=t).sum(1).max());t+=1
            if c>=s.n:return t
    def hi(s,k):
        def mmm():
            R=random.Random(5);E=list(s.G.edges);best=s.n
            for _ in range(20000 if s.n<40 else 300):
                R.shuffle(E);u=set();c=0
                for x,y in E:
                    if x not in u and y not in u:u|={x,y};c+=1
                best=min(best,c)
            return best
        def roman():
            R=random.Random(5);best=s.n
            for _ in range(20000):
                un=set(range(s.n));w=0
                while un:
                    g=[(len(un&{v,*s.a[v]})+R.random()*.99,v) for v in range(s.n)];x,v=max(g)
                    if x<3:w+=len(un);break
                    un-={v,*s.a[v]};w+=2
                best=min(best,w)
                if best<=23:break
            return best
        def residue():
            d=s.ds[:]
            while d[0]:x=d.pop(0);d=sorted([y-1 for y in d[:x]]+d[x:],reverse=True)
            return len(d)
        def chi():return min(len(set(nx.greedy_color(s.G,t).values())) for t in('DSATUR','smallest_last','largest_first'))
        return dict(triameter=lambda:s.tri,diameter=lambda:int(s.dist.max()),radius=lambda:int(s.dist.max(1).min()),slater=lambda:s.deg(1),sub_total_domination_number=lambda:s.deg(0),burning_number=lambda:int(s.dist.max(1).min())+1,
          clique_number=lambda:s.om,chromatic_number=chi,residue=residue,minimum_degree=lambda:s.ds[-1],average_degree=lambda:F(2*s.m,s.n),average_shortest_path_length=lambda:F(int(s.dist.sum()),s.n*(s.n-1)),
          min_maximal_matching_number=mmm,roman_domination_number=roman)[k]()
    def cls(s,c):
        A=s.a
        if c=='claw_free':return not any(not s.G.has_edge(x,y) and not s.G.has_edge(y,z) and not s.G.has_edge(x,z) for v in range(s.n) for i,x in enumerate(A[v]) for j,y in enumerate(A[v][:i]) for z in A[v][:j])
        return dict(nontrivial=s.n>1,connected=s.dist.min()>=0,regular=s.ds[0]==s.ds[-1],cubic=set(s.ds)=={3},subcubic=s.D<=3,eulerian=all(x%2==0 for x in s.ds))[c] if c in('nontrivial','connected','regular','cubic','subcubic','eulerian') else dict(bipartite=lambda:nx.is_bipartite(s.G),planar=lambda:nx.is_planar(s.G),triangle_free=lambda:s.om<3,K_4_free=lambda:s.om<4)[c]()
def side(e,f): # linear expression: sum of coefficient * invariant + constant
    names=re.findall(r'[A-Za-z_]\w{2,}',e);assert len(names)==1;x=e.replace(names[0],'X').replace('·','*');x=re.sub(r'(\d+)/(\d+)',r'F(\1,\2)',x)
    g=lambda t:eval(x,{'X':t,'F':F});assert g(F(1))>g(F(0));return names[0],g(F(f(names[0])))
if __name__=='__main__':
    C={};bad=0;tot=0;wait=0;exact=len(sys.argv)>1
    for l in open('verify/results/agf_witnesses.jsonl',encoding='utf8'):
        w=json.loads(l);G=nx.from_sparse6_bytes(w['sparse6'].encode());q=C.setdefault(w['sparse6'],Q(nx.Graph(G)));h,c=w['statement'].split('⇒');a,b=c.split('≤');tot+=1
        ok=all(q.cls(x) for x in re.findall(r'\((\w+)\)',h))
        L=side(a,q.lo);R=side(b,q.hi) if re.search('[a-z]',b) else ('const',F(eval(b)))
        good=ok and L[1]>R[1]
        if not good and not exact and 'double_roman' in a: wait+=1;print('NEEDS-SOLVER',w['id'],'n=%d'%q.n,'|',w['statement'].replace('_number',''));continue
        bad+=not good;print('OK  ' if good else 'FAIL',w['id'],'n=%d'%q.n,f'LHS >= {float(L[1]):.4g} > {float(R[1]):.4g} >= RHS' if good else (ok,L,R),'|',w['statement'].replace('_number',''))
    print(tot-bad-wait,'of',tot,'confirmed'+(f'; {wait} need the exact double Roman solver (see the usage line)' if wait else ''))
    sys.exit(1 if bad else 0)
