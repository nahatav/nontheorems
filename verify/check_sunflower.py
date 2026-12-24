"""Independent check of src/dec2026/sunflower.cpp: build the sets and the covered graph explicitly, count independent sets directly with exact
integers, and compare the smallest positive root of I(G,-z) with the C++ value. Disconnected profiles have repeated roots: there the C++ Newton
stops early, from the left, and overstates theta (by up to 0.4% here). That can only create a false hit, never hide one. usage: check_sunflower.py BINARY"""
import random,subprocess,sys
from decimal import Decimal,getcontext
from itertools import combinations
def poly(sets):
    V=sorted(set().union(*sets));ad={v:set() for v in V}
    for s in sets:
        for a in s:ad[a]|=s-{a}
    def f(L):
        if not L:return [1]
        v=max(L,key=lambda u:len(ad[u]&L));A=f(L-{v});B=[0]+f(L-{v}-ad[v]);n=max(len(A),len(B));return [(A[i] if i<len(A) else 0)+(B[i] if i<len(B) else 0) for i in range(n)]
    return f(frozenset(V))
def root(P):
    """Newton from 0 in 120-digit decimals (disconnected profiles have repeated roots, where floats lose most digits)."""
    getcontext().prec=120;D=Decimal;z=D(0)
    for _ in range(3000):
        f=d=D(0)
        for i in range(len(P)-1,-1,-1):d=d*z+f;f=f*z+P[i]*(-1)**i  # Horner, value and derivative
        if f<=0 or d>=0:break
        n=z-f/d
        if n-z<D(10)**-18:z=n;break
        z=n
    return float(z)
if __name__=="__main__":
    random.seed(5);cases=[];lines=[]
    while len(cases)<300:
        g=random.randint(1,4);c=random.randint(2,5);m=[random.randint(1,2) for _ in range(g)];w={}
        for _ in range(random.randint(0,4)):J=random.randrange(1,1<<g);w[J]=w.get(J,0)+1
        n=0;S=[[set() for _ in range(k)] for k in m]
        for J,k in w.items():
            for _ in range(k):
                n+=1
                for j in range(g):
                    if J>>j&1:
                        for s in S[j]:s.add(n)
        L=[s for q in S for s in q]
        if any(len(s)>c for s in L):continue
        for s in L:
            while len(s)<c:n+=1;s.add(n)
        if len({frozenset(s) for s in L})<len(L):continue
        cases.append(L);lines.append(f"{g} {c} {' '.join(map(str,m))} {len(w)} "+' '.join(f'{J} {k}' for J,k in w.items()))
    out=subprocess.run([sys.argv[1],"eval"],input="\n".join(lines),capture_output=True,text=True).stdout.split()
    err=[9 if o=="invalid" else abs(float(o)*root(poly(L))-1) for o,L in zip(out,cases)]
    def conn(L):
        s=set(L[0]);
        for _ in L:
            for q in L:
                if q&s:s|=q
        return s==set().union(*L)
    con=[i for i in range(300) if conn(cases[i])];print('connected',len(con),'largest relative error',max(err[i] for i in con),'; disconnected',300-len(con),'largest',max([err[i] for i in range(300) if i not in con]))
    bad=[i for i in range(300) if err[i]>1e-6];print("random profiles",len(cases),"disagreements",len(bad),bad[:5])
