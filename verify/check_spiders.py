"""Independent check for arXiv 1303.3222 (starlike trees): brute-force independence polynomials with networkx, exact signs with sympy."""
import networkx as nx,itertools as I,sympy as sp,sys
x=sp.symbols('x')
def spider(X):
    G=nx.Graph();G.add_node(0);c=1
    for a in X:
        p=0
        for _ in range(a-1):G.add_edge(p,c);p=c;c+=1
    return G
def poly(G):
    n=len(G);A=[sum(1<<w for w in G[v]) for v in range(n)];s=[0]*(n+1);ok=bytearray(1<<n);ok[0]=1;s[0]=1
    for S in range(1,1<<n):
        v=S.bit_length()-1;R=S^(1<<v)
        if ok[R] and not A[v]&R:ok[S]=1;s[bin(S).count('1')]+=1
    return sp.Poly(sum(c*x**k for k,c in enumerate(s)),x)
for a in sys.argv[1:]:
    X,Y=(tuple(map(int,q.split(','))) for q in a.split('/'));p,q=poly(spider(X)),poly(spider(Y));d=p-q
    if d.is_zero:print(X,Y,'non-isomorphic:',not nx.is_isomorphic(spider(X),spider(Y)),'identical independence polynomials',p.all_coeffs()[::-1]);continue
    xq,xp=(max(r for r in f.real_roots()) for f in (q,p));R=[r for r in d.real_roots() if xq<r<0]
    print(X,Y,'order',len(spider(X)),'I(X)',p.all_coeffs()[::-1],'I(Y)',q.all_coeffs()[::-1],'largest roots',sp.N(xp,8),sp.N(xq,8),'difference',d.as_expr(),'sign changes inside (xi(Y),0):',[sp.N(r,6) for r in R])
