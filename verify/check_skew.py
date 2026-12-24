"""Independent check: list every standard Young tableau of skew shape (15,8)/(6) (17 cells), count ordinary descents, count real roots with SymPy."""
import sympy as sp
from itertools import combinations
from fractions import Fraction
def poly(lam,mu):
    N=sum(lam)-sum(mu);a=lam[0]-mu[0];c={}
    for S in combinations(range(1,N+1),a):          # entries of the top row
        T=[list(S),[x for x in range(1,N+1) if x not in S]]
        if all(T[0][j-mu[0]]<T[1][j-mu[1]] for j in range(max(mu),min(lam))):
            row={x:i for i in(0,1) for x in T[i]};d=sum(row[i+1]>row[i] for i in range(1,N));c[d]=c.get(d,0)+1
    return c
if __name__=='__main__':
    t=sp.symbols('t')
    for lam,mu in(((15,8),(6,0)),((15,9),(7,0)),((20,9),(8,0))):
        c=poly(lam,mu);p=sp.Poly(sum(v*t**k for k,v in c.items()),t);q=sp.Poly(sp.cancel(p.as_expr()/t**min(c)),t)
        print(lam,mu,p.as_expr(),'| degree without zero roots',q.degree(),'distinct real roots',q.count_roots(),'squarefree',q.is_sqf)
        print('   non-real:',[sp.N(r,12) for r in q.nroots(n=30) if abs(sp.im(r))>1e-15])
        co=[int(x) for x in q.all_coeffs()[::-1]];print('   log-concave:',all(co[i]**2>=co[i-1]*co[i+1] for i in range(1,len(co)-1)))
