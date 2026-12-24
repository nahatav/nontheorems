"""Usage: hunt.py SCRATCH SEED0 SECONDS -- test open AutoGraphForge inequalities on structured larger graphs."""
import sys,faulthandler,time,json,random,collections,multiprocessing as mp,networkx as nx
import inv,fam
from stmts import load
def work(a):
    S,seed,secs=a;F=open(f'{S}/hits_{seed}.jsonl','w',encoding='utf8');R=random.Random(seed);have={k[2:] for k in dir(inv.Inv) if k.startswith('f_')};L=[s for s in load(S) if s['names']<=have and set(s['cls'])<=have]
    hit={};sup=collections.Counter();t=time.time();N=0
    while time.time()-t<secs:
        faulthandler.dump_traceback_later(20,exit=True,file=open(__import__('os').devnull,'w'))
        G=fam.sample(R);I=inv.Inv(G);N+=1
        for i,s in enumerate(L):
            if time.time()-t>secs:break
            if i in hit and hit[i][0]<=I.n:continue
            if not all(I[c] for c in s['cls']):continue
            if any(I[x] is None for x in s['names']):continue
            sup[i]+=1
            if eval(s['l'],{'I':I,'Fr':inv.Fr})>eval(s['r'],{'I':I,'Fr':inv.Fr}):hit[i]=(I.n,nx.to_graph6_bytes(I.G,header=False).decode().strip(),{x:str(I[x]) for x in s['names']});F.write(json.dumps([s['text'],*hit[i]],ensure_ascii=False)+'\n');F.flush()
    faulthandler.cancel_dump_traceback_later()
    return N,{L[i]['text']:h for i,h in hit.items()},{L[i]['text']:c for i,c in sup.items()}
if __name__=='__main__':  # one worker; the watchdog ends the process if a solver call hangs (hits are already on disk)
    r=work((sys.argv[1],int(sys.argv[2]),float(sys.argv[3])));print('graphs',r[0])
