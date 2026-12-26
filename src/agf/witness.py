import sys,json,glob,hashlib,networkx as nx
import big
S=sys.argv[1];M=json.load(open(S+'/mentioned.json',encoding='utf8'));W={}
for f in glob.glob(S+'/hits_*.jsonl'):
    for l in open(f,encoding='utf8'):
        s,n,g,v=json.loads(l)
        if s not in M and (s not in W or n<W[s]['n']):W[s]=dict(n=n,graph='search hit',values=v,G=nx.from_graph6_bytes(g.encode()))
B=json.load(open(S+'/bigall.json',encoding='utf8'));need={h[1] for h in B.values()};P={}
for nm,G in big.pool():
    if nm in need:P[nm]=nx.convert_node_labels_to_integers(nx.Graph(G))
    if len(P)==len(need):break
for s,h in B.items():
    if s not in W or h[0]<W[s]['n']:W[s]=dict(n=h[0],graph=h[1],values=h[2],G=P[h[1]])
with open('verify/results/agf_witnesses.jsonl','w',encoding='utf8') as f:
    for s,w in sorted(W.items(),key=lambda x:x[1]['n']):
        G=w.pop('G');f.write(json.dumps(dict(id=hashlib.sha256(s.encode()).hexdigest()[:8],statement=s,**w,sparse6=nx.to_sparse6_bytes(G,header=False).decode().strip()),ensure_ascii=False)+'\n')
print(len(W),'witnesses')
