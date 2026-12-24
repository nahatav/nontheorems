// sigsearch.cpp : Ma-Yang-Li conjecture (2013)  -c3(G) <= p(G)-n(G) <= c5(G),  c3,c5 = number of cycles of length 3, 1 (mod 4).
// Reduced form (problems/signature-cycles.md): signed simple graph, edge + = path of length 1, edge - = path of length 3 (mod 4); suppose NO cycle has length 1 (mod 4).
// Claim to break: every symmetric zero-diagonal matrix with this sign pattern has p <= n.
// For each graph6 line: all odd cycles give linear equations over GF(2) for the signs; every solution up to switching is tried with many random positive weights.
// usage: geng -Cq N | sigsearch TRIALS SEED [list]     prints HIT lines (a candidate counterexample) and a summary; with a third argument it only lists the graphs that have a sign solution
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long u;
static int n,m;static int id[32][32];static vector<pair<int,int>> E;static vector<u> eq;static vector<char> rhs;static bool bad;
static u B[64];static char Bc[64];
static void addeq(u v,int c){while(v){int b=63-__builtin_clzll(v);if(!B[b]){B[b]=v;Bc[b]=c;return;}v^=B[b];c^=Bc[b];}if(c)bad=true;}
static unsigned adj[32];static int st;
static void dfs(int v,unsigned vis,u es,int len,int first){if(bad)return;for(unsigned a=adj[v];a;a&=a-1){int w=__builtin_ctz(a);if(w==st&&len>=2){if(v>first&&(len+1)%2)addeq(es|1ull<<id[v][w],((len+1-3)/2)&1);if(bad)return;}else if(w>st&&!(vis>>w&1)){dfs(w,vis|1u<<w,es|1ull<<id[v][w],len+1,len?first:w);if(bad)return;}}}
static void inertia(vector<vector<long double>> a,int&p,int&q,double&mn){int k=a.size();p=q=0;mn=1e300;vector<int> r(k);iota(r.begin(),r.end(),0);
  while(!r.empty()){int s=r.size();long double best=0,bo=0;int bi=0,x=0,y=0;for(int i=0;i<s;i++){if(fabsl(a[r[i]][r[i]])>best)best=fabsl(a[r[i]][r[i]]),bi=i;for(int j=0;j<i;j++)if(fabsl(a[r[i]][r[j]])>bo)bo=fabsl(a[r[i]][r[j]]),x=i,y=j;}
    long double mx=max(best,bo);if(mx==0){mn=0;return;}
    if(best>=0.64L*bo){int i=r[bi];long double d=a[i][i];mn=min(mn,(double)fabsl(d));(d>0?p:q)++;r.erase(r.begin()+bi);for(int g:r)for(int h:r)a[g][h]-=a[g][i]*a[i][h]/d;}
    else{int i=r[x],j=r[y];long double A=a[i][i],C=a[j][j],D=a[i][j],dt=A*C-D*D;mn=min(mn,(double)sqrtl(fabsl(dt)));p++;q++;r.erase(r.begin()+max(x,y));r.erase(r.begin()+min(x,y));vector<vector<long double>> o=a;for(int g:r)for(int h:r)a[g][h]=o[g][h]-(o[g][i]*(C*o[i][h]-D*o[j][h])+o[g][j]*(A*o[j][h]-D*o[i][h]))/dt;}}}
int main(int c,char**v){int T=atoi(v[1]);mt19937_64 R(atoi(v[2]));char s[256];long long gr=0,cons=0,pat=0,hit=0,tight=0;normal_distribution<double> N01;int maxodd=0;
  while(fgets(s,256,stdin)){n=s[0]-63;m=0;E.clear();memset(adj,0,sizeof adj);int k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++)if((s[1+k/6]-63)>>(5-k%6)&1){id[i][j]=id[j][i]=m++;E.push_back({i,j});adj[i]|=1u<<j;adj[j]|=1u<<i;}gr++;if(m>63)continue;
    memset(B,0,sizeof B);bad=false;for(st=0;st<n&&!bad;st++)dfs(st,1u<<st,0,0,0);if(bad)continue;
    // spanning tree edges fixed to + (switching)
    int col[32];fill(col,col+32,-1);vector<int> q={0};col[0]=0;bool bip=true;u tree=0;for(size_t h=0;h<q.size();h++)for(int w=0;w<n;w++)if(adj[q[h]]>>w&1){if(col[w]<0){col[w]=1-col[q[h]];q.push_back(w);tree|=1ull<<id[q[h]][w];}else if(col[w]==col[q[h]])bip=false;}
    if(bip)continue;cons++;if(c>3){fputs(s,stdout);continue;}for(int e=0;e<m;e++)if(tree>>e&1)addeq(1ull<<e,0);if(bad){puts("tree inconsistent?");continue;}
    vector<int> fr;for(int e=0;e<m;e++)if(!B[e])fr.push_back(e);int f=fr.size();if(f>14){printf("free %d skipped %s",f,s);continue;}
    for(unsigned x=0;x<(1u<<f);x++){pat++;u val=0;for(int e=0;e<m;e++){int b;if(!B[e]){b=x>>(find(fr.begin(),fr.end(),e)-fr.begin())&1;}else b=Bc[e]^(__builtin_popcountll(B[e]&~(1ull<<e)&val)&1);if(b)val|=1ull<<e;}
      int top=-99;for(int t=0;t<T;t++){double sc=t==0?0:(t%4)*0.9;vector<vector<long double>> a(n,vector<long double>(n,0));for(int e=0;e<m;e++){long double w=expl(sc*N01(R))*((val>>e&1)?-1:1);a[E[e].first][E[e].second]=a[E[e].second][E[e].first]=w;}int p,z;double mn;inertia(a,p,z,mn);if(mn<1e-9)continue;top=max(top,p-z);
        if(p>z){hit++;if(hit<=5){printf("HIT p=%d n=%d minpivot=%.2g graph %.*s signs",p,z,mn,(int)strcspn(s,"\n"),s);for(int e=0;e<m;e++)printf(" %d-%d:%.4Lg",E[e].first,E[e].second,a[E[e].first][E[e].second]);puts("");}break;}}
      if(top==0)tight++;}}
  printf("graphs %lld, nonbipartite with a sign solution %lld, sign patterns %lld, patterns reaching p=n %lld, hits %lld\n",gr,cons,pat,tight,hit);}
