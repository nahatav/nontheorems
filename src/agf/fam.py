"""Structured connected graphs, mostly 20-44 vertices, aimed at the hypothesis classes used by AutoGraphForge."""
import networkx as nx,random,itertools as it
def clean(G):return nx.convert_node_labels_to_integers(nx.Graph(G))
def glue(H,K):  # identify vertex 0 of both
    G=clean(H);n=len(G);K=clean(K);G.add_edges_from((0 if u==0 else u+n-1,0 if v==0 else v+n-1) for u,v in K.edges);return G
def ring(B,a,b,k,closed=True):  # copies of B joined b_i - a_{i+1}
    G=nx.Graph();s=len(B)
    for i in range(k):G.add_edges_from((i*s+u,i*s+v) for u,v in clean(B).edges)
    G.add_edges_from((i*s+b,(i+1)%k*s+a) for i in range(k if closed else k-1));return G
def blow(H,sz,clique):
    G=nx.Graph();ids={};c=0
    for v,s in zip(H,sz):ids[v]=range(c,c+s);c+=s
    G.add_nodes_from(range(c))
    for u,v in H.edges:G.add_edges_from(it.product(ids[u],ids[v]))
    for v,q in zip(H,clique):
        if q:G.add_edges_from(it.combinations(ids[v],2))
    return G
def tri_replace(H):  # cubic -> claw-free cubic
    G=nx.Graph();p={v:iter(range(H.degree(v))) for v in H}
    for v in H:G.add_edges_from(((v,i),(v,j)) for i,j in it.combinations(range(H.degree(v)),2))
    for u,v in H.edges:G.add_edge((u,next(p[u])),(v,next(p[v])))
    return G
def cot(n,R):
    if n==1:return nx.empty_graph(1)
    k=R.choice([1,n-1,R.randint(1,n-1)]);A,B=cot(k,R),cot(n-k,R);G=nx.disjoint_union(A,B)
    if R.random()<.5:G.add_edges_from((u,k+v) for u in A for v in B)
    return G
def one(R):
    n=R.randint(20,44);k=R.randrange(24)
    if k==0:return nx.random_regular_graph(3,n//2*2,seed=R.randrange(10**9))
    if k==1:return nx.random_regular_graph(R.choice([4,5,6,7]),n//2*2,seed=R.randrange(10**9))
    if k==2:return tri_replace(nx.random_regular_graph(3,R.choice([6,8,10,12,14]),seed=R.randrange(10**9)))
    if k==3:  # claw-free: line graph of sparse graph
        m=R.randint(12,24);return nx.line_graph(nx.gnm_random_graph(m,m+R.randint(-1,14),seed=R.randrange(10**9)))
    if k==4:  # tree with chosen hubs
        T=nx.Graph();h=R.randint(1,6)
        for v in range(1,n):T.add_edge(v,R.randrange(min(v,h)) if R.random()<R.choice([.3,.7]) else R.randrange(v))
        return T
    if k==5:  # subcubic tree
        T=nx.empty_graph(1)
        for v in range(1,n):T.add_edge(v,R.choice([u for u in T if T.degree(u)<3]))
        return T
    if k==6:  # subcubic with short cycles
        G=one_sub(R,n);return G
    if k==7:  # cograph
        G=cot(n,R);return G if nx.is_connected(G) else nx.complement(G)
    if k==8:  # chordal (k-tree like)
        G=nx.complete_graph(2);q=R.randint(1,5)
        for v in range(2,n):
            u=R.randrange(v);c=[u]
            for w in R.sample(list(G[u]),len(G[u])):
                if len(c)<q and all(G.has_edge(w,x) for x in c):c.append(w)
            G.add_edges_from((v,x) for x in c[:R.randint(1,q)])
        return G
    if k==9:  # eulerian: cycles and cliques glued at vertices
        G=nx.cycle_graph(R.randint(3,12))
        while len(G)<n:
            K=R.choice([nx.cycle_graph(R.randint(3,14)),nx.complete_graph(R.choice([3,5,7])),nx.complete_bipartite_graph(2,2*R.randint(1,6)),nx.complete_bipartite_graph(4,4),nx.octahedral_graph()]);H=clean(G);r=R.randrange(len(H)) if R.random()<.6 else 0
            H=nx.relabel_nodes(H,{0:r,r:0});G=glue(H,nx.relabel_nodes(K,(lambda x:{0:x,x:0})(R.randrange(len(K)))))
        return G
    if k==10:  # clique + path / cycles hanging
        G=nx.complete_graph(R.randint(3,16))
        while len(G)<n:G=glue(nx.relabel_nodes(clean(G),(lambda x:{0:x,x:0})(R.randrange(len(G)))),R.choice([nx.path_graph(R.randint(2,14)),nx.star_graph(R.randint(1,9)),nx.cycle_graph(R.randint(3,12))]))
        return G
    if k==11:  # ring/chain of random small blocks
        while 1:
            B=nx.gnp_random_graph(R.randint(3,9),R.uniform(.3,.9),seed=R.randrange(10**9))
            if nx.is_connected(B):break
        return ring(B,R.randrange(len(B)),R.randrange(len(B)),max(3,n//len(B)),R.random()<.6)
    if k==12:  # blow-up of a small graph
        H=R.choice([nx.cycle_graph(R.randint(4,9)),nx.path_graph(R.randint(3,9)),nx.petersen_graph(),nx.star_graph(4)]);sz=[R.choice([1,2,3,6,9]) for _ in H];return blow(H,sz,[R.random()<R.choice([0,.5,1]) for _ in H])
    if k==13:  # uniform clique blow-up of cycle: regular claw-free
        return blow(nx.cycle_graph(R.randint(5,14)),[R.randint(2,4)]*14,[True]*14)
    if k==14:  # corona-type
        H=clean(one_small(R));G=H.copy()
        for v in list(H):
            for _ in range(R.choice([0,1,1,2,3])):G.add_edge(v,len(G))
        return G
    if k==15:return nx.circulant_graph(n,R.sample(range(1,n//2+1),R.randint(1,4)))
    if k==16:return nx.bipartite.random_graph(R.randint(3,n-3),R.randint(8,24),R.uniform(.08,.5),seed=R.randrange(10**9))
    if k==17:  # subdivision
        H=one_small(R);G=nx.Graph()
        for i,(u,v) in enumerate(H.edges):
            t=R.choice([0,1,1,2,3]);nx.add_path(G,[u]+[('s',i,j) for j in range(t)]+[v])
        return G
    if k==18:  # regular with bridges: two or three regular blocks sharing subdivided edges
        d=4;G=nx.Graph();m=R.randint(2,5);c=('c',0)
        for i in range(m):
            B=nx.random_regular_graph(4,R.randint(5,9),seed=R.randrange(10**9));u,v=R.choice(list(B.edges));B.remove_edge(u,v);G.add_edges_from(((i,a),(i,b)) for a,b in B.edges);G.add_edges_from([((i,u),('c',i)),((i,v),('c',i)),(('c',i),('c',(i+1)%m))] if m>2 else [((i,u),c),((i,v),c)])
        return G
    if k==19:  # spider with cliques / long legs
        G=nx.Graph()
        for i in range(R.randint(3,9)):nx.add_path(G,['c']+[(i,j) for j in range(R.randint(1,8))])
        return G
    if k==20:return nx.gnp_random_graph(n,R.choice([.08,.12,.2,.35,.6,.8]),seed=R.randrange(10**9))
    if k==21:return nx.complement(nx.random_regular_graph(R.choice([2,3,4]),n//2*2,seed=R.randrange(10**9)))
    if k==22:  # hub sharing: big even hub + sparse rest
        G=nx.complete_bipartite_graph(2,R.randint(3,12))
        while len(G)<n:G=glue(clean(G),R.choice([nx.cycle_graph(R.randint(4,20)),nx.path_graph(R.randint(3,20))]))
        return G
    G=nx.Graph(nx.random_geometric_graph(n,R.uniform(.2,.4),seed=R.randrange(10**9)));return G
def one_small(R):
    while 1:
        G=nx.gnm_random_graph(m:=R.randint(5,14),m+R.randint(-1,6),seed=R.randrange(10**9))
        if nx.is_connected(G):return G
def one_sub(R,n):
    G=nx.empty_graph(1)
    for v in range(1,n):G.add_edge(v,R.choice([u for u in G if G.degree(u)<3]))
    for _ in range(R.randint(1,n//2)):
        L=[u for u in G if G.degree(u)<3]
        if len(L)>1:
            u,v=R.sample(L,2);G.add_edge(u,v)
    return G
def sample(R):
    while 1:
        try:G=one(R)
        except nx.NetworkXException:continue
        G=clean(G);G.remove_edges_from(list(nx.selfloop_edges(G)))
        if not len(G):continue
        G=clean(G.subgraph(max(nx.connected_components(G),key=len)))
        if 12<=len(G)<=48 and G.number_of_edges()<=330:return G
