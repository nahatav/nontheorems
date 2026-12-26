"""check_agf2.py CANDIDATES.json OUT.jsonl : independent recheck. To recheck the stored results, pass verify/results/agf_witnesses2.jsonl as CANDIDATES (with any OUT path) (own parser, own bounds, verify/exact.cpp for graphs with at most 34 vertices)."""
import json,sys,re,hashlib,subprocess,math,random,numpy as np,networkx as nx
from fractions import Fraction as F
sys.argv,av=sys.argv[:1],sys.argv;import check_agf as c1;sys.argv=av
class Unknown(Exception):pass
class I:
    def __init__(s,a,b=None):s.a=a;s.b=a if b is None else b
    def __add__(s,o):o=o if isinstance(o,I) else I(o);return I(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __rmul__(s,k):return I(k*s.a,k*s.b) if k>0 else I(k*s.b,k*s.a)
    def __neg__(s):return I(-s.b,-s.a)
def cmp_(op,x,y):
    x=x if isinstance(x,I) else I(x);y=y if isinstance(y,I) else I(y)
    if op=='<=':t,f=x.b<=y.a,x.a>y.b
    elif op=='<':t,f=x.b<y.a,x.a>=y.b
    else:t,f=x.a==x.b==y.a==y.b,x.a>y.b or x.b<y.a
    if not(t or f):raise Unknown
    return t
CL='nontrivial connected regular cubic subcubic eulerian bipartite chordal tree planar triangle_free K_4_free claw_free cograph'.split()
def ev(side,val,cls):
    """recursive descent over: atoms joined by the two 'and' signs, an atom being a class, a negated class or a relation"""
    s=side.strip();d=0;cut=[]
    for i,ch in enumerate(s):
        d+={'(':1,')':-1}.get(ch,0)
        if d==0 and ch in '∧&':cut.append(i)
    if cut:
        p=[s[a+1:b] for a,b in zip([-1]+cut,cut+[len(s)])];r=[]
        for x in p:r.append(ev(x,val,cls))
        return all(r)
    d=0
    for i,ch in enumerate(s):
        d+={'(':1,')':-1}.get(ch,0)
        if d==0 and ch in '≤<=':
            py=lambda e:eval(re.sub(r'[a-z][a-z_]{3,}',lambda m:f'v("{m[0]}")',re.sub(r'(\d+)/(\d+)',r'F(\1,\2)',e).replace('·','*')).strip(),{'v':val,'F':F})
            return cmp_({'≤':'<=','<':'<','=':'=='}[ch],py(s[:i]),py(s[i+1:]))
    if s[0]=='¬':return not ev(s[1:],val,cls)
    if s in CL:return cls(s)
    assert s[0]=='(' and s[-1]==')',s;return ev(s[1:-1],val,cls)
class P(c1.Q):
    def __init__(s,G,ex):super().__init__(G);s.ex=ex;s.mem={}
    def c(s,k):
        if k=='chordal':return nx.is_chordal(s.G)
        if k=='tree':return s.m==s.n-1
        if k=='cograph':  # no induced path on four vertices
            G=s.G
            for x,y in G.edges:
                X=[a for a in G[x] if a!=y and not G.has_edge(a,y)];Y=[b for b in G[y] if b!=x and not G.has_edge(b,x)]
                if any(not G.has_edge(a,b) for a in X for b in Y):return False
            return True
        return s.cls(k)
    def val(s,k):
        if k not in s.mem:s.mem[k]=s.get(k)
        return s.mem[k]
    def get(s,k):
        n,D=s.n,s.D;inf=math.inf;z=k.replace('_number','')
        if s.ex.get(k,-1)>0:return I(s.ex[k])
        if z=='vertex_cover':a=s.val('independence_number');return I(n-a.b,n-a.a)
        if z=='matching':return I(s.nu)
        if z=='edge_cover':return I(n-s.nu)
        if z=='size':return I(s.m)
        if z=='order':return I(n)
        if z=='maximum_degree':return I(D)
        if z=='annihilation':
            t=c=0
            for x in s.ds[::-1]:
                c+=x
                if c>s.m:break
                t+=1
            return I(t)
        if z=='harmonic_index':return I(sum(F(2,len(s.a[u])+len(s.a[v])) for u,v in s.G.edges))
        if z in('triameter','radius','slater','sub_total_domination','clique','residue','minimum_degree','average_degree','average_shortest_path_length','diameter'):return I(s.hi(k))
        if z in('algebraic_connectivity','largest_laplacian_eigenvalue','spectral_radius','second_largest_adjacency_eigenvalue','smallest_adjacency_eigenvalue','zero_adjacency_eigenvalues_count'):
            A=nx.to_numpy_array(s.G);sv=lambda M:np.sort(np.linalg.eig(M)[0].real);e=1e-5
            if z.startswith('zero'): # rank modulo two primes bounds the nullity above; the numeric rank must agree
                r=max(s.rank(A,p) for p in(2147483629,1000000007));assert n-r==n-np.linalg.matrix_rank(A);return I(n-r)
            w=sv(np.diag(A.sum(1))-A) if 'lapl' in z or 'alg' in z else sv(A);x={'algebraic_connectivity':w[1],'largest_laplacian_eigenvalue':w[-1],'spectral_radius':w[-1],'second_largest_adjacency_eigenvalue':w[-2],'smallest_adjacency_eigenvalue':w[0]}[z];return I(float(x)-e,float(x)+e)
        if z=='chromatic':
            hi=min(len(set(nx.greedy_color(s.G,t).values())) for t in('DSATUR','smallest_last','largest_first'));lo=s.om
            if nx.is_bipartite(s.G):hi=lo=2
            elif lo==2:lo=3
            return I(lo,hi)
        if z=='vertex_clique_cover':
            if s.om==2:return I(n-s.nu)
            lo=max(s.val('independence_number').a,-(-n//s.om));return I(lo,lo) if nx.is_chordal(s.G) else I(lo,n-s.nu)
        if z=='independence':
            R=random.Random(9);best=0
            for _ in range(60):
                left=set(range(n));c=0
                while left:
                    q=min(left,key=lambda v:(sum(u in left for u in s.a[v]),R.random()));left-={q,*s.a[q]};c+=1
                best=max(best,c)
            hi=n-s.nu
            if s.ds[0]==s.ds[-1]:w=float(np.linalg.eigvalsh(nx.to_numpy_array(s.G))[0]);hi=min(hi,int(n*-w/(D-w)+1e-6))
            return I(best,hi)
        if z=='burning':
            r=s.val('radius').a;return I(s.b,r+1)
        def gd(open_):
            R=random.Random(3);best=n
            for _ in range(30):
                un=set(range(n));c=0
                while un:
                    v=max(range(n),key=lambda v:len(un&set(s.a[v]))+(v in un and not open_)+R.random()*.9);un-=set(s.a[v])|(set() if open_ else {v});c+=1
                best=min(best,c)
            return best
        if z=='domination':return I(s.deg(1),gd(0))
        if z=='total_domination':return I(max(2,s.deg(0)),gd(1))
        if z=='independent_domination':
            R=random.Random(3);best=n
            for _ in range(300):
                left=set(range(n));c=0
                while left:v=R.choice(sorted(left));left-={v,*s.a[v]};c+=1
                best=min(best,c)
            return I(s.deg(1),best)
        if z in('restrained_domination','outer_connected_domination'):return I(s.deg(1),n)
        if z=='roman_domination':return I(-(-2*n//(D+1)),2*gd(0))
        if z=='double_roman_domination':return I(-(-3*n//(D+1)),3*gd(0))
        if z=='min_maximal_matching':return I(max(-(-s.m//(2*D-1)),(s.nu+1)//2),s.nu)
        if z=='well_splitting':return I(s.ws,n)
        if z in('zero_forcing','positive_semidefinite_zero_forcing','connected_zero_forcing','total_zero_forcing'):
            hi=n
            if z in('zero_forcing','positive_semidefinite_zero_forcing') and n<=130: # all sets of one closed neighbourhood minus a vertex, plus greedy completion
                for v in range(n):
                    b={v,*s.a[v][1:]};S=set(b)
                    while len(b)<n:
                        c=[(len(set(s.a[u])-b),u) for u in b if set(s.a[u])-b];q,u=min(c);w=sorted(set(s.a[u])-b);S|=set(w[1:]);b|=set(w)
                    hi=min(hi,len(S))
            return I(1 if s.ds[-1]==1 and s.ws<3 else max(s.ds[-1],s.ws-1),hi)
        raise Unknown
    def rank(s,A,p):
        M=[[int(x) for x in r] for r in A];r=0;n=len(M)
        for c in range(n):
            q=next((i for i in range(r,n) if M[i][c]%p),None)
            if q is None:continue
            M[r],M[q]=M[q],M[r];iv=pow(M[r][c],-1,p);R=np.array(M[r],dtype=object)*iv%p
            for i in range(r+1,n):
                if M[i][c]:M[i]=list((np.array(M[i],dtype=object)-M[i][c]*R)%p)
            r+=1
        return r
EX='domination total_domination independent_domination restrained_domination roman_domination double_roman_domination two_rainbow_domination three_rainbow_domination zero_forcing positive_semidefinite_zero_forcing connected_zero_forcing total_zero_forcing two_forcing power_domination well_splitting outer_connected_domination independence min_maximal_matching burning'.split()
if __name__=='__main__':
    C={json.loads(l)['statement']:[[json.loads(l)['n'],json.loads(l)['graph'],None,json.loads(l)['sparse6']]] for l in open(sys.argv[1],encoding='utf8') if l.strip()} if sys.argv[1].endswith('.jsonl') else json.load(open(sys.argv[1],encoding='utf8'));Gs={h[3]:nx.convert_node_labels_to_integers(nx.Graph(nx.from_sparse6_bytes(h[3].encode()))) for hs in C.values() for h in hs};g6={k:nx.to_graph6_bytes(G,header=False).decode().strip() for k,G in Gs.items()};need=set()
    for s,hs in C.items():
        for h in hs:
            if h[0]<=34:need|={g6[h[3]]+' '+k for k in re.findall(r'[a-z][a-z_]{3,}',s) if k.replace('_number','') in EX}|({g6[h[3]]+' independence_number'} if 'vertex_c' in s else set())
    need=sorted(need);print(len(need),'exact values to compute');ex={}
    ps=[]
    for i in range(6):ps.append(subprocess.Popen(['wsl.exe','-d','Ubuntu','--cd','/','--','bash','-c','timeout 70 ~/hunt/bin/exact'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,env={**__import__('os').environ,'MSYS_NO_PATHCONV':'1'}))
    from concurrent.futures import ThreadPoolExecutor as T
    for o in T(6).map(lambda t:t[1].communicate('\n'.join(need[t[0]::6])+'\n')[0],enumerate(ps)):
        for l in o.split('\n'):
            t=l.split()
            if len(t)==3:ex.setdefault(t[0],{})[t[1]]=int(t[2])
    memo={};good=0;fail=[]
    with open(sys.argv[2],'w',encoding='utf8') as out:
        for s,hs in sorted(C.items()):
            why='unsettled'
            for n,nm,_,k in hs:
                q=memo.setdefault(k,P(Gs[k],ex.get(g6[k],{})));h,c=s.split('⇒')
                try:
                    r=ev(h,q.val,q.c) and not ev(c,q.val,q.c)
                    if not r:why='WRONG';print('NOT A COUNTEREXAMPLE',s,g6[k] if n<63 else nm,q.mem);continue
                except Unknown:continue
                out.write(json.dumps(dict(id=hashlib.sha256(s.encode()).hexdigest()[:8],statement=s,n=n,graph=nm,values={x:(str(q.val(x).a) if q.val(x).a==q.val(x).b else f'[{q.val(x).a},{q.val(x).b}]') for x in sorted(set(re.findall(r'[a-z][a-z_]{3,}',s))-set(CL)-{'_free'}) if x not in('free',) and not x.endswith('_free')},sparse6=k),ensure_ascii=False)+'\n');good+=1;why='';break
            if why:fail.append((why,s[:140]))
    print(good,'confirmed;',len(fail),'not');[print(*f) for f in fail[:25]]
