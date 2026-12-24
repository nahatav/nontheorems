"""slice.py N H D SECONDS : can the slice of T_N made of its last H rows (r = N-H..N-1) be cut into footprints of total deficit exactly D or less?
Up cells = H*N - H(H-1)/2, and deficit = 4*parts - up cells, so D is fixed modulo 4. Stacking slices tiles a triangle:
the conjecture ceil((n^2+2n+10)/8) amounts to a deficit of 1/2 per row, so a repeatable slice with D < H/2 would refute it for large n."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import acq,subprocess,tempfile,json,time
def placements(n,h):
    T=acq.tiles();res=[]
    for r in range(n-h,n):
        for c in range(2*r+1):
            for t in T[c%2]:
                s=[(r+a,c+b) for a,b in t]
                if all(n-h<=x<n and 0<=y<=2*x for x,y in s):res.append(s)
    return res
def solve(n,h,D,secs,fixed=None):
    P=[(s,4-sum(c%2==0 for _,c in s)) for s in placements(n,h)];P=[(s,d) for s,d in P if d<=D];nv=len(P);cl=[];cov={}
    for i,(s,d) in enumerate(P,1):
        for q in s:cov.setdefault(q,[]).append(i)
    if len(cov)<sum(2*r+1 for r in range(n-h,n)):return False
    for v in cov.values():
        cl.append(v);w=list(v)
        while len(w)>5:
            b,w=w[:4],w[4:];nv+=1
            for i in range(4):
                cl+=[[-b[i],-b[j]] for j in range(i)];cl.append([-b[i],nv])
            w.append(nv)
        cl+=[[-w[i],-w[j]] for i in range(len(w)) for j in range(i)]
    prev=None
    for i,(s,d) in enumerate(P,1):
        if not d:continue
        cur=list(range(nv+1,nv+D+1));nv+=D
        for t in range(D):
            if prev:cl.append([-prev[t],cur[t]])
            if t<d:cl.append([-i,cur[t]])
            elif prev:cl.append([-i,-prev[t-d],cur[t]])
        if prev:cl.append([-i,-prev[D-d]])
        prev=cur
    fd,f=tempfile.mkstemp(suffix=".cnf");os.close(fd);open(f,"w").write(f"p cnf {nv} {len(cl)}\n"+"\n".join(" ".join(map(str,c))+" 0" for c in cl)+"\n")
    o=subprocess.run(["cadical","-q","-t",str(secs),f],capture_output=True,text=True).stdout;os.unlink(f)
    if "s SATISFIABLE" in o:
        m={int(x) for l in o.splitlines() if l.startswith("v ") for x in l.split()[1:]};return [P[i-1][0] for i in range(1,len(P)+1) if i in m]
    return False if "UNSATISFIABLE" in o else None
if __name__=="__main__":
    n,h,D,secs=map(int,sys.argv[1:]);up=h*n-h*(h-1)//2
    if (up+D)%4:sys.exit()
    t=time.time();z=solve(n,h,D,secs);print(f"h={h} n={n} D={D} (conjecture's rate {h/2}):","timeout" if z is None else "impossible" if z is False else f"TILED with {len(z)} parts",f"{time.time()-t:.0f}s",flush=True)
    if z:
        os.makedirs(os.path.expanduser("~/hunt/out/slice"),exist_ok=True);json.dump(z,open(os.path.expanduser(f"~/hunt/out/slice/{n}_{h}_{D}.json"),"w"))
