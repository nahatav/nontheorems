"""sat.py SECONDS "(v:m)..." ... : permutation phi of {0..n-1} with x+phi(x) taking value v exactly m times, by CaDiCaL.
At-most-m on each antidiagonal is enough: the multiplicities add up to n. A model is checked directly."""
import sys,re,subprocess,tempfile,os,time
def cnf(q):
    n=sum(m for _,m in q);cl=[];nv=0;P={}
    def new():
        nonlocal nv;nv+=1;return nv
    for x in range(n):
        for v,_ in q:
            if 0<=v-x<n:P[x,v-x]=new()
    def amk(L,k):                      # sequential counter
        if len(L)<=k:return
        s=[[new() for _ in range(k)] for _ in L]
        for i,l in enumerate(L):
            cl.append([-l,s[i][0]])
            if i:
                for j in range(k):cl.append([-s[i-1][j],s[i][j]])
                for j in range(1,k):cl.append([-l,-s[i-1][j-1],s[i][j]])
                cl.append([-l,-s[i-1][k-1]])
    for a in range(2):
        for i in range(n):
            L=[z for c,z in P.items() if c[a]==i];cl.append(L);amk(L,1)
    for v,m in q:amk([z for (x,y),z in P.items() if x+y==v],m)
    return n,P,nv,cl
def solve(q,secs,proof=None):
    n,P,nv,cl=cnf(q);f=tempfile.NamedTemporaryFile('w',suffix='.cnf',delete=False)
    f.write(f'p cnf {nv} {len(cl)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cl));f.close()
    o=subprocess.run(['cadical','-q','-t',str(secs),f.name]+([proof] if proof else []),capture_output=True,text=True).stdout;os.unlink(f.name)
    if 's UNSATISFIABLE' in o:return 'IMPOSSIBLE',None
    if 's SATISFIABLE' not in o:return 'UNSETTLED',None
    T={int(z) for l in o.splitlines() if l[:2]=='v ' for z in l[2:].split()};phi=[-1]*n
    for (x,y),z in P.items():
        if z in T:phi[x]=y
    assert sorted(phi)==list(range(n)) and all(sum(x+phi[x]==v for x in range(n))==m for v,m in q);return 'REALISED',phi
if __name__=='__main__':
    for a in sys.argv[2:]:
        q=[tuple(map(int,z)) for z in re.findall(r'\((\d+):(\d+)\)',a)];t=time.time();r,p=solve(q,int(sys.argv[1]));print(r,'n=%d'%sum(m for _,m in q),a,'%.1fs'%(time.time()-t),p or '',flush=True)
