"""Exhaustive check over connected graphs on n vertices, read as graph6 from stdin (nauty-geng -c n):
(1) the maximum of q1 * pi (signless Laplacian index times proximity) against 2n - 2, a 2013 AutoGraphiX survey row;
(2) the minimiser of R * a (Randic index times algebraic connectivity), VNS 19 Conjecture 4.
usage: nauty-geng -cq 10 | python src/agx/sweep_qpi_ra.py 10"""
import sys, numpy as np
n=int(sys.argv[1]); B=20000
def parse(s):
    s=s.strip(); v=[ord(c)-63 for c in s[1:]]; bits=[]
    for c in v: bits += [(c>>k)&1 for k in range(5,-1,-1)]
    A=np.zeros((n,n),dtype=np.int8); t=0
    for j in range(1,n):
        for i in range(j):
            if bits[t]: A[i,j]=A[j,i]=1
            t+=1
    return A
best_qp=(-1,None); best_ra=(1e9,None); second_ra=1e9; cnt=0
buf=[];gs=[]
def flush():
    global best_qp,best_ra,second_ra
    if not buf: return
    A=np.array(buf,dtype=np.float64); deg=A.sum(2)
    Q=A+np.einsum('bi,ij->bij',deg,np.eye(n)); L=np.einsum('bi,ij->bij',deg,np.eye(n))-A
    q1=np.linalg.eigvalsh(Q)[:,-1]; a=np.linalg.eigvalsh(L)[:,1]
    # distances by repeated squaring of reachability (n small): BFS via matrix powers
    D=np.where(A>0,1.0,np.inf); 
    for b in range(D.shape[0]): np.fill_diagonal(D[b],0)
    for k in range(n):
        D=np.minimum(D, D[:,:,k:k+1]+D[:,k:k+1,:])
    pi=D.sum(2).min(1)/(n-1)
    with np.errstate(divide='ignore'):
        inv=1/np.sqrt(np.einsum('bi,bj->bij',deg,deg))
    R=(A*inv).sum((1,2))/2
    qp=q1*pi; ra=R*a
    i=int(qp.argmax())
    if qp[i]>best_qp[0]: best_qp=(qp[i],gs[i])
    order=np.argsort(ra)
    for j in order[:2]:
        v=ra[j]
        if v<best_ra[0]-1e-12: second_ra=min(second_ra,best_ra[0]); best_ra=(v,gs[j])
        elif v<second_ra and gs[j]!=best_ra[1]: second_ra=v
    buf.clear(); gs.clear()
for line in sys.stdin:
    buf.append(parse(line)); gs.append(line.strip()); cnt+=1
    if len(buf)>=B: flush()
flush()
print(f"n={n} graphs={cnt} max q1*pi={best_qp[0]:.6f} at {best_qp[1]} (bound {2*n-2}: {'FAILS' if best_qp[0]>2*n-2+1e-9 else 'holds'})  min R*a={best_ra[0]:.10f} at {best_ra[1]} next={second_ra:.10f}")
