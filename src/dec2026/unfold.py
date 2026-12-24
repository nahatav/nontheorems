"""unfold.py FOLDED OUT : turn a folded tiling (fold.py cells, foldx output) into the full list of footprints of T_n."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import acq
def rot(q,n):
    r,c=q;k=c//2
    x,y,z=(n-1-r,k,r-k) if c%2==0 else (n-1-r,k,r-1-k)
    return (n-1-y,2*z+c%2)
L=open(sys.argv[1]).read().split("\n");n=int(L[0]);good={}
for s in acq.place(n):
    a=frozenset(rot(q,n) for q in s);b=frozenset(rot(q,n) for q in a)
    o=frozenset(min(q,rot(q,n),rot(rot(q,n),n)) for q in s);good.setdefault((1 if a==s else 3 if not s&a else 0,o),(s,a,b))
out=[]
for l in L[1:]:
    v=list(map(int,l.split()))
    if v:s=good[(v[0],frozenset(zip(v[1::2],v[2::2])))];out+=list(s) if v[0]==3 else [s[0]]
open(sys.argv[2],"w",newline="\n").write(f"{n}\n"+"\n".join(" ".join(f"{r},{c}" for r,c in sorted(s)) for s in out)+"\n");print("n",n,"parts",len(out),"cells",sum(map(len,out)),"distinct",len(set().union(*out)))
