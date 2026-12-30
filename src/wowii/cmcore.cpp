// WOWII 395a: gamma_2(G) <= |M| + mu(G - A_delta) + mu(G[N(A_2)]), M = vertices of the smallest modal degree.
// Search for counterexamples with minimum degree 1 on at most NMAX vertices, built as a connected core H (graph6 on
// stdin, c vertices) plus leaves: w(v) leaves at core vertex v (w(v) >= 1 when deg_H(v) <= 1, so the core is exactly
// G minus its leaves). Leaves lie in every 2-dominating set, so gamma_2(G) = l + f(H,t), t(v) = min(w(v),2), where
// f(H,t) = min |S| (S in H) with |N_H(v) cap S| >= 2 - t(v) for every v outside S. Since |M| >= l, a violation needs
// f(H,t) > mu(H). f is monotone in t, so a core is skipped when f(H,t_min) <= mu(H). Every candidate G is then checked
// exactly from scratch (subset DP for gamma_2, matching by recursion).
//   ./cmcore NMAX [EXMAX] < cores.g6   (EXMAX caps extra leaves beyond 2 per vertex, in total)
// Also checks 392e and 392f: there |A_delta| = l and |X| >= l, so the same pruning f(H,t_min) > mu(H) is necessary.
#include <bits/stdc++.h>
using namespace std;
typedef uint32_t M;
static int muRec(M S,const M* A,unordered_map<M,int>& memo){
  if(__builtin_popcount(S)<2) return 0; auto it=memo.find(S); if(it!=memo.end()) return it->second;
  int v=__builtin_ctz(S); M R=S&~(1u<<v); int r=muRec(R,A,memo);
  for(M q=A[v]&R;q;q&=q-1){ int u=__builtin_ctz(q); r=max(r,1+muRec(R&~(1u<<u),A,memo)); }
  return memo[S]=r; }
static int mu(M S,const M* A){ unordered_map<M,int> m; return muRec(S,A,m); }
// exact slacks of 395a, 392e, 392f on a graph with N vertices, adjacency G (formal-conjectures readings)
static void slacks(int N,const M* G,int& g2out,int out[3]){
  M ALL=(1u<<N)-1; int deg[32]; for(int v=0;v<N;v++) deg[v]=__builtin_popcount(G[v]);
  int dmin=99; for(int v=0;v<N;v++) dmin=min(dmin,deg[v]);
  int cnt[32]={0}; for(int v=0;v<N;v++) cnt[deg[v]]++; int mode=-1; for(int d=0;d<N;d++) if(mode<0||cnt[d]>cnt[mode]) mode=d;
  M Ad=0,A2=0; for(int v=0;v<N;v++){ if(deg[v]==dmin) Ad|=1u<<v; if(deg[v]==2) A2|=1u<<v; }
  M NA2=0; for(M q=A2;q;q&=q-1) NA2|=G[__builtin_ctz(q)];
  M NAd=0; for(M q=Ad;q;q&=q-1) NAd|=G[__builtin_ctz(q)];
  int X=0; for(int v=0;v<N;v++) if(__builtin_popcount(G[v]&NAd)==1) X++;
  size_t S=(size_t)1<<N; vector<M> o(S),t(S); o[0]=t[0]=0; int g2=N;
  for(size_t m=1;m<S;m++){ M mm=(M)m; int v=__builtin_ctz(mm); M pm=mm&(mm-1); o[m]=o[pm]|G[v]; t[m]=t[pm]|(o[pm]&G[v]); if(((t[m]|mm)==ALL)&&__builtin_popcount(mm)<g2) g2=__builtin_popcount(mm); }
  int muG=mu(ALL,G), muNA2=mu(NA2,G);
  g2out=g2; out[0]=cnt[mode]+mu(ALL&~Ad,G)+muNA2-g2; out[1]=muG+muNA2+__builtin_popcount(Ad)-g2; out[2]=muG+muNA2+X-g2; }
static string g6(int N,const M* G){ string s; s+=(char)(N+63); int v=0,k=0; for(int j=1;j<N;j++) for(int i=0;i<j;i++){ v=(v<<1)|((G[i]>>j)&1); if(++k==6){s+=(char)(v+63);v=0;k=0;} } if(k){v<<=6-k;s+=(char)(v+63);} return s; }
int main(int argc,char**argv){
  int NMAX=atoi(argv[1]); int EXMAX=argc>2?atoi(argv[2]):99; string s; long cores=0,surv=0,cands=0,viol=0; map<int,long> byN;
  while(getline(cin,s)){ if(s.empty()) continue; int c=s[0]-63; M H[32]={0}; int bit=0,val=0; size_t p=1;
    for(int j=1;j<c;j++) for(int i=0;i<j;i++){ if(bit==0){val=s[p++]-63;bit=6;} bit--; if((val>>bit)&1){H[i]|=1u<<j;H[j]|=1u<<i;} }
    cores++; M CA=(1u<<c)-1;
    { M fz=0; for(int v=0;v<c;v++) if(__builtin_popcount(H[v])<=1) fz|=1u<<v; if(c+max(__builtin_popcount(fz),1)>NMAX) continue; }
    int muH=mu(CA,H);
    size_t S=(size_t)1<<c; vector<M> o(S),tw(S); o[0]=tw[0]=0; for(size_t m=1;m<S;m++){ M mm=(M)m; int v=__builtin_ctz(mm); M pm=mm&(mm-1); o[m]=o[pm]|H[v]; tw[m]=tw[pm]|(o[pm]&H[v]); }
    M forced=0; for(int v=0;v<c;v++) if(__builtin_popcount(H[v])<=1) forced|=1u<<v;
    auto f=[&](M need1,M need0)->int{ int best=c; for(size_t m=0;m<S;m++){ M mm=(M)m; int k=__builtin_popcount(mm); if(k>=best) continue;
        if((need1&~mm&~o[m])==0 && (need0&~mm&~tw[m])==0) best=k; } return best; };
    if(f(forced,CA&~forced)<=muH) continue; surv++;
    int lmin=__builtin_popcount(forced); if(c+max(lmin,1)>NMAX) continue;
    // enumerate t in {0,1,2}^c with t >= 1 on forced vertices
    vector<int> t(c,0); for(int v=0;v<c;v++) if((forced>>v)&1) t[v]=1;
    function<void(int)> rec=[&](int v){
      if(v==c){ M n1=0,n0=0; int lt=0; for(int u=0;u<c;u++){ if(t[u]==1) n1|=1u<<u; if(t[u]==0) n0|=1u<<u; lt+=t[u]; }
        if(lt==0||c+lt>NMAX) return; if(f(n1,n0)<=muH) return;
        // extra leaves on t=2 vertices: distribute e = 0..NMAX-c-lt extra leaves among them (as counts)
        vector<int> two; for(int u=0;u<c;u++) if(t[u]==2) two.push_back(u);
        int emax=min(EXMAX,NMAX-c-lt); vector<int> w(t.begin(),t.end());
        function<void(int,int)> ex=[&](int i,int left){
          if(i==(int)two.size()){ int l=0; for(int x:w) l+=x; int N=c+l; M G[32]={0}; for(int u=0;u<c;u++) G[u]=H[u]; int nx=c;
              for(int u=0;u<c;u++) for(int k=0;k<w[u];k++){ G[u]|=1u<<nx; G[nx]|=1u<<u; nx++; }
              cands++; int g2, sl[3]; slacks(N,G,g2,sl); static const char* nm[3]={"395a","392e","392f"};
              for(int k=0;k<3;k++) if(sl[k]<0){ viol++; byN[N*10+k]++; printf("%s %s n=%d gamma2=%d slack=%d COUNTEREXAMPLE\n",nm[k],g6(N,G).c_str(),N,g2,sl[k]); fflush(stdout);} return; }
          for(int e=0;e<=left;e++){ w[two[i]]=2+e; ex(i+1,left-e); } w[two[i]]=2; };
        ex(0,emax); return; }
      if((forced>>v)&1){ for(int x=1;x<=2;x++){ t[v]=x; rec(v+1);} t[v]=1; } else { for(int x=0;x<=2;x++){ t[v]=x; rec(v+1);} t[v]=0; } };
    rec(0); }
  printf("# cores=%ld survivors=%ld candidates=%ld violations=%ld",cores,surv,cands,viol); for(auto&[k,v]:byN) printf(" n%d-%s:%ld",k/10,k%10==0?"395a":k%10==1?"392e":"392f",v); printf("\n");
}
