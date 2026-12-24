"""fold.py OUT N1 N2 ... : fold T_N by its 120-degree rotation. Writes OUT/fold_N.txt: number of cell orbits, number of footprint orbits, LP value of T_N,
the orbit order used by the scan (as cells), and for each footprint orbit: how many parts it stands for (3, or 1 when it is invariant), its loss, its orbits.
A partition of the orbits of total parts K is exactly a partition of T_N into K footprints that is invariant under the rotation."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import acq,numpy as np
from scipy.optimize import linprog
def rot(q,n):
    r,c=q;k=c//2
    if c%2==0:x,y,z=n-1-r,k,r-k
    else:x,y,z=n-1-r,k,r-1-k
    x,y,z=y,z,x;r=n-1-x
    return (r,2*y+c%2)
def fold(n,out):
    P=acq.place(n);cells=[(r,c) for r in range(n) for c in range(2*r+1)];rep={}
    for q in cells:
        a=rot(q,n);b=rot(a,n);assert rot(b,n)==q;rep[q]=min(q,a,b)
    orb={}
    for s in P:
        a=frozenset(rot(q,n) for q in s);b=frozenset(rot(q,n) for q in a);o=frozenset(rep[q] for q in s)
        if a==s:orb[o]=min(orb.get(o,3),1);inv=1
        elif not (s&a):orb[o]=orb.get(o,3)      # disjoint from its images (s&b empty follows)
    R=sorted(set(rep.values()));ix={q:i for i,q in enumerate(R)};size=[0]*len(R)
    for q in cells:size[ix[rep[q]]]+=1
    # weights for the folded problem: maximise sum(size*w) with 3*sum_{o} w <= 3 for free orbits, and sum over all cells <= 1 for invariant footprints
    keys=list(orb);A=np.zeros((len(keys),len(R)));b=np.zeros(len(keys))
    for i,o in enumerate(keys):
        for q in o:A[i,ix[q]]=3 if orb[o]==3 else size[ix[q]]
        b[i]=orb[o]
    from scipy.sparse import csr_matrix
    y=linprog(-np.array(size,float),A_ub=csr_matrix(A),b_ub=b,bounds=(None,None),method="highs-ipm").x
    lp=float(np.dot(size,y));loss=b-A@y;assert loss.min()>-1e-6
    # scan order: distance from the corner, in the folded triangle (centroid distance, nearest image)
    def pt(q):
        r,c=q;k=c/2;return np.array([(r*.8660254),k-r/2.])+(np.array([.577,0]) if c%2==0 else np.array([.289,0]))
    d={}
    for q in cells:
        v=np.linalg.norm(pt(q)-pt((0,0)));d[rep[q]]=min(d.get(rep[q],9e9),v)
    order=sorted(R,key=lambda q:(round(d[q],6),q));pos={q:i for i,q in enumerate(order)}
    with open(f"{out}/fold_{n}.txt","w",newline="\n") as f:
        f.write(f"{n} {len(R)} {len(keys)} {lp:.9f}\n"+" ".join(f"{r} {c}" for r,c in order)+"\n")
        for i,o in enumerate(keys):f.write(f"{orb[o]} {loss[i]:.9f} {len(o)} "+" ".join(str(pos[q]) for q in o)+"\n")
    print(f"n={n} orbits {len(R)} footprint orbits {len(keys)} folded LP {lp:.4f} conjecture {acq.conj(n)}",flush=True)
for n in map(int,sys.argv[2:]):fold(n,sys.argv[1])
