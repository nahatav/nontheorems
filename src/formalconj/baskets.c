// OEIS A391791 (Jehn): n coins of values 1..n; each turn a basket is chosen at random, then the player
// puts one remaining coin into it; at the end the player takes the better basket.
// W(S,d): expected final |A-B| with remaining coin set S and current difference d >= 0.
// W(S,d) = 1/2 max_c W(S\c,d+c) + 1/2 max_c W(S\c,|d-c|), stored for 0 <= d <= T - sum(S) (all reachable d).
// Stored exactly as W2(S,d) = 2^|S| W(S,d) (uint32 suffices for n <= 24 below the top layer).
// a(n) = 2^(n-2) T + max_c W2(full\c, c)/2, T = n(n+1)/2. Conjecture: c = floor((n+3)/2) is optimal for n > 9.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static uint64_t C[33][33];
static int n;
static uint64_t rnk(uint32_t s){ uint64_t r=0; int i=0; for(int p=0;p<n;p++) if(s>>p&1){ i++; r+=C[p][i]; } return r; }
static int ssum(uint32_t s){ int t=0; for(int p=0;p<n;p++) if(s>>p&1) t+=p+1; return t; }
int main(int argc,char**argv){ n=atoi(argv[1]);
  for(int i=0;i<33;i++){C[i][0]=1; for(int j=1;j<=i;j++) C[i][j]=C[i-1][j-1]+(j<=i-1?C[i-1][j]:0);}
  int T=n*(n+1)/2;
  // layer 0: S = empty, sum 0, one entry d=0 -> 0
  uint64_t *poff=malloc(sizeof(uint64_t)*2); poff[0]=0; uint32_t *prev=malloc(4*(T+1)); for(int d=0;d<=T;d++) prev[d]=d;
  for(int k=1;k<=n-2;k++){
    uint64_t cnt=C[n][k]; uint64_t *off=malloc(sizeof(uint64_t)*(cnt+1)); uint64_t tot=0, idx=0;
    for(uint32_t s=(1u<<k)-1; s < (1u<<n); ){ off[idx++]=tot; tot+=T-ssum(s)+1; uint32_t c=s&-s, r=s+c; s=(((r^s)>>2)/c)|r; }
    off[cnt]=tot; uint32_t *cur=malloc(4*tot); if(!cur){fprintf(stderr,"oom k=%d\n",k);return 1;}
    idx=0;
    for(uint32_t s=(1u<<k)-1; s < (1u<<n); ){
      int sm=ssum(s), R=T-sm; uint32_t *w=cur+off[idx];
      uint32_t best1[R+1], best2[R+1];
      for(int d=0;d<=R;d++){best1[d]=0;best2[d]=0;}
      for(int p=0;p<n;p++) if(s>>p&1){ int c=p+1; uint32_t s2=s&~(1u<<p); uint32_t *L=prev+poff[rnk(s2)];
        for(int d=0;d<=R;d++){ uint32_t v=L[d+c]; if(v>best1[d]) best1[d]=v;
          int f=d>c?d-c:c-d; uint32_t u=L[f]; if(u>best2[d]) best2[d]=u; } }
      for(int d=0;d<=R;d++) w[d]=best1[d]+best2[d];
      idx++; uint32_t c=s&-s, r=s+c; s=(((r^s)>>2)/c)|r; }
    free(prev); free(poff); prev=cur; poff=off;
    fprintf(stderr,"layer %d done (%llu entries)\n",k,(unsigned long long)tot); }
  // top: layer n-1 is not stored (it could overflow uint32); for each first coin c,
  // V_c = W2(full\c, c) = max_c' W2(full\{c,c'}, c+c') + max_c' W2(full\{c,c'}, |c-c'|), in uint64.
  uint32_t full=(1u<<n)-1; uint64_t best=0; uint64_t V[33];
  for(int c=1;c<=n;c++){ uint32_t s1=full&~(1u<<(c-1)); uint64_t b1=0,b2=0;
    for(int p=0;p<n;p++) if(s1>>p&1){ int c2=p+1; uint32_t *L=prev+poff[rnk(s1&~(1u<<p))];
      if(L[c+c2]>b1) b1=L[c+c2]; int f=c>c2?c-c2:c2-c; if(L[f]>b2) b2=L[f]; }
    V[c]=b1+b2; if(V[c]>best) best=V[c]; }
  // a(n) = 2^(n-2) T + best/2  (n>=2)
  long double an = (long double)T*(1ULL<<(n-1))/2 + (long double)best/2;
  int conj=(n+3)/2; printf("n=%d a(n)=%.1Lf  optimal first coins:",n,an);
  for(int c=1;c<=n;c++) if(V[c]==best) printf(" %d",c);
  printf("  | conjectured %d %s  (loss of conj vs best = %llu / 2^%d)\n",conj, V[conj]==best?"OK":"FAILS", (unsigned long long)(best-V[conj]), n);
}
