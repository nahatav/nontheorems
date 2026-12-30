// WOWII 422a: i(G) <= alpha(G[V-M]) + 2 floor(e(G[M])/3), M = vertices of maximum degree, n > 3, G connected.
// i = independent domination number. Known: i(G) <= n - Delta, so a graph with bound >= n - Delta is skipped.
// Otherwise: is there an independent dominating set of size <= bound? (Gosper enumeration by size.)
//   nauty-geng -cq n | ./p422
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t M;
static int n; static M A[64], ALL;
static int alphaRec(M S){ if(!S) return 0; int v=__builtin_ctzll(S); M R=S&~(1ull<<v);
  if(!(A[v]&R)) return 1+alphaRec(R);                       // v isolated in S: take it
  return max(alphaRec(R), 1+alphaRec(R&~A[v])); }
static bool hasIndDom(int k){
  for(int s=1;s<=k&&s<=n;s++){ M S=(1ull<<s)-1;
    while(S<=ALL){ bool ind=true; for(M q=S;q;q&=q-1) if(A[__builtin_ctzll(q)]&S){ind=false;break;}
      if(ind){ M dom=S; for(M q=S;q;q&=q-1) dom|=A[__builtin_ctzll(q)]; if(dom==ALL) return true; }
      M c=S&-S, r=S+c; S=(((r^S)>>2)/c)|r; } }
  return false; }
int main(){
  string s; long graphs=0, checked=0, viol=0; map<int,long> slackHist;
  while(getline(cin,s)){ if(s.empty()) continue; n=s[0]-63; ALL=(n==64)?~0ull:((1ull<<n)-1); for(int i=0;i<n;i++) A[i]=0;
    int bit=0,val=0; size_t p=1;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit==0){val=s[p++]-63;bit=6;} bit--; if((val>>bit)&1){A[i]|=1ull<<j;A[j]|=1ull<<i;} }
    if(n<=3) continue; graphs++;
    int D=0; for(int v=0;v<n;v++) D=max(D,__builtin_popcountll(A[v]));
    M Mx=0; for(int v=0;v<n;v++) if(__builtin_popcountll(A[v])==D) Mx|=1ull<<v;
    int eM=0; for(M q=Mx;q;q&=q-1) eM+=__builtin_popcountll(A[__builtin_ctzll(q)]&Mx); eM/=2;
    int B=alphaRec(ALL&~Mx)+2*(eM/3);
    if(B>=n-D) continue;
    checked++;
    if(!hasIndDom(B)){ viol++; printf("422a COUNTEREXAMPLE %s n=%d bound=%d\n",s.c_str(),n,B); fflush(stdout); }
  }
  printf("# graphs=%ld checked=%ld violations=%ld\n",graphs,checked,viol);
}
