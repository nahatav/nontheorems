#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64; typedef unsigned u32;
static int N; static u32 A[32];
static bool readg6(string&s){ if(s.empty())return false; if(s[0]=='>')return false; N=s[0]-63; for(int i=0;i<N;i++)A[i]=0; int k=0;
 for(int j=1;j<N;j++)for(int i=0;i<j;i++,k++) if((s[1+k/6]-63)>>(5-k%6)&1){A[i]|=1u<<j;A[j]|=1u<<i;} return true;}
static int ncomp(const u32*B,u32 S){ int c=0; while(S){u32 seen=S&-S,fr=seen; while(fr){u32 nx=0; for(u32 T=fr;T;T&=T-1)nx|=B[__builtin_ctz(T)]; nx&=S&~seen; seen|=nx; fr=nx;} S&=~seen; c++;} return c;}
