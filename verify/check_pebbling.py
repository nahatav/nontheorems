"""Independent check of src/pebbling/target.cpp: pi(G,D) straight from the definition (forward play on every configuration of a given size).
usage: check_pebbling.py BINARY   or   check_pebbling.py show GRAPH6 d0 d1 ..."""
import random,subprocess,sys
from functools import lru_cache
def edges(g):
    n=ord(g[0])-63;b=[(ord(x)-63)>>(5-i)&1 for x in g[1:] for i in range(6)];k=0;A=[[] for _ in range(n)]
    for j in range(1,n):
        for i in range(j):
            if b[k]:A[i].append(j);A[j].append(i)
            k+=1
    return n,A
def g6(n,A):
    b=[int(i in A[j]) for j in range(1,n) for i in range(j)];b+=[0]*(-len(b)%6)
    return chr(63+n)+''.join(chr(63+int(''.join(map(str,b[i:i+6])),2)) for i in range(0,len(b),6))
def pebbling(n,A,D):
    memo={}
    def solve(c):
        if all(x>=y for x,y in zip(c,D)):return True
        if c in memo:return memo[c]
        memo[c]=False
        for u in range(n):
            if c[u]>1:
                for v in A[u]:
                    l=list(c);l[u]-=2;l[v]+=1
                    if solve(tuple(l)):memo[c]=True;return True
        return False
    def comps(k,m):
        if m==1:yield (k,);return
        for i in range(k+1):
            for r in comps(k-i,m-1):yield (i,)+r
    k=0;w=None
    while True:
        bad=next((c for c in comps(k,n) if not solve(c)),None)
        if bad is None:return k,w     # unsolvable sets are closed downwards, so the first solvable level is pi
        w=bad;k+=1
if __name__=="__main__":
    if sys.argv[1]=="show":
        n,A=edges(sys.argv[2]);D=tuple(map(int,sys.argv[3:]));print("pi(G,D) =",*pebbling(n,A,D));sys.exit()
    random.seed(4);bad=0
    for _ in range(150):
        n=random.randint(3,5);A=[[] for _ in range(n)]
        for v in range(1,n):u=random.randrange(v);A[u].append(v);A[v].append(u)
        for _ in range(random.randint(0,4)):
            u,v=random.sample(range(n),2)
            if v not in A[u]:A[u].append(v);A[v].append(u)
        D=[0]*n
        for _ in range(random.randint(1,3 if max(map(len,A))>2 else 2)):D[random.randrange(n)]+=1
        p,_=pebbling(n,A,tuple(D));q=int(subprocess.run([sys.argv[1],"one",g6(n,A)]+list(map(str,D)),capture_output=True,text=True).stdout.split()[0]);bad+=p!=q
    print("150 random cases, disagreements",bad)
