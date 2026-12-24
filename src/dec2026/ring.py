"""ring.py : tilings of a ring (circumference p units, height h, both edges straight) by footprints with 4 up cells. up = down there, so only 8-cell footprints fit.
A solution repeats along the side for ever at zero deficit. usage: ring.py P H SECONDS   (cells (s,j), s mod 2p, 0<=j<h, up iff s-j even)"""
import sys,subprocess,os,tempfile
def tiles(f=os.path.join(os.path.dirname(os.path.abspath(__file__)),"tiles.txt")):
    T=[]
    for l in open(f).read().split("\n")[1:]:
        v=list(map(int,l.split()))
        if v:T.append((v[0],[tuple(v[2+3*i:5+3*i]) for i in range(v[1])]))
    return T
def solve(cells,P,secs):
    """exact cover of cells by the sets P with CaDiCaL"""
    nv=len(P);cl=[];cov={q:[] for q in cells}
    for i,s in enumerate(P,1):
        for q in s:cov[q].append(i)
    for v in cov.values():
        cl.append(v);w=list(v)
        while len(w)>5:
            b,w=w[:4],w[4:];nv+=1
            for i in range(4):
                cl+=[[-b[i],-b[j]] for j in range(i)];cl.append([-b[i],nv])
            w.append(nv)
        cl+=[[-w[i],-w[j]] for i in range(len(w)) for j in range(i)]
    fd,f=tempfile.mkstemp(suffix=".cnf");os.close(fd);open(f,"w").write(f"p cnf {nv} {len(cl)}\n"+"\n".join(" ".join(map(str,c))+" 0" for c in cl)+"\n")
    o=subprocess.run(["cadical","-q","-t",str(secs),f],capture_output=True,text=True).stdout;os.unlink(f)
    if "s SATISFIABLE" in o:
        m={int(x) for l in o.splitlines() if l.startswith("v ") for x in l.split()[1:]};return [sorted(P[i-1]) for i in range(1,len(P)+1) if i in m]
    return False if "UNSATISFIABLE" in o else None
def ring(p,h,secs):
    P=set()
    for d,t in tiles():
        if d or len(t)!=8:continue
        for s in range(2*p):
            for j in range(-8,h+8):
                q0=t[0]
                if (s-j)%2!=q0[2]:continue
                c=[((s+a-q0[0])%(2*p),j+b-q0[1]) for a,b,_ in t]
                if all(0<=b<h for _,b in c) and len(set(c))==8:P.add(frozenset(c))
    return solve([(s,j) for s in range(2*p) for j in range(h)],list(P),secs) if P else False
if __name__=="__main__":
    p,h,secs=map(int,sys.argv[1:]);z=ring(p,h,secs);print(f"circumference {p} height {h}:","timeout" if z is None else "impossible" if z is False else f"TILED {z}",flush=True)
