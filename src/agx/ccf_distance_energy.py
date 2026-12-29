# usage: nauty-geng -cq 9 21:21 | python src/agx/ccf_distance_energy.py 9 21
# CCF 2009 Conjecture 5: ED(G) <= 4n(n^2-2m-n)/(n^2-2m) for (n-2)(n-3)/2 <= m <= n(n-3)/2. geng -c n m on stdin.
import sys, numpy as np
n=int(sys.argv[1]); m=int(sys.argv[2]); B=20000
bound=4*n*(n*n-2*m-n)/(n*n-2*m)
def parse(s):
    v=[ord(c)-63 for c in s[1:]]; bits=[(c>>k)&1 for c in v for k in range(5,-1,-1)]
    A=np.zeros((n,n)); t=0
    for j in range(1,n):
        for i in range(j):
            if bits[t]: A[i,j]=A[j,i]=1
            t+=1
    return A
best=(-1,None); cnt=0; viol=0; buf=[]; gs=[]
def flush():
    global best, viol
    if not buf: return
    D=np.where(np.array(buf)>0,1.0,np.inf)
    for b in range(len(D)): np.fill_diagonal(D[b],0)
    for k in range(n): D=np.minimum(D,D[:,:,k:k+1]+D[:,k:k+1,:])
    ed=np.abs(np.linalg.eigvalsh(D)).sum(1)
    viol+=int((ed>bound+1e-9).sum()); i=int(ed.argmax())
    if ed[i]>best[0]: best=(ed[i],gs[i])
    buf.clear(); gs.clear()
for line in sys.stdin:
    buf.append(parse(line.strip())); gs.append(line.strip()); cnt+=1
    if len(buf)>=B: flush()
flush()
print(f"n={n} m={m} graphs={cnt} maxED={best[0]:.6f} at {best[1]} bound={bound:.6f} violators={viol}")
