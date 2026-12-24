"""arXiv 2612.29742: average over all labellings of det(xI - iB), B the skew adjacency matrix of the acyclic orientation (smaller -> larger label).
Checks P = sum_C prod(-2 t_|C|) mu(G-C), t = |tanh coefficients| 1/3, 2/15, 17/315, 62/2835, against direct averaging (exact)."""
import itertools as I,random,sys
from fractions import Fraction as F
from functools import lru_cache
T={4:F(1,3),6:F(2,15),8:F(17,315),10:F(62,2835),12:F(1382,155925)}
def ham(E,S):                         # undirected Hamiltonian cycles of G[S]
    S=sorted(S);r=0
    for p in I.permutations(S[1:]):
        if p[0]<p[-1] and all(b in E[a] for a,b in zip((S[0],)+p,p+(S[0],))):r+=1
    return r
def coeffs(E,n):                      # c_k with P = sum (-1)^k c_k x^(n-2k)
    H={}
    @lru_cache(None)
    def w(S):                         # signed count of covers of S by edges (-1) and even cycles (-2t)
        if not S:return F(1)
        v=min(S);R=S-{v};r=sum((-w(R-{u}) for u in E[v]&R),F(0))
        for k in range(4,len(S)+1,2):
            for Q in I.combinations(sorted(R),k-1):
                C=frozenset(Q)|{v}
                if C not in H:H[C]=ham(E,C)
                if H[C]:r-=2*T[k]*H[C]*w(S-C)
        return r
    return [(-1)**k*sum(w(frozenset(S)) for S in I.combinations(range(n),2*k)) for k in range(n//2+1)]
def pf(M):                            # Pfaffian, integers
    if not M:return 1
    return sum((-1)**(j-1)*M[0][j]*pf([[M[a][b] for b in range(len(M)) if b not in(0,j)] for a in range(len(M)) if a not in(0,j)]) for j in range(1,len(M)) if M[0][j])
def direct(E,n):                      # det(xI-iB) = sum (-1)^k x^(n-2k) sum_S Pf(B_S)^2
    r=[0]*(n//2+1);N=0
    for p in I.permutations(range(n)):
        N+=1;B=[[0 if j not in E[i] else (1 if p[i]<p[j] else -1) for j in range(n)] for i in range(n)]
        for k in range(n//2+1):r[k]+=sum(pf([[B[a][b] for b in S] for a in S])**2 for S in I.combinations(range(n),2*k))
    return [F(x,N) for x in r]
if __name__=='__main__':
    random.seed(3)
    for t in range(14):
        n=random.choice((4,5,6,6));E=[set() for _ in range(n)]
        for a,b in I.combinations(range(n),2):
            if random.random()<random.choice((.5,.8,1)):E[a].add(b);E[b].add(a)
        a,b=coeffs(E,n),direct(E,n);assert a==b,(E,a,b)
    print('formula = direct average on 14 graphs; last',[str(x) for x in a])
