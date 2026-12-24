// acqexact.cpp : exhaustive decision "can T_n be partitioned into at most K footprints?" (arXiv 2612.32412).
// y = cell weights with sum over every footprint <= 1 + 1e-6 (checked here for every footprint). A partition into K parts has
// sum over parts of (1 - weight) = K - y(T_n), and each term is >= -1e-6, so a partial tiling whose loss exceeds K - y(T_n) + 1e-4 is discarded safely.
// All other partial tilings are kept, merged by the set of covered cells (least loss). usage: acqexact DUALFILE K [ORDER 0|1] [MAXSTATES]
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long u;
#ifndef W
#define W 5
#endif
typedef array<u,W> A;struct H{size_t operator()(const A&a)const{u h=0;for(u x:a){h=(h^x)*0x9E3779B97F4A7C15ull;h^=h>>31;}return h;}};
int main(int c,char**a){ifstream f(a[1]);int n,m;if(!(f>>n>>m)){puts("no input");return 1;}int N=n*n,K=atoi(a[2]),od=c>3?atoi(a[3]):0;size_t cap=c>4?atoll(a[4]):60000000;if((N+63)/64>W){puts("W too small");return 1;}
  vector<double> y(N);double tot=0;for(double&x:y)f>>x,tot+=x;vector<int> ord(N);int k=0;
  if(od==0)for(int r=0;r<n;r++)for(int q=0;q<=2*r;q++)ord[r*r+q]=k++;      // from a corner
  else for(int r=n-1;r>=0;r--)for(int q=0;q<=2*r;q++)ord[r*r+q]=k++;      // from a side
  vector<A> M(m);vector<double> red(m);vector<vector<int>> at(N);
  for(int i=0;i<m;i++){int q;f>>q;M[i].fill(0);double s=0;int lo=N;while(q--){int x;f>>x;s+=y[x];int o=ord[x];lo=min(lo,o);M[i][o>>6]|=1ull<<(o&63);}if(s>1+1e-6){puts("bad weights");return 1;}red[i]=1-s;at[lo].push_back(i);}
  double lim=K-tot+1e-4;if(lim<0){printf("n=%d K=%d impossible by the weights alone\n",n,K);return 0;}
  unordered_map<A,float,H> cur,nx;A z;z.fill(0);cur[z]=0;size_t peak=0;double total=0;auto t0=chrono::steady_clock::now();
  for(int p=0;p<N;p++){int w=p>>6;u b=1ull<<(p&63);nx.clear();nx.reserve(cur.size()*2);
    for(auto it=cur.begin();it!=cur.end();it=cur.erase(it)){const A&s=it->first;if(s[w]&b){auto r=nx.emplace(*it);if(!r.second)r.first->second=min(r.first->second,it->second);continue;}
      for(int t:at[p]){double v=it->second+red[t];if(v>lim)continue;bool ok=true;for(int j=w;j<W&&ok;j++)ok=!(s[j]&M[t][j]);if(!ok)continue;A q=s;for(int j=w;j<W;j++)q[j]|=M[t][j];auto r=nx.emplace(q,(float)v);if(!r.second&&r.first->second>v)r.first->second=v;}}
    cur.swap(nx);peak=max(peak,cur.size());total+=cur.size();if(cur.size()>cap){printf("n=%d K=%d gave up at cell %d of %d with %zu states\n",n,K,p,N,cur.size());return 0;}
    if(cur.empty()){printf("n=%d K=%d order %d: IMPOSSIBLE (died at cell %d of %d, peak %zu states, loss allowed %.4f, %.0fs)\n",n,K,od,p,N,peak,lim,chrono::duration<double>(chrono::steady_clock::now()-t0).count());return 0;}}
  printf("n=%d K=%d order %d: POSSIBLE, loss %.4f of %.4f, peak %zu states, %.0fs\n",n,K,od,cur.begin()->second,lim,peak,chrono::duration<double>(chrono::steady_clock::now()-t0).count());}
