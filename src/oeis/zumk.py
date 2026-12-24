"""Zumkeller test for the numbers on stdin ("Z k" lines): can the divisors be split into two parts of equal sum?"""
import sys
from sympy import divisors
def zum(k):
    d=divisors(k);s=sum(d)
    if s%2 or s<2*k:return False
    # greedy first, then exact bitset (reduced: k on one side, find subset of the others with sum s/2-k)
    t=s//2-k;g=t
    for x in reversed(d[:-1]):
        if x<=g:g-=x
    if g==0:return True
    if t<4*10**8:
        b=1;m=(1<<(t+1))-1
        for x in d[:-1]:b=(b|b<<x)&m
        return bool(b>>t&1)
    # set-based search with pruning by remaining sum
    cur={t};rem=sum(d[:-1])
    for x in reversed(d[:-1]):
        rem-=x;cur={y for z in cur for y in((z,z-x) if z>=x else(z,)) if 0<=y<=rem}
        if 0 in cur:return True
        if len(cur)>3*10**6:return None
    return False
if __name__=='__main__':
    ks=sorted({int(l.split()[1]) for l in sys.stdin if l.startswith('Z ')});r={}
    assert [k for k in range(1,60) if zum(k)]==[6,12,20,24,28,30,40,42,48,54,56]
    for k in ks:r[k]=zum(k)
    print('terms',len(ks),'first',ks[:8],'last',ks[-1:]);print('not Zumkeller:',[k for k in ks if r[k] is False][:50]);print('undecided:',[k for k in ks if r[k] is None][:20])
