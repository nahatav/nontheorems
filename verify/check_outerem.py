"""Check labellings printed by src/edgemagic/outerem.cpp (stdin), argument p: labels are exactly 2..2p-2, sums constant mod p, graph is a triangulated p-gon."""
import sys
p=int(sys.argv[1]);good=bad=none=0
for line in sys.stdin:
    if line.startswith("NONE"):none+=1;continue
    E={}
    for w in line.split():
        e,l=w.split(":");x,y=sorted(map(int,e.split("-")));E[x,y]=int(l)
    s=[0]*p
    for (x,y),l in E.items():s[x]+=l;s[y]+=l
    ch=[e for e in E if e[1]-e[0] not in (1,p-1)]
    cross=any(a<c<b<d or c<a<d<b for a,b in ch for c,d in ch)
    ok=sorted(E.values())==list(range(2,2*p-1)) and len({v%p for v in s})==1 and len(ch)==p-3 and not cross and all((i,i+1) in E for i in range(p-1)) and (0,p-1) in E
    good+=ok;bad+=not ok
print(f"p={p}: correct labellings {good}, wrong {bad}, graphs with none {none}")
