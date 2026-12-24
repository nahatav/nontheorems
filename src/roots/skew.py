"""Descent polynomials of standard Young tableaux of skew shape with two rows overlapping in ONE column:
lambda/mu = (m+n-1, m)/(m-1): lower row A (m cells), upper row B (n cells), first cell of B lies above last cell of A.
Every word in m A's and n B's is a tableau except A..AB..B. ordinary descent = B then A, natural descent = A then B."""
import sys;sys.path.insert(0,'src/roots')
from math import comb
from gp import real_roots
def ordinary(m,n):return [comb(m,k)*comb(n,k) for k in range(1,min(m,n)+1)]          # divided by t
def natural(m,n):c=[comb(m,k)*comb(n,k) for k in range(min(m,n)+1)];c[1]-=1;return c   # words with k factors AB
def brute(m,n):
    from itertools import combinations
    o={};a={}
    for S in combinations(range(m+n),m):
        w=['B']*(m+n)
        for i in S:w[i]='A'
        if max(S)<min(i for i in range(m+n) if w[i]=='B'):continue   # first B must precede last A
        s=''.join(w);x=s.count('BA');y=s.count('AB');o[x]=o.get(x,0)+1;a[y]=a.get(y,0)+1
    return o,a
if __name__=='__main__':
    for m,n in((2,3),(4,4),(5,3)):
        o,a=brute(m,n);assert [o.get(k,0) for k in range(1,min(m,n)+1)]==ordinary(m,n) and [a.get(k,0) for k in range(min(m,n)+1)]==natural(m,n),(o,a,natural(m,n))
    print('formulas match brute force')
    for name,f in(('ordinary',ordinary),('natural',natural)):
        bad=[]
        for s in range(4,int(sys.argv[1])+1):
            for m in range(2,s//2+1):
                r,d=real_roots(f(m,s-m))
                if r<d:bad.append((m,s-m,f'{r}/{d}'))
        print(name,'failures',len(bad),'first',bad[:8])
