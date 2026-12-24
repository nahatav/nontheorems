"""hunt2.py SCRATCH SEED SECONDS NMIN NMAX : all statement forms, exact values where possible, on structured graphs. Hits go to h2_SEED.jsonl"""
import sys,os,time,json,random,faulthandler,subprocess,numpy as np,networkx as nx
import inv,fam,gen
from gen import V,inf
KEY=dict(Z='zero_forcing_number',Zp='positive_semidefinite_zero_forcing_number',Zc='connected_zero_forcing_number',Zt='total_zero_forcing_number',F2='two_forcing_number',pd='power_domination_number',ws='well_splitting_number',oc='outer_connected_domination_number')
class IV(dict):
    def __init__(s,X):
        s.X=X
    def __missing__(s,k):
        X=s.X;e=1e-7
        if k in('algebraic_connectivity','largest_laplacian_eigenvalue','spectral_radius','second_largest_adjacency_eigenvalue','smallest_adjacency_eigenvalue','zero_adjacency_eigenvalues_count'):
            w=np.linalg.eigvalsh(X.A.astype(float));l=np.linalg.eigvalsh((np.diag(X.d)-X.A).astype(float));f=lambda x:V(float(x)-e,float(x)+e)
            s.update(algebraic_connectivity=f(l[1]),largest_laplacian_eigenvalue=f(l[-1]),spectral_radius=f(w[-1]),second_largest_adjacency_eigenvalue=f(w[-2]),smallest_adjacency_eigenvalue=f(w[0]),zero_adjacency_eigenvalues_count=V(int((abs(w)<e).sum())));return s[k]
        v=X[k];s[k]=V(-inf,inf) if v is None else V(v);return s[k]
def bounds(line,n):
    t=line.split()[1:];return {KEY[t[i]]:V(int(t[i+1]),int(t[i+2])) for i in range(0,len(t),3)}
if __name__=='__main__':
    S,seed,secs,lo,hi=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);R=random.Random(seed);L,bad=gen.load(S);t=time.time();N=0;done={};nul=open(os.devnull,'w')
    P=subprocess.Popen(['wsl.exe','-d','Ubuntu','--cd','/','--','bash','-c','~/hunt/bin/force 250000'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,env={**os.environ,'MSYS_NO_PATHCONV':'1'});F=open(f'{S}/h2_{seed}.jsonl','w',encoding='utf8')
    while time.time()-t<secs:
        faulthandler.dump_traceback_later(25,exit=True,file=nul);G=fam.sample(R)
        if not lo<=len(G)<=hi:
            if R.random()<.5 or len(G)<lo:continue
            G=fam.clean(G);keep=list(nx.bfs_tree(G,R.randrange(len(G))))[:R.randint(lo,hi)];G=fam.clean(G.subgraph(keep))
        X=inv.Inv(G);g=nx.to_graph6_bytes(X.G,header=False).decode().strip();P.stdin.write(g+'\n');P.stdin.flush();I=IV(X);I.update(bounds(P.stdout.readline(),X.n));N+=1;c=lambda k:bool(X[k])
        for i,s in enumerate(L):
            if done.get(i,99)<=X.n:continue
            if time.time()-t>secs:break
            if gen.test(s,I,c):
                done[i]=X.n;nm={x for a in s['H']+s['C'] if a[0]=='r' for x in a[4]};F.write(json.dumps([s['text'],X.n,g,{x:str(I[x]) for x in nm}],ensure_ascii=False)+'\n');F.flush()
    faulthandler.cancel_dump_traceback_later();print('graphs',N,'hits',len(done),'open',len(L),'unparsed',bad);P.stdin.close()
