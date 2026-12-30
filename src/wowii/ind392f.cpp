// Independent check: WOWII 392f has no counterexample on n+1 vertices with a pendant vertex, from all connected
// graphs H on n vertices (graph6 on stdin). Written separately from wow14/cmcore.
// 392f (formal-conjectures reading): gamma_2(G) <= mu(G) + mu(G[N(A2)]) + |X|, A2 = {deg = 2}, N(S) = open
// neighbourhood union, X = {v : |N(v) cap N(A_delta)| = 1}, A_delta = vertices of minimum degree.
// G = H + leaf l at s. gamma_2(G) <= gamma_2(H) + 1 and RHS(G) >= mu(H) + 1 (l is in X), so only H with
// gamma_2(H) > mu(H) can give a violation; for those, all attachments s are evaluated exactly.
//   ./ind392f < graphs.g6
#include <bits/stdc++.h>
using namespace std;
typedef uint32_t M;
// maximum matching by edge branching: take the lowest vertex v with a neighbour in S; either v unmatched or matched
// to some neighbour u (different recursion order from muRec in the other programs)
static int matchRec(M S, const M* A){
  while(S){ int v=__builtin_ctz(S); if(A[v]&S&~(1u<<v)) break; S&=S-1; }
  if(!S) return 0; int v=__builtin_ctz(S); M R=S&~(1u<<v);
  int best=matchRec(R,A);
  for(M q=A[v]&R;q;q&=q-1){ int u=__builtin_ctz(q); int r=1+matchRec(R&~(1u<<u),A); if(r>best) best=r; }
  return best; }
// smallest 2-dominating set size, by sizes 0..N with Gosper enumeration; cap: stop and return cap+1 if none <= cap
static int gamma2(int N, const M* A, int cap){
  M ALL=(1u<<N)-1;
  for(int s=1;s<=min(cap,N);s++){ M S=(1u<<s)-1;
    while(S<=ALL){ bool ok=true; for(M q=ALL&~S;q;q&=q-1){ if(__builtin_popcount(A[__builtin_ctz(q)]&S)<2){ok=false;break;} }
      if(ok) return s; M c=S&-S, r=S+c; S=(((r^S)>>2)/c)|r; } }
  return cap+1; }
static string g6(int N,const M* G){ string s; s+=(char)(N+63); int v=0,k=0; for(int j=1;j<N;j++) for(int i=0;i<j;i++){ v=(v<<1)|((G[i]>>j)&1); if(++k==6){s+=(char)(v+63);v=0;k=0;} } if(k){v<<=6-k;s+=(char)(v+63);} return s; }
int main(){
  bool dump=getenv("DUMP")!=nullptr; string s; long graphs=0, cand=0, evals=0, viol=0; int minslack=99;
  while(getline(cin,s)){ if(s.empty()) continue; int n=s[0]-63; M H[32]={0}; int bit=0,val=0; size_t p=1;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit==0){val=s[p++]-63;bit=6;} bit--; if((val>>bit)&1){H[i]|=1u<<j;H[j]|=1u<<i;} }
    graphs++;
    int muH=matchRec((1u<<n)-1,H);
    if(gamma2(n,H,muH)<=muH) continue;            // gamma_2(H) <= mu(H): no violation possible
    cand++;
    for(int sv=0;sv<n;sv++){
      int N=n+1; M G[32]; for(int i=0;i<n;i++) G[i]=H[i]; G[n]=1u<<sv; G[sv]|=1u<<n;
      int deg[32], dmin=99; for(int v=0;v<N;v++){ deg[v]=__builtin_popcount(G[v]); dmin=min(dmin,deg[v]); }
      M Ad=0, A2=0; for(int v=0;v<N;v++){ if(deg[v]==dmin) Ad|=1u<<v; if(deg[v]==2) A2|=1u<<v; }
      M NAd=0, NA2=0; for(int v=0;v<N;v++){ if(G[v]&Ad) NAd|=1u<<v; if(G[v]&A2) NA2|=1u<<v; }   // v has a neighbour in Ad
      int X=0; for(int v=0;v<N;v++) if(__builtin_popcount(G[v]&NAd)==1) X++;
      int rhs=matchRec((1u<<N)-1,G)+matchRec(NA2,G)+X;
      int g=gamma2(N,G,rhs); evals++;
      int slack=rhs-g; if(slack<minslack) minslack=slack;   // slack is exact when g <= rhs; g = rhs+1 means violation
      if(dump) printf("%s %d\n",g6(N,G).c_str(),slack);
      if(g>rhs){ viol++; printf("392f VIOLATION %s n=%d rhs=%d\n",g6(N,G).c_str(),N,rhs); fflush(stdout); }
    }
  }
  printf("# graphs=%ld candidates=%ld evaluations=%ld violations=%ld minslack=%d\n",graphs,cand,evals,viol,minslack);
}
