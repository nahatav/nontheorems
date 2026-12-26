// tbar(n) mod M for n<=N, sum tbar(n) q^n = f3/(f1 f2), f_k = prod (1-q^{kj}).
// M = 2^26 * 3^20 * 5^2 (< 2^63); only additions/subtractions are needed.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u;
static const u M = (1ULL<<26) * 3486784401ULL * 25ULL;
static inline u ad(u a,u b){u c=a+b; return c>=M?c-M:c;}
static inline u sb(u a,u b){return a>=b?a-b:a+M-b;}
int main(int argc,char**argv){
  long N=atol(argv[1]);
  u *P=calloc(N/2+2,8),*A=calloc(N+1,8),*T=calloc(N+1,8);
  long H=N/2; P[0]=1;
  for(long n=1;n<=H;n++){ u s=0;
    for(long k=1;;k++){ long g1=k*(3*k-1)/2, g2=k*(3*k+1)/2; if(g1>n)break;
      if(k&1){ s=ad(s,P[n-g1]); if(g2<=n) s=ad(s,P[n-g2]); }
      else   { s=sb(s,P[n-g1]); if(g2<=n) s=sb(s,P[n-g2]); } }
    P[n]=s; }
  // A = f3 * (1/f2): (1/f2) coefficient at 2i is P[i]; f3 = sum (-1)^k q^{3 g_k}
  for(long k=0;;k++){ long gs[2]={3L*k*(3*k-1)/2,3L*k*(3*k+1)/2}; if(gs[0]>N)break;
    for(int t=0;t<(k?2:1);t++){ long g=gs[t]; if(g>N)continue;
      for(long n=g + ((N-g)&0)*0; n<=N; n++){ long m=n-g; if(m&1) continue;
        A[n]= (k&1)? sb(A[n],P[m/2]) : ad(A[n],P[m/2]); } } }
  // T = A / f1:  T_n = A_n + sum_k (-1)^{k+1} (T_{n-g1}+T_{n-g2})
  for(long n=0;n<=N;n++){ u s=A[n];
    for(long k=1;;k++){ long g1=k*(3*k-1)/2, g2=k*(3*k+1)/2; if(g1>n)break;
      if(k&1){ s=ad(s,T[n-g1]); if(g2<=n) s=ad(s,T[n-g2]); }
      else   { s=sb(s,T[n-g1]); if(g2<=n) s=sb(s,T[n-g2]); } }
    T[n]=s; }
  FILE*f=fopen(argv[2],"wb"); fwrite(T,8,N+1,f); fclose(f);
  for(int i=0;i<=20;i++) printf("%llu ",(unsigned long long)T[i]); printf("\n");
  return 0; }
