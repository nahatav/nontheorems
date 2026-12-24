"""Exact check of small counterexamples to n_(-1,0)(G) <= (n-1)/2 and n-(G)+n-(co-G) <= 3(n-1)/2.  usage: check_inertia_small.py GRAPH6 ...
Method 1: signature by exact rational congruence (Sylvester).  Method 2: characteristic polynomial over Z, factored by sympy, real-root counting."""
import sys
from fractions import Fraction as Fr
import sympy as sp
def read(g):
    n=ord(g[0])-63;b=[(ord(c)-63)>>(5-i)&1 for c in g[1:] for i in range(6)];A=[[0]*n for _ in range(n)];k=0
    for j in range(1,n):
        for i in range(j):A[i][j]=A[j][i]=b[k];k+=1
    return n,A
def inertia(M):
    M=[[Fr(x) for x in r] for r in M];p=m=z=0
    while M:
        n=len(M);d=next((i for i in range(n) if M[i][i]),None)
        if d is None:
            e=next(((i,j) for i in range(n) for j in range(i) if M[i][j]),None)
            if e is None:z+=n;break
            i,j=e
            for k in range(n):M[i][k]+=M[j][k]      # row_i += row_j, then the same for columns
            for k in range(n):M[k][i]+=M[k][j]
            continue
        a=M[d][d];p+=a>0;m+=a<0
        M=[[M[i][j]-M[i][d]*M[d][j]/a for j in range(n) if j!=d] for i in range(n) if i!=d]
    return p,z,m
def count(A):                                        # eigenvalues strictly between -1 and 0
    n=len(A);_,_,neg=inertia(A);_,z,m=inertia([[A[i][j]+(i==j) for j in range(n)] for i in range(n)]);return neg-z-m
if __name__=="__main__":
    x=sp.symbols('x')
    for g in sys.argv[1:]:
        n,A=read(g);C=[[int(i!=j)-A[i][j] for j in range(n)] for i in range(n)];a=count(A);s=inertia(A)[2]+inertia(C)[2]
        f=sp.factor_list(sp.Matrix(A).charpoly(x).as_expr());k=0
        for h,e in f[1]:
            P=sp.Poly(h,x);k+=e*(P.count_roots(-1,0)-int(P.eval(-1)==0)-int(P.eval(0)==0))
        edges=[(i,j) for i in range(n) for j in range(i+1,n) if A[i][j]]
        print(f"{g} n={n} edges={len(edges)}\n  in (-1,0): {a} by congruence, {k} by root counting; bound {(n-1)/2}; violated {2*a>n-1}\n  n-(G)+n-(co-G) = {s}; bound {1.5*(n-1)}; violated {2*s>3*(n-1)}\n  charpoly {sp.factor(sp.Matrix(A).charpoly(x).as_expr())}\n  {edges}")
