"""For each graph: spectrum of sum over edges (I - transposition) on ordered pairs (then triples) of distinct points.
A non-integer eigenvalue there proves Cay(S_n,T) is not integral. Survivors need larger representations."""
import sys,numpy as np
from itertools import permutations
def g6(s):
    n=ord(s[0])-63;b=[(ord(c)-63)>>k&1 for c in s[1:] for k in range(5,-1,-1)];p=0;E=[]
    for j in range(n):
        for i in range(j):
            if b[p]:E.append((i,j))
            p+=1
    return n,E
def mat(n,E,k):
    P=list(permutations(range(n),k));ix={p:i for i,p in enumerate(P)};M=np.zeros((len(P),)*2)
    for a,b in E:
        for p,i in ix.items():
            q=tuple(b if x==a else a if x==b else x for x in p)
            if q!=p:M[i,i]+=1;M[i,ix[q]]-=1
    return M
def integral(n,E,k):e=np.linalg.eigvalsh(mat(n,E,k));return float(abs(e-e.round()).max())
if __name__=='__main__':
    tot=0;sv=[];mn=9
    for s in sys.stdin.read().split():
        n,E=g6(s);tot+=1;d=integral(n,E,2)
        if d<1e-7:
            if True:d=integral(n,E,3)
            if d<1e-7:sv.append(s)
        else:mn=min(mn,d)
    print('tested',tot,'smallest certified deviation',mn,'survivors',sv[:20],len(sv))
