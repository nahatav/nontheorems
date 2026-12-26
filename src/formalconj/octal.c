// Grundy values of the octal game .404 (OEIS A394752): from a heap of n, remove 1 or 3 tokens and
// split the rest into two nonempty heaps. Prints P-positions, the value histogram, and tests
// ultimate periodicity (Guy-Smith: G(n+p)=G(n) for e<=n<2e+p+3 implies periodic for ever).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
int main(int argc,char**argv){ long N=atol(argv[1]); uint16_t *G=calloc(N+1,2); static long hist[65536]; int mx=0;
  for(long n=0;n<=N;n++){ uint64_t r[1024]; memset(r,0,8*((mx>>6)+3));
    for(int t=1;t<=3;t+=2){ long m=n-t; if(m<2) continue;
      for(long a=1;a<=m/2;a++){ unsigned v=G[a]^G[m-a]; r[v>>6]|=1ULL<<(v&63);} }
    int g=0; while(r[g>>6]>>(g&63)&1) g++; G[n]=g; hist[g]++; if(g>mx)mx=g;
    if(g==0) printf("P-position %ld\n",n);
    if((n&((1<<16)-1))==0 && n){ printf("n=%ld max=%d\n",n,mx); fflush(stdout);} if(mx>60000){printf("values too large\n");return 1;} }
  printf("N=%ld max value %d\n",N,mx); for(int v=0;v<=mx && v<64;v++) if(hist[v]) printf("  value %d: %ld (last at ",v,hist[v]), ({ long l=0; for(long n=N;n>=0;n--) if(G[n]==v){l=n;break;} printf("%ld)\n",l); });
  // periodicity: smallest p (<= N/3) with some e such that G(n+p)=G(n) for e <= n <= N-p and 2e+p+3 <= N-p.
  for(long p=1;p<=N/3;p++){ long e=N-p; while(e>0 && G[e-1]==G[e-1+p]) e--; if(2*e+p+3 <= N-p){ printf("PERIODIC: period %ld preperiod %ld (proved by N=%ld)\n",p,e,N); return 0; } }
  printf("no ultimate period found with p <= N/3 provable within N\n"); }
