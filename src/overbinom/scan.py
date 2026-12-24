"""arXiv 1701.07915: Conj 7.1 (coefficients of q^N unimodal in t), 7.2 (t=1 unimodal in q), exact integers. usage: scan.py lo hi (n range, m>=n)  | scan.py 44 N for Conj 4.4"""
import sys,time
from functools import lru_cache
@lru_cache(None)
def gb(a,b):
    if b<0 or b>a:return (0,)
    if b==0 or b==a:return (1,)
    x=gb(a-1,b-1);y=gb(a-1,b);r=[0]*(b*(a-b)+1)      # [a,b]=[a-1,b-1]+q^b[a-1,b]
    for i,c in enumerate(x):r[i]+=c
    for i,c in enumerate(y):r[i+b]+=c
    return tuple(r)
def uni(s):
    i=0
    while i+1<len(s) and s[i]<=s[i+1]:i+=1
    while i+1<len(s) and s[i]>=s[i+1]:i+=1
    return i+1==len(s)
def mul(x,y):                          # exact product by packing into big integers
    B=(max(x).bit_length()+max(y).bit_length()+16)//8+1
    p=lambda s:int.from_bytes(b''.join(c.to_bytes(B,'little') for c in s),'little')
    n=len(x)+len(y)-1;z=(p(x)*p(y)).to_bytes(B*n,'little');return [int.from_bytes(z[i*B:i*B+B],'little') for i in range(n)]
lo,hi=map(int,sys.argv[1:3]);t0=time.time();cnt=0
if lo==44:
    for n in range(1,hi+1):            # (1-q)(-q^n)_n/(q^n)_n + q, power series
        L=6*n+400;a=[1]+[0]*L
        for i in range(n,2*n):
            for j in range(L,i-1,-1):a[j]+=a[j-i]
            for j in range(i,L+1):a[j]+=a[j-i]
        d=[a[0]]+[a[j]-a[j-1] for j in range(1,L+1)];d[1]+=1
        m=[j for j in range(L+1) if d[j]<0]
        if m:print('Conj 4.4 FAILS n',n,'at',m[:10],[d[j] for j in m[:10]])
    print('4.4 done n <=',hi);sys.exit()
LIM=int(sys.argv[3]) if len(sys.argv)>3 else 200
for s in range(2,LIM):
    for n in range(lo,hi):
        m=s-n
        if m<n:continue
        if time.time()-t0>55:print('n',lo,hi,'done m+n <',s,'cases',cnt);sys.exit()
        R=[]
        for k in range(n+1):R.append([0]*(k*(k+1)//2)+mul(gb(m,k),gb(m+n-k,n-k)))
        N=m*n+1;R=[r+[0]*(N-len(r)) for r in R];cnt+=1
        if n==m==4:assert [r[8] for r in R[:4]]==[8,17,12,3]
        if not uni([sum(c) for c in zip(*R)]):print('Conj 7.2 FAILS m',m,'n',n,flush=True)
        for q,c in enumerate(zip(*R)):
            if not uni(c):print('Conj 7.1 FAILS m',m,'n',n,'q^',q,c,flush=True);break
print('n',lo,hi,'finished m+n <',LIM,'cases',cnt)
