// Exact slacks for 13 open WOWII (Graffiti.pc) conjectures, as stated in google-deepmind/formal-conjectures
// (WrittenOnTheWallII, read 30 Dec 2026). slack = right side - left side; a counterexample has slack < 0.
// 399c is reported in thirds (3*rhs - 3*lhs). Subset DP over all 2^n vertex sets, so n <= 22.
//   ./wow14 scan  [thr]        graph6 on stdin -> per-order minimum slack per conjecture, graphs with slack <= thr
//   ./wow14 eval               graph6 on stdin -> all invariants and slacks, one line per graph
//   ./wow14 tabu k g6 secs [tenure seed]   steepest descent on conjecture k's slack by single-edge toggles
#include <bits/stdc++.h>
using namespace std;
typedef uint32_t M;
static int n; static M A[32];
static const char* NAMES[13]={"111","177","180","182","183","384b","392e","392f","395a","399c","402","434d","434e"};

static bool readG6(const string& s0){
  string s=s0; while(!s.empty()&&(s.back()=='\n'||s.back()=='\r')) s.pop_back(); if(s.empty()) return false;
  const unsigned char* p=(const unsigned char*)s.c_str(); n=p[0]-63; p++; if(n>22) return false;
  memset(A,0,sizeof A); int bit=0,k=0; int val=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit==0){ val=(*p++)-63; bit=6; } bit--; if((val>>bit)&1){A[i]|=1u<<j;A[j]|=1u<<i;} k++; }
  return true;
}
static string toG6(){
  string s; s+=(char)(n+63); int val=0,bit=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ val=(val<<1)|((A[i]>>j)&1); if(++bit==6){ s+=(char)(val+63); val=0; bit=0; } }
  if(bit){ val<<=6-bit; s+=(char)(val+63);} return s;
}
static inline int pc(M x){ return __builtin_popcount(x); }
static int misRec(M P,const M* adj){ // max independent set inside P
  if(!P) return 0; int best=-1,bv=-1;
  for(M q=P;q;q&=q-1){ int v=__builtin_ctz(q); int d=pc(adj[v]&P); if(best<0||d<best){best=d;bv=v;} if(d<=1) break; }
  if(best<=1) return 1+misRec(P&~(adj[bv]|(1u<<bv)),adj);
  int r=0; M C=(adj[bv]&P)|(1u<<bv);
  for(M q=C;q;q&=q-1){ int u=__builtin_ctz(q); r=max(r,1+misRec(P&~(adj[u]|(1u<<u)),adj)); }
  return r;
}
// maximum matching in G[S] by recursion with memo (S small enough: |S| <= 22)
static unordered_map<M,int> memoMu;
static int muRec(M S){
  if(pc(S)<2) return 0; auto it=memoMu.find(S); if(it!=memoMu.end()) return it->second;
  int v=__builtin_ctz(S); M R=S&~(1u<<v); int r=muRec(R); // v unmatched
  for(M q=A[v]&R;q;q&=q-1){ int u=__builtin_ctz(q); r=max(r,1+muRec(R&~(1u<<u))); if(2*r>=pc(S)-1) break; }
  memoMu[S]=r; return r;
}
static int mu(M S){ memoMu.clear(); return muRec(S); }
static bool connectedSet(M S){ if(!S) return false; M seen=S&(~S+1), fr=seen; while(fr){ M nx=0; for(M q=fr;q;q&=q-1) nx|=A[__builtin_ctz(q)]; nx&=S&~seen; seen|=nx; fr=nx; } return seen==S; }
static bool bipartiteSet(M S){
  M left=S, c0=0,c1=0;
  while(left){ int s=__builtin_ctz(left); M f0=1u<<s,f1=0; c0|=f0; M seen=f0;
    while(f0|f1){ M n1=0,n0=0; for(M q=f0;q;q&=q-1) n1|=A[__builtin_ctz(q)]; for(M q=f1;q;q&=q-1) n0|=A[__builtin_ctz(q)]; n1&=S; n0&=S;
      if((n1&c0)||(n0&c1)) return false; f1=n1&~c1; f0=n0&~c0; c1|=n1; c0|=n0; seen|=n1|n0; }
    left&=~seen; }
  return !(c0&c1);
}
static vector<M> one_, two_, onex_; static vector<uint8_t> ind_;
struct Res{ int s[13]; int inv[24]; };
static Res evalG(){
  Res R; M ALL=(n==32)?~0u:((1u<<n)-1);
  int deg[32]; for(int v=0;v<n;v++) deg[v]=pc(A[v]);
  vector<int> ds(deg,deg+n); sort(ds.begin(),ds.end());
  int dmin=ds[0], dmax=ds[n-1], sigma=n>1?ds[1]:0;
  // distances
  int D[32][32]; for(int v=0;v<n;v++){ for(int u=0;u<n;u++) D[v][u]=-1; D[v][v]=0; M seen=1u<<v,fr=seen; int d=0; while(fr){ d++; M nx=0; for(M q=fr;q;q&=q-1) nx|=A[__builtin_ctz(q)]; nx&=~seen; for(M q=nx;q;q&=q-1) D[v][__builtin_ctz(q)]=d; seen|=nx; fr=nx; } }
  int ecc[32], diam=0, rad=1<<30; for(int v=0;v<n;v++){ ecc[v]=0; for(int u=0;u<n;u++) ecc[v]=max(ecc[v],D[v][u]); diam=max(diam,ecc[v]); rad=min(rad,ecc[v]); }
  // square
  M A2[32]; for(int v=0;v<n;v++){ A2[v]=0; for(int u=0;u<n;u++) if(u!=v&&D[v][u]<=2) A2[v]|=1u<<u; }
  int ecc2[32], diam2=0, rad2=1<<30, Delta2=0; for(int v=0;v<n;v++){ ecc2[v]=(ecc[v]+1)/2; diam2=max(diam2,ecc2[v]); rad2=min(rad2,ecc2[v]); Delta2=max(Delta2,pc(A2[v])); }
  int degB2=0; for(int v=0;v<n;v++) if(ecc2[v]==diam2) degB2=max(degB2,pc(A2[v]));
  int maxDE=0; for(int v=0;v<n;v++){ int c=0; for(int u=0;u<n;u++) if(D[v][u]%2==0) c++; maxDE=max(maxDE,c); }
  // subset DP
  size_t N=(size_t)1<<n; one_.resize(N); two_.resize(N); onex_.resize(N); ind_.resize(N);
  one_[0]=0; two_[0]=0; onex_[0]=0; ind_[0]=1;
  int alpha=0, gc=n, g2=n, gt=n, idom=n, bmax=1;
  for(size_t m=1;m<N;m++){
    M mm=(M)m; int v=__builtin_ctz(mm); M pm=mm&(mm-1);
    M o=one_[pm], ox=onex_[pm]; one_[m]=o|A[v]; two_[m]=two_[pm]|(o&A[v]); onex_[m]=ox|A[v]|(1u<<v);
    ind_[m]=ind_[pm]&&!(A[v]&pm);
    int k=pc(mm);
    if(ind_[m]){ if(k>alpha) alpha=k; if(onex_[m]==ALL&&k<idom) idom=k; }
    if(((two_[m]|mm)==ALL)&&k<g2) g2=k;
    if(one_[m]==ALL&&k<gt) gt=k;
    if(onex_[m]==ALL&&k<gc&&connectedSet(mm)) gc=k;
    if(k>bmax&&bipartiteSet(mm)) bmax=k;
  }
  int Ls = (n==2)?2:n-gc;
  // complement
  M C[32]; for(int v=0;v<n;v++) C[v]=ALL&~A[v]&~(1u<<v);
  int cmax=0; for(int v=0;v<n;v++) cmax=max(cmax,pc(C[v]));
  M NS=0; for(int v=0;v<n;v++) if(pc(C[v])==cmax) NS|=C[v];
  long sumL=0; int minL=1<<30; int Lv[32]; for(int v=0;v<n;v++){ Lv[v]=misRec(A[v],A); sumL+=Lv[v]; minL=min(minL,Lv[v]); }
  // 111: ceil(1 + |NS| (sumL/n - 1)) = ceil((n + |NS|(sumL-n))/n)
  long num=(long)n+(long)pc(NS)*(sumL-n); long rhs111 = num>=0 ? (num+n-1)/n : -((-num)/n);
  // SW(complement) = degeneracy by peeling
  int SW=0; { M left=ALL; while(left){ int bv=-1,bd=1<<30; for(M q=left;q;q&=q-1){int v=__builtin_ctz(q); int d=pc(C[v]&left); if(d<bd){bd=d;bv=v;}} SW=max(SW,bd); left&=~(1u<<bv);} }
  // triangles per vertex
  set<int> T; for(int v=0;v<n;v++){ int t=0; for(M q=A[v];q;q&=q-1){int u=__builtin_ctz(q); if(u>v) {} t+=pc(A[u]&A[v]);} T.insert(t/2); }
  M Ad=0,AD=0,Ad2=0; for(int v=0;v<n;v++){ if(deg[v]==dmin) Ad|=1u<<v; if(deg[v]==dmax) AD|=1u<<v; if(deg[v]==2) Ad2|=1u<<v; }
  M NA2=0; for(M q=Ad2;q;q&=q-1) NA2|=A[__builtin_ctz(q)];
  M NAd=0; for(M q=Ad;q;q&=q-1) NAd|=A[__builtin_ctz(q)];
  int X=0; for(int v=0;v<n;v++) if(pc(A[v]&NAd)==1) X++;
  int muG=mu(ALL), muNA2=mu(NA2), muVA=mu(ALL&~Ad);
  int cnt[32]={0}; for(int v=0;v<n;v++) cnt[deg[v]]++; int mode=-1; for(int d=0;d<n;d++) if(mode<0||cnt[d]>cnt[mode]) mode=d; int Mmode=cnt[mode];
  int WP=0; for(int k=1;k<=n;k++) if(k+ds[k-1]<=n) WP=k;
  int Mloc=0; for(int v=0;v<n;v++) if(Lv[v]==minL) Mloc++;
  int isol=0; for(M q=Ad;q;q&=q-1){int v=__builtin_ctz(q); if(!(A[v]&Ad)) isol++;}
  int oneMax=0; for(int v=0;v<n;v++) if(pc(A[v]&AD)==1) oneMax++;
  M B=0; for(int v=0;v<n;v++) if(ecc[v]==diam) B|=1u<<v; M NB=B; for(M q=B;q;q&=q-1) NB|=A[__builtin_ctz(q)];
  int comps=0; { M left=NB; while(left){ M seen=left&(~left+1),fr=seen; while(fr){M nx=0; for(M q=fr;q;q&=q-1) nx|=A[__builtin_ctz(q)]; nx&=NB&~seen; seen|=nx; fr=nx;} comps++; left&=~seen; } }
  M Cen=0; for(int v=0;v<n;v++) if(ecc[v]==rad) Cen|=1u<<v; int eccC=0; for(int v=0;v<n;v++) if(!((Cen>>v)&1)){ int dm=1<<30; for(M q=Cen;q;q&=q-1) dm=min(dm,D[v][__builtin_ctz(q)]); eccC=max(eccC,dm);}
  R.s[0]=(int)rhs111-alpha;
  R.s[1]=Ls+bmax-2*alpha-sigma;
  R.s[2]=Ls+bmax-1-alpha-maxDE;
  R.s[3]=Ls+bmax-degB2-diam;
  R.s[4]=Ls+bmax-Delta2-2*rad2;
  R.s[5]=(2*n-(int)T.size())/2-g2;
  R.s[6]=muG+muNA2+pc(Ad)-g2;
  R.s[7]=muG+muNA2+X-g2;
  R.s[8]=Mmode+muVA+muNA2-g2;
  R.s[9]=2*WP+6*Mloc-3*g2;
  R.s[10]=2*(isol+oneMax+gt)-g2;
  R.s[11]=SW-comps+2-idom;
  R.s[12]=SW-eccC+2-idom;
  int* I=R.inv; I[0]=alpha;I[1]=Ls;I[2]=bmax;I[3]=g2;I[4]=gt;I[5]=idom;I[6]=gc;I[7]=muG;I[8]=SW;I[9]=diam;I[10]=rad;I[11]=maxDE;I[12]=Delta2;I[13]=rad2;I[14]=degB2;I[15]=(int)T.size();I[16]=WP;I[17]=Mloc;I[18]=pc(NS);I[19]=(int)sumL;I[20]=comps;I[21]=eccC;I[22]=muNA2;I[23]=muVA;
  return R;
}
static bool hyp(int k){ if(k>=11) return n>3; if(k>=5) return n>2; return n>=2; }
int main(int argc,char**argv){
  string mode=argc>1?argv[1]:"scan";
  if(mode=="eval"){ string s; while(getline(cin,s)){ if(!readG6(s)) continue; Res R=evalG(); printf("%s n=%d",toG6().c_str(),n);
      const char* IN[24]={"alpha","Ls","b","g2","gt","i","gc","mu","SWc","diam","rad","maxDE","D2","rad2","degB2","T","WP","Mloc","NS","sumL","compsNB","eccC","muNA2","muVA"};
      for(int i=0;i<24;i++) printf(" %s=%d",IN[i],R.inv[i]); for(int k=0;k<13;k++) printf(" s%s=%d",NAMES[k],R.s[k]); printf("\n"); } return 0; }
  if(mode=="scan"){ int thr=argc>2?atoi(argv[2]):0; map<int,array<int,13>> mn; map<int,long> cntn; string s;
    while(getline(cin,s)){ if(!readG6(s)) continue; Res R=evalG(); cntn[n]++; auto& a=mn[n]; if(cntn[n]==1) a.fill(1<<30);
      for(int k=0;k<13;k++) if(hyp(k)){ a[k]=min(a[k],R.s[k]); if(R.s[k]<=thr) printf("%s %s slack=%d%s\n",NAMES[k],toG6().c_str(),R.s[k],R.s[k]<0?" COUNTEREXAMPLE":""); } }
    for(auto& [nn,a]:mn){ printf("# n=%d graphs=%ld min:",nn,cntn[nn]); for(int k=0;k<13;k++) printf(" %s=%d",NAMES[k],a[k]==(1<<30)?99:a[k]); printf("\n"); } return 0; }
  if(mode=="tabu"){ int K=atoi(argv[2]); readG6(argv[3]); double secs=atof(argv[4]); int ten=argc>5?atoi(argv[5]):6; mt19937 rng(argc>6?atoi(argv[6]):1);
    auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
    M ALL=(1u<<n)-1; auto score=[&]()->double{ if(!connectedSet(ALL)) return 1e9; Res R=evalG(); return R.s[K]; };
    map<pair<int,int>,long> last; double cur=score(), gb=cur; string gbs=toG6(); long it=0; printf("start %s slack=%g\n",gbs.c_str(),cur); fflush(stdout);
    while(el()<secs){ it++; double bf=1e18; int bi=-1,bj=-1; vector<pair<int,int>> P; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) P.push_back({i,j}); shuffle(P.begin(),P.end(),rng);
      for(auto [i,j]:P){ A[i]^=1u<<j; A[j]^=1u<<i; double f=score(); bool tb=last.count({i,j})&&it-last[{i,j}]<=ten; if((!tb||f<gb)&&f<bf){bf=f;bi=i;bj=j;} A[i]^=1u<<j; A[j]^=1u<<i; }
      if(bi<0) break; A[bi]^=1u<<bj; A[bj]^=1u<<bi; last[{bi,bj}]=it; cur=bf;
      if(cur<gb){ gb=cur; gbs=toG6(); printf("t=%.0f it=%ld slack=%g %s%s\n",el(),it,gb,gbs.c_str(),gb<0?" COUNTEREXAMPLE":""); fflush(stdout); }
      if(gb<0) break; }
    printf("# done it=%ld best=%g %s\n",it,gb,gbs.c_str()); return 0; }
  return 1;
}
