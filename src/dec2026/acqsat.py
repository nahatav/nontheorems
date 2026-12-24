"""acqsat.py N K R SECONDS [SEED] : SAT search for a partition of T_N into exactly K footprints (see acq.py), with footprints of positive deficit
(fewer than 4 up cells) allowed only within distance R of a corner (R = 0: allowed everywhere). Total deficit is then 4K - N(N+1)/2.
Prints and saves the partition; verify/check_acq.py checks it independently. UNSAT with R > 0 only excludes this restricted form."""
import sys,subprocess,os,json,tempfile,time
sys.path.insert(0,os.path.dirname(__file__))
import acq
def main(n,K,R,secs,seed=0):
    B=4*K-n*(n+1)//2
    def near(q):
        r,c=q;return min(r,(n-1-r)+c//2,(n-1-r)+(2*r-c)//2)<R
    P=[]
    for s in acq.place(n):
        d=4-sum(c%2==0 for r,c in s)
        if d==0 or R==0 or all(near(q) for q in s):P.append((s,d))
    nv=len(P);cl=[];cov={}
    for i,(s,d) in enumerate(P,1):
        for q in s:cov.setdefault(q,[]).append(i)
    if len(cov)<n*n:print("some cell cannot be covered");return
    for q,v in cov.items():
        cl.append(v)                          # at least one
        p=None                                # at most one, sequential in blocks of 4
        w=list(v)
        while len(w)>5:
            b,w=w[:4],w[4:];nv+=1
            for i in range(4):
                for j in range(i):cl.append([-b[i],-b[j]])
                cl.append([-b[i],nv])
            w.append(nv)
        for i in range(len(w)):
            for j in range(i):cl.append([-w[i],-w[j]])
    # total deficit <= B : unary counter over the footprints of positive deficit (equality is automatic when the partition has K parts or fewer)
    W=[(i,d) for i,(s,d) in enumerate(P,1) if d];prev=None
    for i,d in W:
        cur=list(range(nv+1,nv+B+1));nv+=B
        if d>B:cl.append([-i])
        for t in range(B):
            if prev:cl.append([-prev[t],cur[t]])
            if t<d:cl.append([-i,cur[t]])
            elif prev:cl.append([-i,-prev[t-d],cur[t]])
        if prev and d<=B:cl.append([-i,-prev[B-d]])
        prev=cur
    fd,f=tempfile.mkstemp(suffix=".cnf");os.close(fd)
    with open(f,"w") as h:
        h.write(f"p cnf {nv} {len(cl)}\n");h.write("\n".join(" ".join(map(str,c))+" 0" for c in cl)+"\n")
    t0=time.time();o=subprocess.run(["cadical","-q","-t",str(secs),"--sat",f"--seed={seed}",f],capture_output=True,text=True).stdout;os.unlink(f)
    tag=f"n={n} K={K} conjecture {acq.conj(n)} R={R} deficit budget {B} placements {len(P)} clauses {len(cl)} {time.time()-t0:.0f}s"
    if "s SATISFIABLE" in o:
        m={int(x) for l in o.splitlines() if l.startswith("v ") for x in l.split()[1:]};S=[sorted(P[i-1][0]) for i in range(1,len(P)+1) if i in m]
        print("FOUND",len(S),"parts",tag,flush=True);out=os.path.expanduser("~/hunt/out/acq");os.makedirs(out,exist_ok=True)
        json.dump({"n":n,"parts":S},open(f"{out}/T{n}_{len(S)}.json","w"));return
    print("UNSAT" if "UNSATISFIABLE" in o else "timeout",tag,flush=True)
if __name__=="__main__":main(*map(int,sys.argv[1:]))
