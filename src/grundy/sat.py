"""Grundy number >= k as SAT: partial colouring with colours 1..k, proper on coloured vertices, each coloured vertex sees every smaller colour, some vertex has colour k.
(Such a partial colouring extends greedily to a first-fit colouring with >= k colours.)  usage: sat.py name k [seconds]   (needs cadical)"""
import sys,subprocess,itertools as I,networkx as nx,time
def gf(q):                            # addition and multiplication tables, elements 0..q-1
    p=next(p for p in(2,3,5,7,11,13) if q%p==0);m=0
    while p**m<q:m+=1
    if m==1:return (lambda a,b:(a+b)%q),(lambda a,b:a*b%q)
    irr={4:[1,1,1],8:[1,1,0,1],9:[1,0,1],16:[1,1,0,0,1]}[q]
    D=lambda a:[a//p**i%p for i in range(m)];U=lambda v:sum(x*p**i for i,x in enumerate(v))
    def mul(a,b):
        r=[0]*(2*m-1)
        for i,x in enumerate(D(a)):
            for j,y in enumerate(D(b)):r[i+j]=(r[i+j]+x*y)%p
        for i in range(2*m-2,m-1,-1):
            c=r[i]
            for j in range(m+1):r[i-m+j]=(r[i-m+j]-c*irr[j])%p
        return U(r[:m])
    return (lambda a,b:U([(x+y)%p for x,y in zip(D(a),D(b))])),mul
def graph(s):
    if s[:2]=='PG':
        q=int(s[2:]);A,M=gf(q);P=[(1,a,b) for a in range(q) for b in range(q)]+[(0,1,a) for a in range(q)]+[(0,0,1)];n=len(P)
        return nx.Graph((i,n+j) for i,x in enumerate(P) for j,y in enumerate(P) if A(A(M(x[0],y[0]),M(x[1],y[1])),M(x[2],y[2]))==0)
    if s[:2]=='BA':
        q=int(s[2:]);A,M=gf(q);return nx.Graph(((0,x,A(M(m,x),b)),(1,m,b)) for x in range(q) for m in range(q) for b in range(q))
    if s=='HS':return nx.hoffman_singleton_graph()
    if s=='ROB5':                     # a 5-regular girth-5 graph of order 30..32 by deleting parts of Hoffman-Singleton: Sylvester graph, order 36
        H=nx.hoffman_singleton_graph();u,v=next(iter(H.edges));return H.subgraph(set(H)-set(H[u])-set(H[v])).copy()
    if s=='HS42':                     # 6-regular, girth 5, order 42: second subconstituent of Hoffman-Singleton
        H=nx.hoffman_singleton_graph();return H.subgraph(set(H)-set(H[0])-{0}).copy()
    if s=='HS40':                     # 6-regular, girth 5, order 40: remove a Petersen subgraph
        H=nx.hoffman_singleton_graph()
        c=next(c for c in nx.simple_cycles(H,length_bound=5))
        for w in H[c[0]]:
            if w in c:continue
            S=set(c)|{w}
            while 1:
                T={x for x in H if x not in S and len(set(H[x])&S)>=2}
                if not T:break
                S|=T
            if len(S)==10:return H.subgraph(set(H)-S).copy()
    if s[0]=='L':return nx.line_graph(graph(s[1:]))
    return nx.from_graph6_bytes(s.encode())
def cnf(G,k,root=None):
    V=list(G);X={(v,c):i*k+c for i,v in enumerate(V) for c in range(1,k+1)};C=[]
    for v in V:
        C+=[[-X[v,a],-X[v,b]] for a,b in I.combinations(range(1,k+1),2)]
        for c in range(2,k+1):
            for d in range(1,c):C.append([-X[v,c]]+[X[u,d] for u in G[v]])
    C+=[[-X[u,c],-X[v,c]] for u,v in G.edges for c in range(1,k+1)]
    C.append([X[root,k]] if root is not None else [X[v,k] for v in V])
    return X,C
def solve(G,k,root=None,t=60):
    X,C=cnf(G,k,root);s=f'p cnf {len(X)} {len(C)}\n'+'\n'.join(' '.join(map(str,c))+' 0' for c in C)
    r=subprocess.run(['cadical','-q','-t',str(t)],input=s,capture_output=True,text=True)
    if r.returncode==20:return False,None
    if r.returncode!=10:return None,None
    S={int(x) for l in r.stdout.splitlines() if l[0]=='v' for x in l[2:].split()};return True,{v:c for (v,c),i in X.items() if i in S}
if __name__=='__main__':
    s=sys.argv[1];G=graph(s);k=int(sys.argv[2]) if sys.argv[2]!='d' else min(d for _,d in G.degree)+1;t=time.time()
    c4=any(len(set(G[a])&set(G[b]))>1 and any(not G.has_edge(x,y) for x,y in I.combinations(set(G[a])&set(G[b]),2)) for a,b in I.combinations(G,2) if not G.has_edge(a,b))
    r,col=solve(G,k,None if s in('ROB5','HS42','HS40') else next(iter(G)),int(sys.argv[3]) if len(sys.argv)>3 else 60)
    if r:assert all(col.get(u)!=col.get(v) or u not in col for u,v in G.edges) and all({col[u] for u in G[v] if u in col}>=set(range(1,c)) for v,c in col.items())
    print(s,'n',len(G),'degrees',sorted({d for _,d in G.degree}),'induced C4',c4,'k',k,{True:'GRUNDY >= k',False:'*** UNSAT: Grundy < k',None:'undecided'}[r],round(time.time()-t,1),'s',flush=True)
