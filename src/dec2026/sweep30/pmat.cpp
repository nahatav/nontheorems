// arXiv 2612.43547 Conj 1.2: a 3-connected cubic graph on 2n vertices has pm(G) <= L_n + 2 (Lucas), equality iff
// G = prism CL_n (n even) or Moebius ladder ML_n (n odd). Prints violations and all equality graphs.
#include "g6.h"
static long pmcount(u32 S){ if(!S)return 1; int v=__builtin_ctz(S); long t=0; for(u32 T=A[v]&S;T;T&=T-1){int u=__builtin_ctz(T); t+=pmcount(S&~(1u<<v)&~(1u<<u));} return t;}
static bool threeconn(int n){ u32 F=(1u<<n)-1; for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){ u32 S=F&~(1u<<a)&~(1u<<b); if(ncomp(A,S)>1)return false;} return true;}
int main(){ string s; long cnt=0,c3=0,eq=0,bad=0; while(getline(cin,s)){ if(!readg6(s))continue; int n=N; cnt++; if(!threeconn(n))continue; c3++;
  long p=pmcount((1u<<n)-1); int h=n/2; long L0=2,L1=1; for(int i=1;i<h;i++){long t=L0+L1;L0=L1;L1=t;} long Ln=(h==0)?2:L1; // L_1=1,L_2=3
  if(p>Ln+2){bad++; printf("VIOLATION %s 2n=%d pm=%ld L_n+2=%ld\n",s.c_str(),n,p,Ln+2); fflush(stdout);} else if(p==Ln+2){eq++; printf("equality %s pm=%ld\n",s.c_str(),p);} }
 printf("cubic graphs %ld 3-connected %ld equality %ld violations %ld\n",cnt,c3,eq,bad);}
