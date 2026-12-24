"""arXiv 2611.03879 conjecture N2b: LE(G) = sum |mu_i - 2m/n| >= 2(n - alpha), G connected.
Blow-ups: each vertex of a small connected H becomes a clique or an independent set. Spectrum and alpha are computed from H,
so orders in the thousands cost nothing. Hill climbing on the sizes, minimising (LE - 2(n-alpha))/n."""
import sys,random,time,numpy as np,networkx as nx
from networkx.generators.atlas import graph_atlas_g
def make(H):
    k=len(H);A=nx.to_numpy_array(H);ind=[S for S in range(1<<k) if all(not(S>>i&1 and S>>j&1) for i,j in H.edges)];M=np.array([[S>>i&1 for i in range(k)] for S in ind],float);return A,M
def val(A,M,c,s):  # c=1 clique class
    n=s.sum();D=A@s+c*(s-1);q=np.sqrt(s);L=np.diag(D-c*(s-1))-A*np.outer(q,q)
    e=np.linalg.eigvalsh(L);d=(D@s)/n;LE=abs(e-d).sum()+((s-1)*abs(D+c-d)).sum();al=(M@np.where(c>0,1,s)).max();return LE-2*(n-al),n
def full(H,c,s):
    G=nx.Graph();b=[[(i,t) for t in range(int(s[i]))] for i in range(len(H))]
    for x in b:G.add_nodes_from(x)
    for i,x in enumerate(b):
        if c[i]:G.add_edges_from((x[p],x[q]) for p in range(len(x)) for q in range(p))
    for i,j in H.edges:G.add_edges_from((x,y) for x in b[i] for y in b[j])
    return G
if __name__=='__main__':
    seed,secs=int(sys.argv[1]),float(sys.argv[2]);R=np.random.default_rng(seed);t0=time.time()
    Hs=[nx.convert_node_labels_to_integers(g) for g in graph_atlas_g() if 2<=len(g)<=7 and nx.is_connected(g)]
    for H in Hs[:40:7]:   # validation against direct computation
        A,M=make(H);k=len(H);c=R.integers(0,2,k);s=R.integers(1,5,k).astype(float);G=full(H,c,s);L=nx.laplacian_matrix(G).toarray().astype(float);n=len(G);e=np.linalg.eigvalsh(L)
        al=max(len(x) for x in nx.find_cliques(nx.complement(G)));assert abs(abs(e-2*G.number_of_edges()/n).sum()-2*(n-al)-val(A,M,c,s)[0])<1e-6
    best=(9e9,);ev=0;near=9e9
    while time.time()-t0<secs:
        H=Hs[R.integers(len(Hs))];A,M=make(H);k=len(H);c=R.integers(0,2,k);s=np.exp(R.uniform(0,R.choice([1.5,3,6]),k)).astype(int).clip(1).astype(float);v,n=val(A,M,c,s);cur=v/n
        for _ in range(250):
            s2=s.copy();i=R.integers(k);s2[i]=max(1,round(s2[i]*np.exp(R.normal(0,.4)))+R.integers(-1,2));v,n=val(A,M,c,s2);ev+=1
            if v/n<=cur:s,cur=s2,v/n
            if v/n<best[0]:best=(v/n,v,int(n),sorted(H.edges),c.tolist(),s2.astype(int).tolist())
            if v<-1e-6:print('HIT',best,flush=True);sys.exit()
    print(seed,'evals',ev,'best',best)
