"""arXiv 1112.6125 Conj 1.1: |G| divides the number of semicharacters (f: G -> C*, f(gh)=f(g)f(h) whenever gh=hg).
G = V x Z, V = prod Z/n_i, Z = prod Z/m_k, (v,z)(w,y) = (v+w, z+y+beta(v,w)), beta_k = sum c[k][i][j] v_i w_j mod m_k.  All p-groups for one p.
Z is central, so f is given by f_v (v in V) and a character of Z. The count is the order of the abelian group with these generators and relations."""
import numpy as np,itertools as I,random,sys,time
def order(M,p,E):                       # log_p of |Z^n / rows|, by elimination over Z/p^E, minimal valuation first (each elementary divisor must be < p^E)
    q=p**E;M=M%q;n=M.shape[1];tot=0;val=np.full(q,E,np.int8)
    for e in range(E-1,-1,-1):val[np.arange(q)%p**e==0]=np.maximum(0,e) if e else 0
    a=np.arange(q);val[:]=0
    for e in range(1,E+1):val[a%p**e==0]=e
    for s in range(n):
        v=val[M];k=int(v.argmin());i,j=divmod(k,M.shape[1]);e=int(v[i,j])
        if e>=E:return None             # infinite or exponent too large
        tot+=e;u=int(M[i,j])//p**e;r=M[i]//p**e*pow(u,-1,q)%q      # row i = p^e * (unit) * r
        c=(M[:,j]//p**e)%q
        M=(M-c[:,None]*(p**e*r%q)[None])%q;M=np.delete(M,j,1);M=M[M.any(1)]
        if len(M)==0 and M.shape[1]:return None
        if M.shape[1]==0:break
    return tot
def count(n,m,c,p,E=4):
    V=np.array(list(I.product(*map(range,n))));idx={tuple(v):i for i,v in enumerate(V)};N=len(V);k=len(m)
    beta=np.stack([V@np.array(ck)@V.T%mk for ck,mk in zip(c,m)],2)                                  # N x N x k
    com=(((beta-beta.transpose(1,0,2))%np.array(m))==0).all(2);rad=np.cumprod([1]+list(n[::-1]))[:-1][::-1]
    a,b=np.nonzero(np.triu(com));s=((V[a]+V[b])%np.array(n))@rad;R=np.zeros((len(a)+k,N+k),np.int64);r=np.arange(len(a))
    np.add.at(R,(r,a),1);np.add.at(R,(r,b),1);np.add.at(R,(r,s),-1);R[r,N:]=-beta[a,b]
    for t in range(k):R[len(a)+t,N+t]=m[t]
    R=np.unique(R%p**E,axis=0)
    if len(R)>3*(N+k)+50:               # random combinations keep the row span w.h.p.; only used to shrink, rows are cycled in blocks so nothing is lost
        out=np.zeros((0,N+k),np.int64)
        for z in range(0,len(R),2*(N+k)):out=reduce(np.vstack([out,R[z:z+2*(N+k)]]),p,E)
        R=out
    return order(R,p,E)
def reduce(M,p,E):                       # Howell-like row reduction preserving the row span: at most E*n rows
    q=p**E;M=M%q;out=[]
    for j in range(M.shape[1]):
        while 1:
            col=M[:,j];nz=np.nonzero(col)[0]
            if len(nz)==0:break
            best=min(range(E),key=lambda e:0 if (col[nz]%p**(e+1)!=0).any() else 1);i=nz[np.nonzero(col[nz]%p**(best+1))[0][0]]
            row=M[i]*pow(int(M[i,j])//p**best,-1,q)%q;f=M[:,j]//p**best;M=(M-f[:,None]*row[None])%q
            out.append(row);M=np.vstack([M,row*p**(E-best)%q]) if best else M;M=M[M.any(1)]
            break
    return np.array(out) if out else np.zeros((0,M.shape[1]),np.int64)
def heis(d,n):
    J=np.zeros((2*n,2*n),int)
    for i in range(n):J[2*i,2*i+1]=1
    return [d]*(2*n),[d],[J.tolist()]
if __name__=='__main__':
    lg=lambda x,p:round(np.log(x)/np.log(p))
    for d,n,p in((2,1,2),(2,2,2),(3,1,3),(3,2,3),(4,1,2),(4,2,2),(8,1,2)):
        a,m,c=heis(d,n);t=time.time();E=5 if p==2 else 3
        print(f'Heisenberg group mod {d}, n={n}: log_{p}|G| = {lg(d**(2*n+1),p)}, log_{p} count = {count(a,m,c,p,E)}  {time.time()-t:.1f}s',flush=True)
    random.seed(int(sys.argv[1]));T=float(sys.argv[2]);t0=time.time();N=0;eq=0;bad=0
    while time.time()-t0<T:
        p=random.choice([2,2,2,3]);n=[p**random.choice([1,1,1,2,2,3]) for _ in range(random.randint(2,5))]
        if np.prod(n)>(128 if p==2 else 81):continue
        m=[p**random.choice([1,1,2,2,3]) for _ in range(random.randint(1,3))]
        c=[[[random.randrange(mk)*(mk//np.gcd(mk,min(a,b))) %mk if random.random()<.6 else 0 for b in n] for a in n] for mk in m];c=[[[int(x) for x in r] for r in ck] for ck in c]
        k=count(n,m,c,p,6 if p==2 else 5);N+=1;g=lg(np.prod(n)*np.prod(m),p)
        if k is None:continue
        eq+=k==g
        if k<g:
            bad+=1
            if bad<6:print('CANDIDATE p',p,'V',n,'Z',m,'c',c,'log|G|',g,'log count',k,flush=True)
    print('random class<=2 groups',N,'equal',eq,'below',bad)
