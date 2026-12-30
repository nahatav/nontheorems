// Ban-Linial / Esperet-Mazzuoccolo-Tarsi (arXiv 2612.24444 Conj 1.6): every cubic graph has a 2-quasi-bisection:
// partition (A,B), ||A|-|B||<=2, every vertex has at most one neighbour of its own colour. Prints cubic graphs with none.
#include "g6.h"
static int col[32], cntc[2], n, lim;
static bool rec(int v){ if(v==n) return abs(cntc[0]-cntc[1])<=2;
  for(int c=0;c<2;c++){ if(v==0&&c==1)break; if(cntc[c]+1>lim)continue; int like=0; bool ok=true;
    for(u32 T=A[v]&((1u<<v)-1);T;T&=T-1){int u=__builtin_ctz(T); if(col[u]==c){like++; // u gets another like neighbour
        int lu=0; for(u32 W=A[u]&((1u<<v)-1);W;W&=W-1) if(col[__builtin_ctz(W)]==c) lu++; if(lu>=1){ok=false;break;}}}
    if(!ok||like>1)continue; col[v]=c; cntc[c]++; if(rec(v+1))return true; cntc[c]--; }
  return false;}
int main(){ string s; long cnt=0,bad=0; while(getline(cin,s)){ if(!readg6(s))continue; n=N; cnt++; lim=n/2+1; cntc[0]=cntc[1]=0;
  if(!rec(0)){bad++; printf("NO-2-QUASI-BISECTION %s n=%d\n",s.c_str(),n); fflush(stdout);} }
 printf("graphs %ld without %ld\n",cnt,bad);}
