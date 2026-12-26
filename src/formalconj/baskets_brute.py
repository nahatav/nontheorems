from functools import lru_cache
from fractions import Fraction as F
def run(n,model):
    @lru_cache(None)
    def W(S,a,b):
        if not S: return max(a,b)
        cs=[c for c in range(1,n+1) if S>>(c-1)&1]
        if model=='A':   # basket random, then coin chosen
            return F(1,2)*max(W(S&~(1<<(c-1)),a+c,b) for c in cs)+F(1,2)*max(W(S&~(1<<(c-1)),a,b+c) for c in cs)
        if model=='B':   # coin chosen, then basket random
            return max(F(1,2)*(W(S&~(1<<(c-1)),a+c,b)+W(S&~(1<<(c-1)),a,b+c)) for c in cs)
    return W((1<<n)-1,0,0)*2**(n-1)
for m in 'AB': print(m,[run(n,m) for n in range(1,9)])
print('OEIS',[1,5,20,65,190,530,1407,3585])
