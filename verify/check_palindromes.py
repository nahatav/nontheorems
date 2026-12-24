"""arXiv 2108.02729 Conj. 5.6: exact maximum number of nonempty scattered palindromic subwords over ALL words of length n (canonical letter order), with the letter counts attaining it."""
import sys
from functools import lru_cache
@lru_cache(None)
def G(w):                             # including the empty word
    r=1
    for c in set(w):
        i,j=w.index(c),w.rindex(c);r+=1+(G(w[i+1:j]) if i<j else 0)
    return r
def brute(w):
    S={''}
    for c in w:S|={x+c for x in S}
    return sum(x==x[::-1] for x in S)
def words(n):
    def rec(p,k):
        if len(p)==n:yield p;return
        for c in range(k+1):yield from rec(p+chr(97+c),max(k,c+1))
    return rec('',0)
for n in range(1,int(sys.argv[1])+1):
    best=0;Q=set()
    for w in words(n):
        if n<=6:assert G(w)==brute(w)
        v=G(w)-1
        if v>best:best=v;Q=set()
        if v==best:Q.add(len(set(w)))
    c=3*2**((n+1)//2-1)-2 if n%2 else 2**(n//2+1)-2
    print('n',n,'max',best,'conjectured',c,'letters',sorted(Q),'OK' if best==c else 'DIFFERENT')
