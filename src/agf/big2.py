"""big2.py SCRATCH PART PARTS : all open statement forms on the large-graph pool, using the certified bounds of big.py. Output b2_PART.json"""
import sys,json,time,random,numpy as np,networkx as nx
import big,gen,fam
from gen import V,inf
def pool():
    yield from big.pool()
    R=random.Random(7)
    for i in range(400):
        G=fam.sample(R)
        yield f'structured sample {i}',G
if __name__=='__main__':
    S,p,q=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);L,_=gen.load(S);H={};t=time.time();np.random.seed(0);random.seed(0)
    for i,(nm,G) in enumerate(pool()):
        if i%q!=p:continue
        if time.time()-t>88:print('stopped at',i);break
        G=nx.convert_node_labels_to_integers(nx.Graph(G))
        if not nx.is_connected(G) or len(G)<3 or len(G)>600:continue
        X,B=big.bounds(G);n=X.n;I=big.DD({k:V(v.lo,v.hi) for k,v in B.items()})
        I.__class__=type('D2',(big.DD,),{'__missing__':lambda s,k:V(-inf,inf)})
        c=lambda k:(n<=60 and bool(X[k])) if k=='cograph' else bool(X[k])
        for s in L:
            if s['text'] in H and H[s['text']][0]<=n:continue
            if n>60 and any('cograph' in a for a in s['H']+s['C']):continue
            if gen.test(s,I,c):H[s['text']]=(n,nm,{x:str(I[x]) for a in s['H']+s['C'] if a[0]=='r' for x in a[4]},nx.to_sparse6_bytes(G,header=False).decode().strip())
    json.dump(H,open(f'{S}/b2_{p}.json','w',encoding='utf8'),ensure_ascii=False);print(p,len(H))
