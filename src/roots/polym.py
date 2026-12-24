"""polym.py SEED SECONDS : Thawinrak, arXiv 2612.13314 Conj 6.3 -- h* of every integral polymatroid is real-rooted.
Laminar polymatroids. A tree is ('b',a,cap): a coordinates with x_i>=0 and sum <= cap; ('u',a,u,cap): also each x_i <= u;
('n',[children],cap): sum over all children <= cap. L(m) counts lattice points of the m-th dilate; h*_j uses L(0..j)."""
import sys,random,time;sys.path.insert(0,'src/roots')
from math import comb
from gp import real_roots
def mul(p,q,n):
    B=(max(p).bit_length()+max(q).bit_length()+min(len(p),len(q)).bit_length()+8)//8+1
    x=int.from_bytes(b''.join(v.to_bytes(B,'little') for v in p),'little')*int.from_bytes(b''.join(v.to_bytes(B,'little') for v in q),'little')
    s=x.to_bytes(B*(len(p)+len(q)),'little');return [int.from_bytes(s[i*B:i*B+B],'little') for i in range(min(n,len(p)+len(q)-1))]
def vec(t,m):
    if t[0]=='b':return [comb(s+t[1]-1,s) for s in range(m*t[2]+1)]
    if t[0]=='u':
        a,u,c=t[1:];w=m*u+1;return [sum((-1)**i*comb(a,i)*comb(s-i*w+a-1,a-1) for i in range(min(a,s//w)+1)) for s in range(min(m*c,a*m*u)+1)]
    v=[1]
    for k in t[1]:v=mul(v,vec(k,m),m*t[2]+1)
    return v
def dim(t):return t[1] if t[0]!='n' else sum(map(dim,t[1]))
def codeg(t):  # least m with an interior lattice point: all x_i=1 works for laminar caps
    if t[0]=='b':return t[1]//t[2]+1
    if t[0]=='u':return max(1//t[2]+1,t[1]//t[3]+1)
    return max([dim(t)//t[2]+1]+[codeg(k) for k in t[1]])
def hstar(t):
    d=dim(t);e=d+1-codeg(t);L=[sum(vec(t,m)) for m in range(e+1)]
    return [sum((-1)**i*comb(d+1,i)*L[j-i] for i in range(j+1)) for j in range(e+1)]
def test(t):
    h=hstar(t)
    if len(h)<3:return h,0,0
    r,d=real_roots(h);return h,r,d
def rnd(R,D):
    k=R.choice([2,2,3]);ch=[];big=R.randrange(k)
    for i in range(k):
        a=R.randint(20,400) if i==big else R.randint(1,D)
        c=1 if i==big else R.randint(1,3)
        ch.append(('b',a,c) if R.random()<.8 or a>60 or a<2 else ('u',a,1,R.randint(1,min(3,a))))
    tot=sum(c[-1] for c in ch);top=R.randint(max(c[-1] for c in ch),tot)
    t=('n',ch,top)
    if R.random()<.25:
        a=R.randint(1,6);c=R.randint(1,2);t=('n',[t,('b',a,c)],R.randint(max(top,c),top+c))
    return t
if __name__=='__main__':
    from itertools import product
    def brute(t,m):
        def ok(t,x):
            if t[0]=='b':return sum(x)<=m*t[2]
            if t[0]=='u':return sum(x)<=m*t[3] and max(x)<=m*t[2]
            i=0
            for k in t[1]:
                if not ok(k,x[i:i+dim(k)]):return False
                i+=dim(k)
            return sum(x)<=m*t[2]
        return sum(ok(t,x) for x in product(range(3*m+1),repeat=dim(t)))
    for t in(('n',[('b',2,1),('b',2,2)],2),('n',[('u',2,1,2),('b',1,1)],2),('n',[('b',1,2),('b',2,1),('b',1,1)],3)):
        assert [sum(vec(t,m)) for m in range(4)]==[brute(t,m) for m in range(4)],t
    assert hstar(('n',[('b',5,1),('b',8,1)],2))==[comb(5,j)*comb(8,j) for j in range(6)]
    seed,secs=int(sys.argv[1]),float(sys.argv[2]);R=random.Random(seed);t0=time.time();N=0;hits=[];mx=0
    while time.time()-t0<secs:
        t=rnd(R,R.choice([8,14,22]))
        if dim(t)+1-codeg(t)>34:continue
        h,r,d=test(t);N+=1;mx=max(mx,len(h)-1)
        assert min(h)>=0
        if r<d:hits.append((d,dim(t),t,f'{r}/{d}'))
    hits.sort(key=lambda z:z[:2]);print(seed,'tested',N,'max degree',mx,'hits',len(hits),*hits[:5],sep='\n   ' if hits else ' ')
