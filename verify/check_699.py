"""Independent check of Erdos 699 data with actual binomials: prints strict exceptions up to N."""
import sys; from math import comb,gcd
N=int(sys.argv[1]);
for n in range(4,N+1):
    c=[comb(n,k) for k in range(n//2+1)]
    for i in range(1,n//2):
        for j in range(i+1,n//2+1):
            g=gcd(c[i],c[j])
            for p in range(2,i+1):
                if all(p%q for q in range(2,p)):
                    while g%p==0:g//=p
            if g==1:
                pr=i>1 and all(i%q for q in range(2,i))
                print('EXC' if pr and gcd(c[i],c[j])%i==0 else 'HIT699',f'n={n} i={i} j={j}')
