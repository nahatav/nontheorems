# usage: nauty-geng -cq 9 | python src/agx/sweep_qa_qrho.py 9
# max of q1/a and q1*rho over connected graphs on n vertices (geng -c on stdin); prints the maximiser and whether it is a kite
import sys, numpy as np, networkx as nx
n=int(sys.argv[1]); B=20000
def parse(s):
    v=[ord(c)-63 for c in s[1:]]; bits=[(c>>k)&1 for c in v for k in range(5,-1,-1)]
    A=np.zeros((n,n)); t=0
    for j in range(1,n):
        for i in range(j):
            if bits[t]: A[i,j]=A[j,i]=1
            t+=1
    return A
best={'q1/a':(-1,None),'q1*rho':(-1,None)}; sec={'q1/a':-1,'q1*rho':-1}
buf=[];gs=[]
def flush():
    if not buf: return
    A=np.array(buf); deg=A.sum(2); I=np.eye(n)
    q1=np.linalg.eigvalsh(A+deg[:,:,None]*I)[:,-1]; a=np.linalg.eigvalsh(deg[:,:,None]*I-A)[:,1]
    D=np.where(A>0,1.0,np.inf)
    for b in range(len(D)): np.fill_diagonal(D[b],0)
    for k in range(n): D=np.minimum(D,D[:,:,k:k+1]+D[:,k:k+1,:])
    rho=D.sum(2).max(1)/(n-1)
    for key,val in (('q1/a',q1/a),('q1*rho',q1*rho)):
        o=np.argsort(-val)
        for j in o[:2]:
            if val[j]>best[key][0]+1e-12: sec[key]=max(sec[key],best[key][0]); best[key]=(val[j],gs[j])
            elif gs[j]!=best[key][1]: sec[key]=max(sec[key],val[j])
    buf.clear(); gs.clear()
for line in sys.stdin:
    buf.append(parse(line.strip())); gs.append(line.strip())
    if len(buf)>=B: flush()
flush()
def kite(p):
    G=nx.complete_graph(p); prev=0
    for i in range(p,n): G.add_edge(prev,i); prev=i
    return G
for key in best:
    G=nx.from_graph6_bytes(best[key][1].encode())
    k=[p for p in range(2,n+1) if nx.is_isomorphic(G,kite(p))]
    print(f"n={n} max {key} = {best[key][0]:.6f} at {best[key][1]} kite p={k} next={sec[key]:.6f}")
