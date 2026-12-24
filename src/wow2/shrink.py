"""Look for smaller counterexamples to 308 and 425e: random vertex deletions / edge flips from known ones."""
import sys,random,time;from conj import *;from build import *
which,seed,secs=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]);R=random.Random(seed);t=time.time()
def f(G):
    if len(G)<5 or not nx.is_connected(G):return None
    r=ALL[which][0](G);return None if r is None else r[0]-r[1]
def leafmp(a,b,c):G=nx.complete_multipartite_graph(a,b,c);G.add_edge(0,'w');return G
G=rel(g308(5) if which=='308' else leafmp(5,5,5));best=G.copy();cur=G;sc=f(G);assert sc>0
while time.time()-t<secs:
    H=cur.copy()
    if R.random()<.35:H.remove_node(R.choice(list(H)))
    elif R.random()<.08 and len(H)<len(best)+1:v='new';H.add_edges_from((v,u) for u in R.sample(list(H),R.randint(1,3)));
    for _ in range(R.choice((0,1,1,2,3))):
        u,v=R.sample(list(H),2);(H.remove_edge if H.has_edge(u,v) else H.add_edge)(u,v)
    H=rel(H);s=f(H)
    if s is None:continue
    if s>0 and len(H)<len(best):best=H.copy();cur=H;sc=s;continue
    if len(H)>=len(best)-1 and s>=min(sc,Fr(-1,2) if R.random()<.5 else Fr(1,4)):cur,sc=H,s
    if R.random()<.01:cur,sc=best.copy(),f(best)
print(which,seed,len(best),nx.to_graph6_bytes(best,header=False).decode().strip(),[str(x) for x in ALL[which][0](best)[:2]],flush=True)
