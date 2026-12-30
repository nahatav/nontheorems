// Kriesell (Conj A) and Katona-Varga generalized Kriesell (Conj B), arXiv 2612.38255:
// every minimally t-tough graph has min degree ceil(2t) (A: t=1 -> a vertex of degree 2).
// toughness t(G)=min |S|/c(G-S) over S with c(G-S)>=2 (complete graphs skipped).
// Minimally t-tough: t(G)=t and t(G-e)<t for every edge e. Prints graphs with delta != ceil(2t) that are minimal.
#include "g6.h"
// returns toughness as (p,q) with p/q minimal, q=components; p<0 if no disconnecting set
static pair<int,int> tough(const u32*B,int n, int bp=-1,int bq=1){ // optional early exit: stop if found < bp/bq
  u32 full=(n==32)?~0u:((1u<<n)-1); int P=n,Q=1; bool any=false;
  for(u32 S=0;S<full;S++){ int s=__builtin_popcount(S); if(s>=n-1)continue; if(any && s*Q>=P*(n-s)) continue; // c<=n-s
    int c=ncomp(B,full&~S); if(c<2)continue; if(!any||s*Q<P*c){P=s;Q=c;any=true; if(bp>=0 && (long)P*bq<(long)bp*Q) return {P,Q};} }
  if(!any)return {-1,1}; int g=__gcd(P,Q); return {P/g,Q/g};}
int main(){ string s; long cnt=0,cand=0,hits=0;
 while(getline(cin,s)){ if(!readg6(s))continue; int n=N; cnt++; int m=0,dl=99; for(int i=0;i<n;i++){int d=__builtin_popcount(A[i]);m+=d;dl=min(dl,d);} m/=2;
  if(m==n*(n-1)/2)continue; auto [p,q]=tough(A,n); if(p<0)continue; int c2=(2*p+q-1)/q; if(dl==c2)continue; // ceil(2p/q)
  cand++; bool minimal=true; u32 B[32]; memcpy(B,A,sizeof B);
  for(int i=0;i<n&&minimal;i++)for(u32 T=A[i]&~((2u<<i)-1);T&&minimal;T&=T-1){int j=__builtin_ctz(T); B[i]^=1u<<j;B[j]^=1u<<i;
     auto r=tough(B,n,p,q); bool lower = r.first>=0 && (long)r.first*q<(long)p*r.second; if(r.first<0) lower=false; // removing an edge can't make G-e complete
     // if G-e has no disconnecting set it is complete: impossible since G not complete
     if(!lower)minimal=false; B[i]^=1u<<j;B[j]^=1u<<i;}
  if(minimal){hits++; printf("COUNTEREXAMPLE %s t=%d/%d delta=%d ceil2t=%d%s\n",s.c_str(),p,q,dl,c2,(p==q?" [Kriesell A: t=1]":""));fflush(stdout);} }
 printf("graphs %ld candidates %ld minimal-with-wrong-delta %ld\n",cnt,cand,hits);}
