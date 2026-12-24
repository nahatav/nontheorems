"""Hand-built candidate counterexamples."""
import networkx as nx, itertools as I
def g267(L=5,m=14):
    G=nx.path_graph(L+1);h=L  # tip 0 ... hub h
    for i in range(m):nx.add_path(G,[h,('x',i),('y',i),'h2'])
    return G
def corP2(H):
    G=nx.Graph(H.edges);G.add_nodes_from(H)
    for v in H:nx.add_path(G,[v,('s',v),('l',v)])
    return G
def g281(c=3):
    G=nx.Graph()
    for i in range(c):
        for j in range(2):nx.add_path(G,[('c',i),('s',i,j),('l',i,j)])
        if i:G.add_edge(('c',i),('s',0,0))
    for t in 'ab':
        nx.add_cycle(G,[(t,0),(t,1),(t,2)]);G.add_edge(('c',0),(t,0))
    return G
def g287(h=14):return corP2(nx.star_graph(h-1))
def g308(h=5):H=nx.complete_graph(h);H.remove_edge(0,1);return corP2(H)
def g399b():
    G=nx.complete_graph(8)  # 0 leaf-support; 1=l1l2, 2=l1l3
    for l,N in {'l1':(1,2,3),'l2':(1,4,5),'l3':(2,6,7),'l4':(0,)}.items():G.add_edges_from((l,x) for x in N)
    return G
def g412d():
    G=nx.Graph()
    for r in range(4):nx.add_cycle(G,[(r,'b',0),(r,'a',0),(r,'b',1),(r,'a',1),(r,'b',2),(r,'a',2)])
    G.add_edge((0,'b',0),'leaf')
    for r in (1,2,3):G.add_edge((r,'b',0),(0,'a',r-1))
    return G
def g422c(rep=2):
    F=[{(i+j)%7 for j in (0,1,3)} for i in range(7)];G=nx.cycle_graph(7)
    for c in 'KL':
        A=[(c,i,r) for i in range(7) for r in range(rep)];G.add_edges_from(I.combinations(A,2));G.add_edges_from((a,b) for a in A for b in range(7) if b not in F[a[1]])
    return G
def g425(m):
    G=nx.complete_multipartite_graph(m,m,m);G.add_edges_from([('w',0),('w',1)]);return G
def rook(k):return nx.cartesian_product(nx.complete_graph(k),nx.complete_graph(k))
