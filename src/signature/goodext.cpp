// goodext.cpp : complete generation of the 2-connected non-bipartite good graphs (problems/signature-cycles.md) of order N from smaller orders.
// Ear argument: take an ear decomposition from an odd cycle whose last non-trivial ear is shortest, with k inner vertices.  k = 1: G is a one-vertex extension of a member of order N-1.
// k >= 2: a further edge at an inner vertex would give a shorter last ear, so G is a member of order N-k plus a bare path.  Plus the cycle C_N, N odd.
// Good signs are found by GF(2) elimination from all odd cycles; T(a,b) = set of a-b path types (mod 4) decides every extension.
// usage: goodext v [mindeg] < order N-1    |    goodext e K < order N-K        (graph6 in, graph6 out, not deduplicated)
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long u;
static int n,m,id[32][32];static unsigned adj[32];static u B[64];static char Bc[64];static bool bad;static int st;static signed char sg[32][32];static unsigned char T[32][32];
static void addeq(u v,int c){while(v){int b=63-__builtin_clzll(v);if(!B[b]){B[b]=v;Bc[b]=c;return;}v^=B[b];c^=Bc[b];}if(c)bad=true;}
static void dfs(int v,unsigned vis,u es,int len,int first){if(bad)return;for(unsigned a=adj[v];a;a&=a-1){int w=__builtin_ctz(a);if(w==st&&len>=2){if(v>first&&(len+1)%2)addeq(es|1ull<<id[v][w],((len-2)/2)&1);if(bad)return;}else if(w>st&&!(vis>>w&1)){dfs(w,vis|1u<<w,es|1ull<<id[v][w],len+1,len?first:w);if(bad)return;}}}
static void paths(int s,int v,unsigned vis,int l){for(unsigned a=adj[v]&~vis;a;a&=a-1){int w=__builtin_ctz(a);int t=(l+sg[v][w])&3;T[s][w]|=1<<t;paths(s,w,vis|1u<<w,t);}}
static void out(int N,const vector<unsigned>&A){string s(1,char(63+N));int b=0,c=0;for(int j=1;j<N;j++)for(int i=0;i<j;i++){c=c<<1|(A[j]>>i&1);if(++b==6){s+=char(63+c);b=c=0;}}if(b)s+=char(63+(c<<(6-b)));puts(s.c_str());}
static vector<unsigned> cp;static int mind;
static void grow(unsigned have,vector<pair<int,int>>&sel,int from){if((int)sel.size()>=mind){vector<unsigned> A(adj,adj+n);A.push_back(have);for(int i=0;i<n;i++)if(have>>i&1)A[i]|=1u<<n;out(n+1,A);}
  for(int w=from;w<n;w++)for(int s=1;s<=3;s+=2){if(sel.empty()&&s==3)continue;bool ok=true;for(auto&q:sel)for(int t=0;t<4&&ok;t++)if(T[q.first][w]>>t&1&&((t+q.second+s)&3)==1)ok=false;if(!ok)continue;sel.push_back({w,s});grow(have|1u<<w,sel,w+1);sel.pop_back();}}
int main(int c,char**v){char s[256];bool vm=v[1][0]=='v';int K=vm?0:atoi(v[2]);mind=vm&&c>2?atoi(v[2]):2;long long g=0,multi=0;
  while(fgets(s,256,stdin)){n=s[0]-63;m=0;memset(adj,0,sizeof adj);vector<pair<int,int>> E;int k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++)if((s[1+k/6]-63)>>(5-k%6)&1){id[i][j]=id[j][i]=m++;E.push_back({i,j});adj[i]|=1u<<j;adj[j]|=1u<<i;}
    memset(B,0,sizeof B);bad=false;for(st=0;st<n&&!bad;st++)dfs(st,1u<<st,0,0,0);if(bad){fputs("BAD INPUT\n",stderr);continue;}g++;
    unsigned seen=1;vector<int> q={0};for(size_t h=0;h<q.size();h++)for(int w=0;w<n;w++)if(adj[q[h]]>>w&1&&!(seen>>w&1)){seen|=1u<<w;q.push_back(w);addeq(1ull<<id[q[h]][w],0);}
    u val=0;for(int e=0;e<m;e++){int b;if(!B[e]){multi++;b=0;}else b=Bc[e]^(__builtin_popcountll(B[e]&~(1ull<<e)&val)&1);if(b)val|=1ull<<e;}
    for(int e=0;e<m;e++)sg[E[e].first][E[e].second]=sg[E[e].second][E[e].first]=(val>>e&1)?3:1;
    memset(T,0,sizeof T);for(int i=0;i<n;i++)paths(i,i,1u<<i,0);
    if(vm){vector<pair<int,int>> sel;grow(0,sel,0);}
    else for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){bool any=false;for(int t0=(K+1)&1;t0<4;t0+=2){bool ok=true;for(int t=0;t<4;t++)if(T[a][b]>>t&1&&((t+t0)&3)==1)ok=false;any|=ok;}if(!any)continue;
      vector<unsigned> A(adj,adj+n);A.resize(n+K,0);int p=a;for(int i=0;i<K;i++){A[p]|=1u<<(n+i);A[n+i]|=1u<<p;p=n+i;}A[p]|=1u<<b;A[b]|=1u<<p;out(n+K,A);}}
  fprintf(stderr,"read %lld, undetermined signs %lld\n",g,multi);}
