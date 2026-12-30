// arXiv 2612.27709 Question 8.7: is there a regular graph with no bisection (parts differ by <=1) in which every
// vertex v has at least floor((d(v)-1)/2) neighbours in the other class?  Prints every regular graph with none.
#include "g6.h"
int main(){ string s; long cnt=0,hits=0;
 while(getline(cin,s)){ if(!readg6(s))continue; int n=N; cnt++; int d=__builtin_popcount(A[0]); int k=(d-1)/2; u32 full=(1u<<n)-1; bool ok=false;
  int sizes[2]={n/2,(n+1)/2};
  for(int z=0;z<(n%2?2:1)&&!ok;z++){ int a=sizes[z]; // enumerate subsets of size a by Gosper
   u32 S=(1u<<a)-1; while(S<=full){ bool good=true; for(int v=0;v<n&&good;v++){ u32 other=(S>>v&1)?(~S&full):S; if(__builtin_popcount(A[v]&other)<k)good=false;}
     if(good){ok=true;break;} if(n%2==0 && (S>>(n-1)&1)) break; // wlog vertex n-1 outside A for even n? (symmetry: complement) -> stop when top bit set
     u32 c=S&-S,r=S+c; S=(((r^S)>>2)/c)|r; if(S==0)break;} }
  if(!ok){hits++; printf("NOBISECTION %s d=%d n=%d\n",s.c_str(),d,n); fflush(stdout);} }
 printf("graphs %ld without %ld\n",cnt,hits);}
