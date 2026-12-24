"""semi.py SEED SECONDS : is W_P(t)=sum over linear extensions of t^des real-rooted for unit interval orders P? (page: true for n<=12). Hill-climb on root closeness, exact check."""
import sys,random,time;sys.path.insert(0,'src/roots')
import mpmath as mp
from gp import real_roots
def W(reach):  # element i < j in P iff j > reach[i]; labels = left-endpoint order; pred[j] = {i : reach[i]<j}
    n=len(reach);pred=[sum(1<<i for i in range(j) if reach[i]<j) for j in range(n)];B=5*n;st={(0,-1):1}
    for _ in range(n):
        nw={}
        for (I,l),p in st.items():
            for j in range(n):
                if not I>>j&1 and pred[j]&~I==0:
                    k=(I|1<<j,j);nw[k]=nw.get(k,0)+(p<<B if l>j else p)
                if not I>>j&1 and pred[j]&~I and j>0 and reach[0]<j and pred[j-1]&~I:break
        st=nw
    p=sum(st.values());c=[]
    while p:c.append(p&((1<<B)-1));p>>=B
    return c
def gap(c):
    mp.mp.dps=60
    try:r=mp.polyroots(c[::-1],maxsteps=300,extraprec=300)
    except mp.libmp.NoConvergence:
        r,d=real_roots(c);return -1 if r<d else 1
    if any(abs(mp.im(z))>mp.mpf(10)**-25*abs(z) for z in r):return -1
    r=sorted(abs(mp.re(z)) for z in r);return min([float(b/a)-1 for a,b in zip(r,r[1:])],default=9)
if __name__=='__main__':
    # validation against direct enumeration
    from itertools import permutations
    for re_ in([1,2,3,3],[2,2,4,4,4],[1,3,3,4,4]):
        n=len(re_);c={}
        for w in permutations(range(n)):
            pos={x:i for i,x in enumerate(w)}
            if all(pos[i]<pos[j] for i in range(n) for j in range(i+1,n) if j>re_[i]):d=sum(a>b for a,b in zip(w,w[1:]));c[d]=c.get(d,0)+1
        assert W(re_)==[c.get(k,0) for k in range(max(c)+1)],(re_,c,W(re_))
    R=random.Random(int(sys.argv[1]));t=time.time();N=0;best=(9,);hits=[];mx=0
    while time.time()-t<float(sys.argv[2]):
        n=R.randint(13,26);w=R.randint(2,5);a=[]
        for i in range(n):a.append(max(a[-1] if a else 0,min(n-1,i+R.randint(0,w-1))))
        cur=gap(W(a));N+=1
        for _ in range(25):
            if time.time()-t>float(sys.argv[2]):break
            b=a[:];i=R.randrange(n);b[i]=min(n-1,max(i,b[i]+R.choice([-1,1,-2,2])))
            if b[i]-i>5 or any(x>y for x,y in zip(b,b[1:])):continue
            c=W(b);g=gap(c);N+=1;mx=max(mx,n)
            if g<0:
                r,d=real_roots(c)
                if r<d:hits.append((n,b,f'{r}/{d}'));break
            if g<cur:a,cur=b,g
        best=min(best,(cur,n,a))
    print(sys.argv[1],N,'orders tested, n to',mx,'hits',hits[:3],'closest',best)
