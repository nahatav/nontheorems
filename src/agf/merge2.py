"""Merge hunt2/big2 hits into verify/results/agf_witnesses2.jsonl: smallest graph per statement, up to 3 alternatives kept in the scratch file."""
import sys,json,glob,hashlib,collections,networkx as nx
S=sys.argv[1];sys.path.insert(0,'src/agf');import gen
L,_=gen.load(S);ok={s['text'] for s in L};C=collections.defaultdict(list)
for f in glob.glob(S+'/h2_*.jsonl'):
    for l in open(f,encoding='utf8'):
        try:s,n,g,v=json.loads(l)
        except ValueError:continue
        if s in ok:C[s].append((n,'structured search graph',v,nx.to_sparse6_bytes(nx.from_graph6_bytes(g.encode()),header=False).decode().strip()))
for f in glob.glob(S+'/b2_*.json'):
    for s,h in json.load(open(f,encoding='utf8')).items():
        if s in ok:C[s].append(tuple(h))
json.dump({s:sorted(h,key=lambda x:x[0])[:3] for s,h in C.items()},open(S+'/cand2.json','w',encoding='utf8'),ensure_ascii=False);print(len(C),'candidate statements')
