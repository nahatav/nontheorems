// sunflower.cpp : Conjecture VII.14 of arXiv 2612.27023 (coloring channels). t distinct c-sets ("colorings"); G = graph of pairs of symbols lying in a
// common set; growth rate theta = 1/(smallest positive root of I(G,-z)). Claim: theta is largest exactly for the best uniform sunflower.
// A profile = g groups of m_j interchangeable sets; w[J] shared symbols lie in every set of the groups in J; the other p_j symbols of a set are private.
// F[S] = (1-p_j z)^{m_j} F[S-j] - z * sum_{J in S, j in J} w[J] F[S-J],  j = lowest group of S.
// F is convex and decreasing up to its first root, so Newton from z=0 increases to that root.
// usage: sunflower search T0 T1 C0 C1 SECONDS_EACH SEED   best profile that is NOT a uniform sunflower, as a ratio to the best sunflower
//        sunflower eval                                    reads "g c m_1..m_g k (mask w)*k" lines, prints theta (for the independent check)
#include <bits/stdc++.h>
using namespace std;typedef long double D;
struct Pr{int g,c;vector<int> m,w;};   // w has size 2^g
static bool ok(const Pr&P,vector<int>&p){int g=P.g;p.assign(g,P.c);for(int J=1;J<1<<g;J++)if(P.w[J])for(int j=0;j<g;j++)if(J>>j&1)p[j]-=P.w[J];
  for(int j=0;j<g;j++)if(p[j]<0||(p[j]==0&&P.m[j]>1))return false;
  for(int a=0;a<g;a++)for(int b=0;b<a;b++)if(!p[a]&&!p[b]){bool same=true;for(int J=1;J<1<<g&&same;J++)if(P.w[J]&&((J>>a^J>>b)&1))same=false;if(same)return false;}return true;}
static D theta(const Pr&P,const vector<int>&p){int g=P.g,N=1<<g;static thread_local vector<D> F,H;F.assign(N,0);H.assign(N,0);
  vector<vector<pair<int,int>>> by(g);for(int J=1;J<N;J++)if(P.w[J])by[__builtin_ctz(J)].push_back({J,P.w[J]});
  D z=0;for(int it=0;it<300;it++){F[0]=1;H[0]=0;vector<D> a(g),b(g);for(int j=0;j<g;j++){D u=1-p[j]*z,q=powl(u,P.m[j]-1);a[j]=q*u;b[j]=-(D)P.m[j]*p[j]*q;}
    for(int S=1;S<N;S++){int j=__builtin_ctz(S),R=S&(S-1);D f=a[j]*F[R],h=b[j]*F[R]+a[j]*H[R];for(auto&e:by[j])if((e.first&S)==e.first){int Q=S^e.first;f-=z*e.second*F[Q];h-=e.second*(F[Q]+z*H[Q]);}F[S]=f;H[S]=h;}
    D f=F[N-1],h=H[N-1];if(f<=1e-19L||h>=0)break;D nz=z-f/h;if(nz-z<1e-18L){z=nz;break;}z=nz;}return 1/z;}
static D sun(int t,int c,int&bx){D b=0;for(int x=1;x<c;x++){Pr P{1,c,{t},{0,x}};vector<int> p;if(!ok(P,p))continue;D v=theta(P,p);if(v>b)b=v,bx=x;}return b;}
// a symbol "shared" by a single group of size 1 is really private, so it does not make a profile different from a sunflower
static bool isSun(const Pr&P){for(int J=1;J+1<1<<P.g;J++)if(P.w[J]&&!((J&(J-1))==0&&P.m[__builtin_ctz(J)]==1))return false;return true;}
static string show(const Pr&P){string s="groups";for(int v:P.m)s+=" "+to_string(v);s+=" shared";for(int J=1;J<1<<P.g;J++)if(P.w[J]){s+=" {";for(int j=0;j<P.g;j++)if(J>>j&1)s+=char('a'+j);s+="}x"+to_string(P.w[J]);}return s;}
int main(int n,char**a){if(string(a[1])=="eval"){int g,c;while(cin>>g>>c){Pr P{g,c,vector<int>(g),vector<int>(1<<g,0)};for(int&v:P.m)cin>>v;int k;cin>>k;while(k--){int J,w;cin>>J>>w;P.w[J]+=w;}vector<int> p;if(!ok(P,p))puts("invalid");else printf("%.12Lf\n",theta(P,p));}return 0;}
  int T0=atoi(a[2]),T1=atoi(a[3]),C0=atoi(a[4]),C1=atoi(a[5]);double sec=atof(a[6]);mt19937_64 r(atoi(a[7]));auto U=[&]{return (r()>>11)*0x1p-53;};
  for(int t=T0;t<=T1;t++)for(int c=C0;c<=C1;c++){int bx=0;D s=sun(t,c,bx),best=0;Pr B;long long ev=0;auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
    while(el()<sec){int g=min<int>(t,2+r()%6);if(t<=7&&r()%2)g=t;Pr P{g,c,vector<int>(g,1),vector<int>(1<<g,0)};for(int i=g;i<t;i++)P.m[r()%g]++;
      if(r()%3)P.w[(1<<g)-1]=max<int>(0,min<int>(c-1,bx-(int)(r()%3)+1));vector<int> p;if(!ok(P,p))continue;D cur=theta(P,p);double T=0.02;
      for(int it=0;it<2500;it++,T*=0.997){Pr Q=P;int k=1+r()%3;while(k--){int q=r()%10;if(q<2&&g>1){int x=r()%g,y=r()%g;if(Q.m[x]>1){Q.m[x]--;Q.m[y]++;}}else{int J=1+r()%((1<<g)-1);if(r()%3==0)J|=1+r()%((1<<g)-1);
            if(q<6)Q.w[J]++;else{vector<int> nz;for(int K=1;K<1<<g;K++)if(Q.w[K])nz.push_back(K);if(nz.size()){int K=nz[r()%nz.size()];Q.w[K]--;if(r()%2)Q.w[J]++;}}}}
        if(!ok(Q,p))continue;D v=theta(Q,p);ev++;if(!isSun(Q)&&v>best){best=v;B=Q;}if(v>=cur||U()<exp((double)((v/cur-1)/T))){P=Q;cur=v;}}}
    printf("%s t=%d c=%d sunflower core %d theta %.9Lf  best other ratio %.9Lf  %s  (%lld evals)\n",best>=s*(1-1e-13L)?"HIT":"ok",t,c,bx,s,best/s,show(B).c_str(),ev);fflush(stdout);}}
