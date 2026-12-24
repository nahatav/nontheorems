// stern.cpp N : Hankel determinants det(s(i+j+c))_{0<=i,j<n}, s = Stern's diatomic sequence, c = 0,1,2,... nonzero?
// mod p, det_n != 0 exactly when the linear complexity of the first 2n terms (from index c) is n. Berlekamp-Massey, two primes. A zero mod both is a candidate.
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long u64;typedef unsigned u32;
static u64 pw(u64 a,u64 e,u64 p){u64 r=1;for(;e;e>>=1,a=a*a%p)if(e&1)r=r*a%p;return r;}
// usage: stern N shift shift ...   |  stern N g1  (Conj 5.3: series x*G1, G1 = prod_k (1 - x^(2^(k+1)) - 2x^(3*2^k)))
int main(int c,char**a){int N=atoi(a[1]),T=2*N,X=T+5000;vector<long long> s(X);s[1]=1;for(int i=2;i<X;i++)s[i]=i&1?s[i/2]+s[i/2+1]:s[i/2];
  bool g=string(a[2])=="g1";if(g){vector<long long> h(X);h[0]=1;for(long long k=1;2*k<X;k*=2)for(int i=X-1;i>=0;i--){if(i>=2*k)h[i]-=h[i-2*k];if(i>=3*k)h[i]-=2*h[i-3*k];}s[0]=0;for(int i=1;i<X;i++)s[i]=h[i-1];for(int i=0;i<10;i++)printf("%lld ",s[i]);puts("= x*G1");}
  for(int q=2;q<c;q++){int sh=g?0:atoi(a[q]);if(sh>4900)return 1;vector<char> z(N+1,1);for(u64 p:{2147483647ull,2147483629ull}){vector<u64> S(X);for(int i=0;i<X;i++)S[i]=((s[i]%(long long)p)+p)%p;vector<u64> C(T+2),B(T+2),D;C[0]=B[0]=1;int L=0,m=1;u64 b=1;vector<char> ok(N+1,0);
      for(int n=0;n<T;n++){u64 d=0;unsigned __int128 acc=0;for(int i=0;i<=L;i++)acc+=C[i]*S[sh+n-i];d=acc%p;
        if(!d)m++;else{u64 f=p-d*pw(b,p-2,p)%p;if(2*L<=n){D=C;for(int i=0;i+m<=T&&i<=L+1;i++)C[i+m]=(C[i+m]+f*B[i])%p;L=n+1-L;B=D;b=d;m=1;}else{for(int i=0;i+m<=L;i++)C[i+m]=(C[i+m]+f*B[i])%p;m++;}}
        if(n&1&&L==(n+1)/2)ok[L]=1;}
      for(int i=1;i<=N;i++)if(ok[i])z[i]=0;}
    printf("shift %d, n<=%d: zero (mod both primes) at n =",sh,N);int k=0;for(int i=1;i<=N;i++)if(z[i]&&k++<15)printf(" %d",i);printf("  [%d in all]\n",k);fflush(stdout);}}
