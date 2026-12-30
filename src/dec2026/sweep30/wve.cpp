// arXiv 2612.08962 Conj 5.5 / 5.6: no connected well-ve-covered graph with delta>=2 and girth 8 (resp. delta>=3, girth 7).
// v ve-dominates every edge with an end in N[v]. Well-ve-covered: all minimal independent ve-dominating sets have equal size.
// Argument: target girth g. Prints graphs of girth exactly g that are well-ve-covered.
#include "g6.h"
static int n,m; static u64 dom[32], ALL; static int mn,mx;
static void rec(int v,u32 S,u32 forb,u64 cov){ if(mx-mn>0)return;
  if(cov==ALL){ // check minimality
    for(u32 T=S;T;T&=T-1){int x=__builtin_ctz(T); u64 c=0; for(u32 W=S&~(1u<<x);W;W&=W-1)c|=dom[__builtin_ctz(W)]; if(c==ALL)return;}
    int k=__builtin_popcount(S); mn=min(mn,k); mx=max(mx,k); return;}
  if(v==n)return;
  if(!(forb>>v&1)) rec(v+1,S|1u<<v,forb|A[v],cov|dom[v]);
  rec(v+1,S,forb,cov);}
static int girth(){ int g=99; for(int s=0;s<n;s++){ int d[32],p[32],q[32],h=0,t=0; for(int i=0;i<n;i++)d[i]=-1; d[s]=0;p[s]=-1;q[t++]=s;
  while(h<t){int u=q[h++]; for(u32 T=A[u];T;T&=T-1){int w=__builtin_ctz(T); if(d[w]<0){d[w]=d[u]+1;p[w]=u;q[t++]=w;} else if(w!=p[u]) g=min(g,d[u]+d[w]+1);}}} return g;}
int main(int argc,char**argv){ int G=atoi(argv[1]); string s; long cnt=0,tg=0,hits=0;
 while(getline(cin,s)){ if(!readg6(s))continue; n=N; cnt++; if(girth()!=G)continue; tg++;
  int eid[32][32]; m=0; for(int i=0;i<n;i++)for(u32 T=A[i]&~((2u<<i)-1);T;T&=T-1){int j=__builtin_ctz(T); eid[i][j]=eid[j][i]=m++;}
  if(m>64)continue; ALL=(m==64)?~0ull:((1ull<<m)-1);
  for(int v=0;v<n;v++){ u64 c=0; u32 C=A[v]|1u<<v; for(u32 T=C;T;T&=T-1){int u=__builtin_ctz(T); for(u32 W=A[u];W;W&=W-1)c|=1ull<<eid[u][__builtin_ctz(W)];} dom[v]=c;}
  mn=99;mx=-1; rec(0,0,0,0); if(mx>=0&&mn==mx){hits++; printf("WELL-VE-COVERED %s n=%d girth=%d size=%d\n",s.c_str(),n,G,mn); fflush(stdout);} }
 printf("graphs %ld girth-%d %ld well-ve-covered %ld\n",cnt,G,tg,hits);}
