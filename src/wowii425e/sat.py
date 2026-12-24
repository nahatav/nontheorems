"""WOWII 425e, |Tmin| = 1: is there a connected graph on n vertices with i(G) >= c+1+k and e(G[D]) <= k ?
usage: sat.py n c k d workdir [timeout]     d = degree of the unique vertex 0 lying in fewest triangles.
Clauses: all connectivity cuts; no maximal independent set of size <= c+k; t(v) > t(0) for v != 0; D and its edges;
max degree <= n-i; N(0) = {1..d}; lexicographic symmetry breaking inside {1..d} and {d+1..n-1}."""
import sys,subprocess
from itertools import combinations as C
def build(n,c,k,d):
    nv=[0];cl=[];V=range(n)
    def new():nv[0]+=1;return nv[0]
    e={}
    for a,b in C(V,2):e[a,b]=e[b,a]=new()
    add=cl.append;I=c+1+k
    for v in range(1,n):add([e[0,v] if v<=d else -e[0,v]])
    for m in range(2**(n-1)-1):
        S=[0]+[v for v in range(1,n) if m>>(v-1)&1];R=[v for v in V if v not in S];add([e[a,b] for a in S for b in R])
    for s in range(1,I):
        for S in C(V,s):
            L=[e[a,b] for a,b in C(S,2)]
            for u in V:
                if u in S:continue
                x=new();L.append(x)
                for a in S:add([-x,-e[u,a]])
            add(L)
    D=n-I
    if D<n-1:
        for v in V:
            for S in C([u for u in V if u!=v],D+1):add([-e[v,u] for u in S])
    t={}
    for a,b,g in C(V,3):
        x=new();t[a,b,g]=x;add([-x,e[a,b]]);add([-x,e[a,g]]);add([-x,e[b,g]]);add([x,-e[a,b],-e[a,g],-e[b,g]])
    cap=min(D*(D-1)//2,(n-1)*(n-2)//2)+1
    def tot(X):                       # sorted unary count, both directions
        if len(X)==1:return X
        A=tot(X[:len(X)//2]);B=tot(X[len(X)//2:]);R=[new() for _ in range(min(cap,len(A)+len(B)))]
        for i in range(len(A)+1):
            for j in range(len(B)+1):
                if i+j:
                    q=min(i+j,len(R));add([-z for z in ([A[i-1]] if i else [])+([B[j-1]] if j else [])]+[R[q-1]])
                if i+j<len(R):add(([A[i]] if i<len(A) else [])+([B[j]] if j<len(B) else [])+[-R[i+j]])
        return R
    O=[tot([x for T,x in t.items() if v in T]) for v in V]
    for v in range(1,n):
        add([O[v][0]])
        for j in range(len(O[0])):add([-O[0][j]]+([O[v][j+1]] if j+1<len(O[v]) else []))
    dv=[new() for _ in V]
    for u in V:
        for v in V:
            if u==v:continue
            L=[-e[u,v],dv[v]]
            for x in V:
                if x in(u,v):continue
                b=new();L.append(b);add([-b,e[u,x]]);add([-b,-e[v,x]])
            add(L)
    if k==0:
        for a,b in C(V,2):add([-e[a,b],-dv[a],-dv[b]])
    else:
        E=[]
        for a,b in C(V,2):x=new();E.append(x);add([x,-e[a,b],-dv[a],-dv[b]])
        for S in C(E,k+1):add([-x for x in S])
    for P in (range(1,d+1),range(d+1,n)):
        for i,j in C(P,2):            # row i <= row j, columns i and j left out
            pre=None
            for x in V:
                if x in(i,j):continue
                a,b=e[i,x],e[j,x];p=[] if pre is None else [-pre];add(p+[-a,b])
                q=new();add(p+[a,b,q]);add(p+[-a,-b,q]);pre=q
    return e,nv[0],cl
def solve(n,c,k,d,wd,to=0):
    e,N,cl=build(n,c,k,d);f=f'{wd}/s{n}_{c}_{k}_{d}.cnf'
    with open(f,'w') as h:
        h.write(f'p cnf {N} {len(cl)}\n');h.writelines(' '.join(map(str,q))+' 0\n' for q in cl)
    r=subprocess.run(['cadical','-q']+(['-t',str(to)] if to else [])+[f],capture_output=True,text=True);subprocess.run(['rm',f])
    if r.returncode==20:return 'UNSAT'
    if r.returncode!=10:return 'UNKNOWN'
    M={int(x) for l in r.stdout.split('\n') if l[:1]=='v' for x in l.split()[1:]}
    b=[int(e[i,j] in M) for j in range(n) for i in range(j)];b+=[0]*(-len(b)%6)
    return 'SAT '+chr(63+n)+''.join(chr(63+int(''.join(map(str,b[i:i+6])),2)) for i in range(0,len(b),6))
if __name__=='__main__':
    n,c,k,d=map(int,sys.argv[1:5]);import time;s=time.time();r=solve(n,c,k,d,sys.argv[5],int(sys.argv[6]) if len(sys.argv)>6 else 0)
    print(f'n={n} c={c} k={k} d={d} {r} {time.time()-s:.0f}s',flush=True)
