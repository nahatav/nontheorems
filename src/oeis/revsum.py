"""A072041: numbers of the form N = k + reverse(k) with exactly n solutions k.
For k of fixed length d the pair sums s_i = k_i + k_{d-1-i} form a palindrome and N = sum s_i 10^i determines them
(two palindromes with entries 0..18 and equal value are equal).  So count(N) = P_d(N), or P_d(N) + P_{d+1}(N) when
both lengths work.  P is a product of pair weights: 10-|s-9| (outer pair: number of (a,b), a>=1), middle digit: 1 if s even.
Search all N having both lengths: finite automaton over (low carry, high part, last s) carrying the products (P,Q)."""
import sys
from collections import deque
LIM=int(sys.argv[1]) if len(sys.argv)>1 else 300
w=[10-abs(s-9) for s in range(19)]
w0=[0]+[sum(1 for a in range(1,10) if 0<=s-a<=9) for s in range(1,19)]
def smooth7(n):
    for p in(2,3,5,7):
        while n%p==0:n//=p
    return n==1
best={}  # total -> (length, s, t, P, Q)
def fin(P,Q,s,t,mid):
    n=P+Q
    if n<=LIM and (n not in best or len(t)*2<best[n][0]):best[n]=(len(t)*2,s,t,P,Q,mid)
# state: (c, H, sprev, P, Q); paths kept through parents
par={};dq=deque()
start=(0,0,0,1,1,True)
par[start]=None;dq.append(start)
def path(st):
    s=[];t=[]
    while par[st] is not None:
        st,a,b=par[st];s.append(a);t.append(b)
    return s[::-1],t[::-1]
while dq:
    st=dq.popleft();c,H,sp,P,Q,first=st
    for t in range(19):
        wt=(w0 if first else w)[t]
        if not wt or Q*wt>LIM:continue
        H2=10*H+t-sp
        if abs(H2)>3:continue
        for s in range(19):
            e=t-s+c
            if e%10:continue
            c2=e//10
            # finish A: total length of t even; this s is the middle digit of k (length d odd)
            if s%2==0 and H2+c2==0 and not (first and s==0):
                a,b=path(st);fin(P,Q*wt,a+[s],b+[t],'s')
            ws=(w0 if first else w)[s]
            if not ws or P*ws+Q*wt>LIM:continue
            n=(c2,H2,s,P*ws,Q*wt,False)
            if n not in par:
                par[n]=(st,s,t);dq.append(n)
                tm=s-c2-10*H2        # finish B: middle digit sum of t
                if 0<=tm<=18 and tm%2==0:
                    a,b=path(n);fin(P*ws,Q*wt,a,b+[tm],'t')
def value(half,mid):   # half list -> N ; mid True: last entry is a single middle digit
    full=half+(half[-2::-1] if mid else half[::-1]);return sum(x*10**i for i,x in enumerate(full)),len(full)
print('states',len(par),'limit',LIM)
rows=[]
for n in sorted(best):
    L,s,t,P,Q,m=best[n]
    N1,d1=value(s,m=='s');N2,d2=value(t,m=='t');assert N1==N2 and d2==d1+1,(n,s,t,N1,N2)
    rows.append((n,N1,P,Q,d1))
new=[r for r in rows if not smooth7(r[0])]
print('totals with two lengths:',[r[0] for r in rows][:60]);print('not 7-smooth (these refute the -1 terms):',len(new))
for r in new[:40]:print('  n =',r[0],' N =',r[1],' = ',r[2],'+',r[3],' lengths',r[4],r[4]+1)
if __name__=='__main__':
    from collections import Counter
    B=int(sys.argv[2]) if len(sys.argv)>2 else 10**6
    C=Counter(k+int(str(k)[::-1]) for k in range(B));lo=B
    chk=Counter(v for N,v in C.items() if N<lo);print('brute force, N below",B,", non-7-smooth counts seen:',[(v,min(N for N in C if C[N]==v and N<lo)) for v in sorted(chk) if not smooth7(v)])
