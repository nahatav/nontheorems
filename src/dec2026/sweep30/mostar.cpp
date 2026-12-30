// arXiv 2612.45132 Conj 1.1: S_{n/3,2n/3} (K_{n/3} joined to an independent set of 2n/3) maximises the Mostar index
// Mo(G)=sum_{uv in E} |n_u(v)-n_v(u)| over connected graphs of order n. Prints the maximum and every maximiser.
#include "g6.h"
int main(){ string s; long cnt=0; int best=-1; vector<string> arg;
 while(getline(cin,s)){ if(!readg6(s))continue; int n=N; cnt++; int d[32][32];
  for(int a=0;a<n;a++){ for(int i=0;i<n;i++)d[a][i]=99; d[a][a]=0; u32 fr=1u<<a,seen=fr; int k=0; while(fr){k++; u32 nx=0; for(u32 T=fr;T;T&=T-1)nx|=A[__builtin_ctz(T)]; nx&=~seen; for(u32 T=nx;T;T&=T-1)d[a][__builtin_ctz(T)]=k; seen|=nx; fr=nx;} }
  int mo=0; for(int u=0;u<n;u++)for(u32 T=A[u]&~((2u<<u)-1);T;T&=T-1){int v=__builtin_ctz(T); int nu=0,nv=0; for(int w=0;w<n;w++){ if(d[u][w]<d[v][w])nu++; else if(d[v][w]<d[u][w])nv++;} mo+=abs(nu-nv);}
  if(mo>best){best=mo;arg.clear();} if(mo==best&&arg.size()<20)arg.push_back(s); }
 printf("graphs %ld max Mostar %d maximisers(first 20):",cnt,best); for(auto&x:arg)printf(" %s",x.c_str()); printf("\n");}
