"""sweep.py PART SECONDS : SAT on random irreducible admissible clustered sequences, n = 24..40, shapes {2^a}, {2^a,3}, {2^a,4}, {1,2^a,3}, {1^a,4}, {1^a,5}."""
import sys,random,time;sys.path.insert(0,sys.path[0])
from sat import solve
R=random.Random(int(sys.argv[1]));T=time.time();N=0;st={};uns=[]
while time.time()-T<float(sys.argv[2]):
    n0=R.randint(24,40);k=R.choice('abcdef');P={'a':[2]*(n0//2),'b':[2]*((n0-3)//2)+[3],'c':[2]*((n0-4)//2)+[4],'d':[1]+[2]*((n0-4)//2)+[3],'e':[1]*min(n0-4,24)+[4],'f':[1]*min(n0-5,24)+[5]}[k]
    R.shuffle(P);n=sum(P);g=R.choice([2,2,3,3,4]);cut=sorted(R.sample(range(1,len(P)),g-1));ok=False
    for _ in range(300):                                     # random cluster starts, then shift the last cluster to hit the total
        v=[];u=R.randint(max(1,n//3),n-1)
        for i in range(len(P)):
            if i in cut:u+=R.randint(1,max(2,2*n//g))
            v.append(u);u+=1
        c=cut[-1];w=sum(P[c:]);df=n*(n-1)-sum(a*b for a,b in zip(v,P))
        if df%w:continue
        v=v[:c]+[a+df//w for a in v[c:]]
        if v[c]<=v[c-1] or v[-1]>2*n-2:continue
        t=s=0;ok=True
        for i,(a,b) in enumerate(zip(v,P)):
            t+=b;s+=a*b
            if s<t*(t-1) or (s==t*(t-1) and t<n):ok=False;break
        if ok:break
    if not ok:continue
    q=list(zip(v,P));r,p=solve(q,60);N+=1;st[r]=st.get(r,0)+1
    if r!='REALISED':uns.append(q);print(r,'n=%d'%n,''.join('(%d:%d)'%z for z in q),flush=True)
print('part',sys.argv[1],'tested',N,st)
