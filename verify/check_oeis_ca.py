"""Independent check of the OEIS cellular-automaton counterexamples (problems/oeis.md): plain dictionaries of cells, straight from the rule definition; nothing shared with src/oeis.
Prints, for each entry, the first index where the conjectured recurrence (Barker / Wu) fails."""
import sys
sys.set_int_max_str_digits(0) if hasattr(sys,'set_int_max_str_digits') else None
def eca(rule,N):
    """middle column of elementary rule, one ON cell; lists with 2 spare cells of tracked background"""
    row=[1];bg=0;col=[]
    for n in range(N+1):
        col.append(row[n])
        p=[bg,bg]+row+[bg,bg];row=[rule>>(4*p[i-1]+2*p[i]+p[i+1])&1 for i in range(1,len(p)-1)];bg=rule>>(7*bg)&1
    return col
def vn(code,N,want):
    """2D rule, quadrant symmetry NOT used; numpy only for speed; grid larger than the light cone by 3 so the edge is pure background"""
    import numpy as np
    G=2*N+7;c=N+3;a=np.zeros((G,G),dtype=np.uint8);a[c,c]=1;tab=np.array([code>>i&1 for i in range(10)],dtype=np.uint8);out=[]
    for n in range(N+1):
        out.append((''.join(map(str,a[c,c-n:c+1])),''.join(str(a[c-k,c-k]) for k in range(n,-1,-1))))
        s=np.empty_like(a);bg=a[0,0];p=np.full((G+2,G+2),bg,dtype=np.uint8);p[1:-1,1:-1]=a
        a=tab[2*(p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:])+a]
    return out
def first(a,co,start):
    """first n >= start with a(n) != sum co[k]*a(n-k)"""
    return next((n for n in range(start,len(a)) if a[n]!=sum(c*a[n-k] for k,c in co.items())),None)
s='';m=[]
for b in eca(137,1000):s+=str(b);m.append(int(s))
print('A267514 rule 137 middle column: a(0..8) =',m[:9]);print('  a(n)=10a(n-1)+a(n-7)-10a(n-8), n>7, first fails at',first(m,{1:10,7:1,8:-10},8),'; column bits 48..76:',s[48:77])
import re
R=dict(re.findall(r'(A\d+) (\d+)',' '.join(sys.argv[1:])))
for A,(col,rev,base,co,st) in {'A285945':(1,0,10,{2:111,4:-1110,6:1000},7),'A285946':(1,1,10,{2:111,4:-1110,6:1000},7),'A281741':(0,0,2,{2:1,8:256,10:-256},24),'A281742':(0,1,2,{2:4,8:1,10:-4},24)}.items():
    if A not in R:continue
    N=430 if A.startswith('A281') else 60
    v=[int(t[col][::-1] if rev else t[col],base) for t in vn(int(R[A]),N,None)]
    print(A,'rule',R[A],'first terms',v[:8],'recurrence first fails at',first(v,co,st))
