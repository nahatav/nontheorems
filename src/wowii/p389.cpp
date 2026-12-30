// WOWII 389a: gamma_2(G) <= |M| (d_q + |A_2|) - 1, M = vertices of the most frequent degree (|M| = largest
// multiplicity in the degree sequence), d_q = q-th smallest degree (1-indexed), A_2 = {v : deg v <= 2}.
// Readings: floor q = max(1, floor(n/4)); ceil q = ceil(n/4). Prints every violation, then counts.
//   nauty-geng -cq n | ./p389
#include <bits/stdc++.h>
using namespace std;
typedef uint32_t M;
static int n; static M A[32], ALL;
// is there a 2-dominating set of size <= k ?  (every vertex outside S has >= 2 neighbours in S)
static bool has2dom(int k){
  // enumerate subsets of size <= k by Gosper's hack
  for(int s=0;s<=k&&s<=n;s++){
    if(s==0){ if(n==0) return true; continue; }
    M S=(1u<<s)-1;
    while(S<=ALL){
      bool ok=true; for(M q=ALL&~S;q;q&=q-1){ int v=__builtin_ctz(q); if(__builtin_popcount(A[v]&S)<2){ok=false;break;} }
      if(ok) return true;
      M c=S&-S, r=S+c; S=(((r^S)>>2)/c)|r; if(S==0) break;
    }
  }
  return false;
}
int main(){
  string s; long graphs=0, vf=0, vc=0, checked=0;
  while(getline(cin,s)){ if(s.empty()) continue; n=s[0]-63; ALL=(n==32)?~0u:((1u<<n)-1); for(int i=0;i<n;i++) A[i]=0;
    int bit=0,val=0; size_t p=1;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit==0){val=s[p++]-63;bit=6;} bit--; if((val>>bit)&1){A[i]|=1u<<j;A[j]|=1u<<i;} }
    graphs++;
    int deg[32], ds[32], cnt[32]={0}, a2=0;
    for(int v=0;v<n;v++){ deg[v]=__builtin_popcount(A[v]); ds[v]=deg[v]; cnt[deg[v]]++; if(deg[v]<=2) a2++; }
    sort(ds,ds+n); int Mm=0; for(int d=0;d<n;d++) Mm=max(Mm,cnt[d]);
    int qf=max(1,n/4), qc=(n+3)/4;
    int Bf=Mm*(ds[qf-1]+a2)-1, Bc=Mm*(ds[qc-1]+a2)-1;
    int B=min(Bf,Bc); if(B>=n) continue;        // gamma_2 <= n always
    checked++;
    // violation of reading r iff gamma_2 > B_r iff no 2-dominating set of size <= B_r
    bool f= !has2dom(Bf), c= (Bc==Bf)? f : !has2dom(Bc);
    if(f){ vf++; }
    if(c){ vc++; printf("389a-ceil %s n=%d bound=%d COUNTEREXAMPLE\n",s.c_str(),n,Bc); fflush(stdout); }
  }
  printf("# graphs=%ld checked=%ld floor_violations=%ld ceil_violations=%ld\n",graphs,checked,vf,vc);
}
