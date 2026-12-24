// target.cpp : Strong Target Conjecture (Alcon-Hurlbert, arXiv 2112.09753; Conj. 10 of arXiv 2504.10460): for connected G and a demand D,
//   pi(G,D) <= pi_t(G) - (s-1),  t = |D|, s = number of vertices with D(v) > 0,  pi_t(G) = max over v of pi(G, t*v).
// (Weak form: pi(G,D) <= pi_t(G).)  pi(G,D) = 1 + largest configuration that cannot reach D. Move: remove 2 pebbles at u, add 1 at a neighbour.
// Exact: (1) all minimal configurations that reach D, by running moves backwards (R -> R - e_v + 2 e_u, each step adds one pebble, so level by level);
// (2) the largest configuration lying above none of them, by branch and bound.  n <= 8, or n = 9 when built with -DB=7.
// usage: geng -c n | target T [CAP]      or   target one GRAPH6 d0 d1 ... d(n-1)     prints pi(G,D)
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long u;
#ifndef B
#define B 8            // bits per vertex: 8 for n <= 8, 7 for n = 9
#endif
static const int NV=B==8?8:9,LIM=(1<<(B-1))-3;static const u FM=(1ull<<B)-1;
static constexpr u rep(u x){u r=0;for(int i=0;i<(B==8?8:9);i++)r|=x<<(B*i);return r;}
static const u HI=rep(1ull<<(B-1)),LO=rep((1ull<<(B-1))-1);
static int n;static vector<int> adj[9];
static inline bool leq(u a,u b){return (((b|HI)-a)&HI)==HI;}   // all bytes a <= b, entries < 128
static inline int at(u a,int v){return a>>(B*v)&FM;}
static int sz(u a){int s=0;for(int i=0;i<NV;i++)s+=at(a,i);return s;}
static bool minimal(u D,vector<u>&M,size_t cap){M.clear();vector<u> cur{D},nx;while(!cur.empty()){size_t base=M.size();for(u c:cur){bool ok=true;for(size_t i=0;i<base&&ok;i++)if(leq(M[i],c))ok=false;if(ok)M.push_back(c);}
    if(M.size()>cap)return false;nx.clear();for(size_t i=base;i<M.size();i++)for(int v=0;v<n;v++)if(at(M[i],v))for(int w:adj[v]){u r=M[i]-(1ull<<(B*v));if(at(r,w)>LIM)return false;nx.push_back(r+(2ull<<(B*w)));}
    sort(nx.begin(),nx.end());nx.erase(unique(nx.begin(),nx.end()),nx.end());cur.swap(nx);}return true;}
static int best;static u top_;static const vector<u>*MM;static long long nodes;
static void go(u lo,u hi,int s,size_t from){nodes++;if(s<=best)return;const auto&M=*MM;size_t i=from;while(i<M.size()&&!leq(M[i],hi))i++;if(i==M.size()){best=s;top_=hi;return;}
  u R=M[i];for(int v=0;v<n;v++){int r=at(R,v);if(r>at(lo,v)){int h=at(hi,v);u hh=hi-((u)(h-r+1)<<(B*v));go(lo,hh,s-(h-r+1),i+1);lo+=(u)(r-at(lo,v))<<(B*v);}}}
static int pi(u D,size_t cap,u*wit=nullptr){static thread_local vector<u> M;if(!minimal(D,M,cap))return -1;u hi=0;for(int v=0;v<n;v++){int h=LIM+1;for(u r:M)if((r&~(FM<<(B*v)))==0)h=min(h,at(r,v)-1);hi|=(u)h<<(B*v);}
  stable_sort(M.begin(),M.end(),[](u a,u b){return __builtin_popcountll((a+LO)&HI)<__builtin_popcountll((b+LO)&HI);});MM=&M;best=-1;go(0,hi,sz(hi),0);if(wit)*wit=top_;return best+1;}
static void read(const string&g){n=g[0]-63;for(int i=0;i<9;i++)adj[i].clear();int k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++)if((g[1+k/6]-63)>>(5-k%6)&1)adj[i].push_back(j),adj[j].push_back(i);}
int main(int c,char**a){if(string(a[1])=="one"){read(a[2]);u D=0,w=0;for(int i=0;i<n;i++)D|=(u)atoi(a[3+i])<<(B*i);int p=pi(D,3000000,&w);printf("%d   largest stuck:",p);for(int i=0;i<n;i++)printf(" %d",at(w,i));puts("");return 0;}
  int T=atoi(a[1]);size_t cap=c>2?atoll(a[2]):200000;string g;long long G=0,DN=0,skip=0,tight=0,strong=0,weak=0;map<int,long long> slack;
  while(cin>>g){read(g);G++;int pt=0;bool bad=false;for(int v=0;v<n&&!bad;v++){int p=pi((u)T<<(B*v),cap);if(p<0)bad=true;pt=max(pt,p);}if(bad){skip++;continue;}
    function<void(int,int,u)> f=[&](int v,int left,u D){if(left==0){int s=0;for(int i=0;i<n;i++)s+=at(D,i)>0;if(s<2)return;int p=pi(D,cap);if(p<0){skip++;return;}DN++;int sl=pt-s+1-p;slack[sl]++;
        if(sl<0){strong++;bool wk=p>pt;weak+=wk;if(strong<=40||wk){printf("%s %s demand",wk?"WEAK+STRONG FAIL":"STRONG FAIL",g.c_str());for(int i=0;i<n;i++)printf(" %d",at(D,i));printf("  pi(G,D)=%d pi_t=%d s=%d\n",p,pt,s);fflush(stdout);}}return;}
      if(v==n)return;for(int k=left;k>=0;k--)f(v+1,left-k,D+((u)k<<(B*v)));};f(0,T,0);}
  printf("T=%d n=%d: %lld graphs, %lld demands, skipped %lld, strong failures %lld, weak failures %lld; slack",T,n,G,DN,skip,strong,weak);int z=0;for(auto&q:slack)if(z++<6)printf(" %d:%lld",q.first,q.second);puts("");}
