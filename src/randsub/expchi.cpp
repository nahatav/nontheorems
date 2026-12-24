// expchi.cpp : Conjecture 2 of Berkowitz, Devlin, Lee, Reichard, Townley (arXiv 1811.02018):
//   for p <= 1/2 and chi(G) = k:  E chi(G_p) >= E chi((K_k)_p).
// E chi(G_p) can only drop when an edge is removed, so it is enough to test edge-critical k-chromatic graphs.
// Exact: for each j, the j-colourable edge sets are the subsets of E minus the monochromatic edges of some j-partition of V;
// these are marked in a table of 2^e bits and closed downwards, then counted by size with integers.
// usage: geng ... | expchi all K [MAXE]     (keeps edge-critical graphs with chi = K)
//        ... | expchi any [MAXE]            (every graph given, no filter; K = its chromatic number)
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long u;typedef long double ld;
static int n,e;static int N[16];static int eu[64],ev[64];static int cl[16];
static bool colr(int v,int used,int j){if(v==n)return true;for(int c=0;c<min(used+1,j);c++)if(!(cl[c]&N[v])){cl[c]|=1<<v;if(colr(v+1,max(used,c+1),j)){cl[c]&=~(1<<v);return true;}cl[c]&=~(1<<v);}return false;}
static bool can(int j){memset(cl,0,sizeof cl);return colr(0,0,j);}
static vector<u> F;static int col[16];
static void part(int v,int used,int j,u S){if(v==n){F[S>>6]|=1ull<<(S&63);return;}for(int c=0;c<min(used+1,j);c++){col[v]=c;u T=S;for(int i=0;i<e;i++)if(ev[i]==v&&col[eu[i]]==c)T&=~(1ull<<i);part(v+1,max(used,c+1),j,T);}}
static vector<u> count(int j){size_t W=e>6?1ull<<(e-6):1;F.assign(W,0);part(0,0,j,(1ull<<e)-1);static const u L[6]={0x5555555555555555ull,0x3333333333333333ull,0x0f0f0f0f0f0f0f0full,0x00ff00ff00ff00ffull,0x0000ffff0000ffffull,0x00000000ffffffffull};
  for(int i=0;i<e;i++){if(i<6)for(u&w:F)w|=(w>>(1<<i))&L[i];else{size_t s=1ull<<(i-6);for(size_t a=0;a<W;a+=2*s)for(size_t b=a;b<a+s;b++)F[b]|=F[b+s];}}
  u P[7]={0};for(int x=0;x<64;x++)P[__builtin_popcount(x)]|=1ull<<x;vector<u> c(e+1,0);for(size_t a=0;a<W;a++)if(F[a]){int h=__builtin_popcountll(a);for(int q=0;q<7;q++){int k=__builtin_popcountll(F[a]&P[q]);if(k)c[h+q]+=k;}}return c;}
// A[m] = sum of chi(S) over edge sets S with m edges = sum over j>=0 of (number with chi > j)
static vector<u> totals(int k){vector<u> A(e+1);vector<ld> bin(e+1);u b=1;for(int m=0;m<=e;m++){A[m]=b*(u)k;b=(u)((unsigned __int128)b*(e-m)/(m+1));}
  for(int j=1;j<k;j++){vector<u> c=count(j);for(int m=0;m<=e;m++)A[m]-=c[m];}return A;}
static ld E(const vector<u>&A,int e,ld p){ld s=0;for(int m=0;m<=e;m++)s+=A[m]*powl(p,m)*powl(1-p,e-m);return s;}
static void setK(int k){n=k;memset(N,0,sizeof N);e=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++){N[i]|=1<<j;N[j]|=1<<i;eu[e]=i;ev[e++]=j;}}
static void read(const string&g){n=g[0]-63;memset(N,0,sizeof N);e=0;int k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++)if((g[1+k/6]-63)>>(5-k%6)&1){N[i]|=1<<j;N[j]|=1<<i;eu[e]=i;ev[e++]=j;}}
int main(int c,char**a){bool all=string(a[1])=="all";int K=all?atoi(a[2]):0,maxe=c>(all?3:2)?atoi(a[all?3:2]):28;map<int,pair<vector<u>,int>> ref;
  auto R=[&](int k)->pair<vector<u>,int>&{if(!ref.count(k)){setK(k);auto t=totals(k);ref[k]={t,e};}return ref[k];};
  for(int k=2;k<=7;k++)R(k);
  string g;long long seen=0,crit=0,big=0,fail=0;vector<tuple<ld,ld,ld,string>> best;
  while(cin>>g){seen++;read(g);int k=K;if(all){bool ok=true;for(int v=0;v<n&&ok;v++)ok=__builtin_popcount(N[v])>=K-1;if(!ok||can(K-1)||!can(K))continue;
      for(int i=0;i<e&&ok;i++){int x=eu[i],y=ev[i];N[x]^=1<<y;N[y]^=1<<x;ok=can(K-1);N[x]^=1<<y;N[y]^=1<<x;}if(!ok)continue;}
    else{k=1;while(!can(k))k++;}
    crit++;if(e>maxe){big++;continue;}if(k>7){big++;continue;}auto A=totals(k);auto&r=R(k);ld h=E(A,e,.5L)-E(r.first,r.second,.5L),mn=1e9,at=0;
    for(int i=1;i<=50;i++){ld p=i/100.0L,d=(E(A,e,p)-E(r.first,r.second,p));if(d<mn&&!(e==r.second&&n==k)){mn=d;at=p;}}
    if(!(e==r.second&&n==k)&&(h<-1e-12||mn<-1e-12)){fail++;if(fail<=30)printf("CANDIDATE %s n=%d e=%d chi=%d  diff(1/2)=%.9Lf  min diff %.9Lf at p=%.2Lf\n",g.c_str(),n,e,k,h,mn,at),fflush(stdout);}
    char s[200];snprintf(s,200,"%s n=%d e=%d chi=%d E(1/2)=%.8Lf",g.c_str(),n,e,k,E(A,e,.5L));best.push_back({h,mn,at,s});if(best.size()>4000){sort(best.begin(),best.end());best.resize(12);}}
  sort(best.begin(),best.end());printf("read %lld, tested %lld, too many edges %lld, candidates %lld\n",seen,crit-big,big,fail);for(size_t i=0;i<best.size()&&i<8;i++)printf("  diff(1/2)=%.8Lf  %s\n",get<0>(best[i]),get<3>(best[i]).c_str());}
