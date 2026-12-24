"""WOWII 343 for ALL trees with a degree-2 vertex: gamma_t(T) <= A(complement T) + ceil(c/2), c = components of <D2>.
For trees A(complement) >= floor(n/2) (see problems/wowii-leftovers.md), so test gamma_t <= floor(n/2)+ceil(c/2).
Rooted-tree DP. Cost vector for the root: (in D & dominated, in D & not yet, out & dominated, out & not yet).
Stored value = 2*cost - n - c, so the size drops out. Operations are monotone, so only Pareto-maximal vectors are kept.
If the state set closes, the result covers every tree. c = #D2 vertices - #D2-D2 edges."""
import sys,time
INF=10**6
t0=time.time()
add=lambda x,y:INF if x>=INF or y>=INF else x+y
def close(k,q,v):  # root gets a parent: degree k+1. Returns (is D2, vector after counting c, change of c)
    d2=k==1;dc=1-q if d2 else 0
    return d2,tuple(x if x>=INF else x-dc for x in v),dc
def join(v,w):
    a,b,c,d=v;A,B,Cc,Dd=w;i=min(A,B);o=min(Cc,Dd)
    return (min(add(a,min(i,o)),add(b,i)),add(b,o),min(add(c,min(A,Cc)),add(d,A)),add(d,Cc))
# key = (children capped at 3, D2 children (only for k<=2), n mod 2, c mod 2, some D2 vertex counted yet)
S={};prov={};leaf=(INF,1,INF,-1);k0=(0,0,1,0,0)
def put(key,v,p):
    L=S.setdefault(key,[])
    if any(all(x>=y for x,y in zip(u,v)) for u in L):return False
    S[key]=[u for u in L if not all(y>=x for x,y in zip(u,v))]+[v];prov[key,v]=p;return True
def build(key,v):
    p=prov[key,v];return () if p is None else build(*p[0])+(build(*p[1]),)
def size(t):return 1+sum(map(size,t))
put(k0,leaf,None);new=[(k0,leaf)];rnd=0;best={}
def final(key,v):
    k,q,np,cp,has=key;g=min(v[0],v[2])
    if g>=INF or k==0:return
    if k==2:dc=1-q;g-=dc;cp=(cp+dc)%2
    if not(has or k==2):return
    # root with k==1 is a leaf. violation: gamma_t >= floor(n/2)+ceil(c/2)+1
    slack=g-(2-np+cp);best[np,cp]=max(best.get((np,cp),-99),slack)
    if slack>=0:
        t=build(key,v);print('LEAD: n',size(t),'key',key,'vec',v,'tree',t);sys.exit()
while new and time.time()-t0<60 and rnd<400:
    rnd+=1;allst=[(k,v) for k in S for v in S[k]];ns=set(new);nxt=[]
    for (k1,v1) in allst:
        for (k2,v2) in allst:
            if (k1,v1) not in ns and (k2,v2) not in ns:continue
            d2,w,dc=close(k2[0],k2[1],v2);k=min(3,k1[0]+1);q=k1[1]+d2 if k<=2 else 0
            key=(k,q,(k1[2]+k2[2])%2,(k1[3]+k2[3]+dc)%2,int(k1[4] or k2[4] or d2));v=join(v1,w)
            if put(key,v,((k1,v1),(k2,v2))):nxt.append((key,v));final(key,v)
    new=[(k,v) for k,v in nxt if v in S[k]]
print('rounds',rnd,'closed',not new,'states',sum(map(len,S.values())),'best slack by (n,c) parity (>=0 would violate):',best,'max finite entry',max(x for L in S.values() for v in L for x in v if x<INF))
