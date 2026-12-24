// foldx.cpp : partitions of T_n into K footprints invariant under the 120-degree rotation, from the output of fold.py.
// Exact while no state is dropped: a state is discarded only when its loss exceeds K - LP + 1e-4. If more than CAP states survive, the CAP best are kept and
// the run is only a heuristic (reported as "truncated"). Rebuilds the tiling when the history fits. usage: foldx FILE K CAP [OUTFILE]
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long u;const int W=7;typedef array<u,W> A;
struct S{A b;float l;unsigned par;int t;};
static u hs(const A&a){u h=0;for(u x:a){h=(h^x)*0x9E3779B97F4A7C15ull;h^=h>>31;}return h;}
int main(int c,char**a){ifstream f(a[1]);int n,N,m;double lp;if(!(f>>n>>N>>m>>lp)){puts("no input");return 1;}int K=atoi(a[2]);size_t cap=atoll(a[3]);if(N>64*W){puts("W");return 1;}
  vector<pair<int,int>> cell(N);for(auto&q:cell)f>>q.first>>q.second;vector<A> M(m);vector<float> L(m);vector<int> mu(m);vector<vector<int>> at(N),pc(m);
  for(int i=0;i<m;i++){int k;f>>mu[i]>>L[i]>>k;M[i].fill(0);int lo=N;while(k--){int x;f>>x;pc[i].push_back(x);lo=min(lo,x);M[i][x>>6]|=1ull<<(x&63);}at[lo].push_back(i);}
  double lim=K-lp+1e-4;if(lim<0){printf("n=%d K=%d: impossible by the weights\n",n,K);return 0;}bool hist=c>4;vector<vector<pair<unsigned,int>>> H;
  size_t hard=cap*2+1000;size_t ts=1;while(ts<hard*2)ts<<=1;vector<unsigned> tab(ts,0);vector<S> cur,nx;A z;z.fill(0);cur.push_back({z,0,0,-1});size_t peak=1;bool tr=false;auto t0=chrono::steady_clock::now();
  for(int p=0;p<N;p++){nx.clear();fill(tab.begin(),tab.end(),0);float thr=lim;int w=p>>6;u bit=1ull<<(p&63);
    auto put=[&](const A&b,float l,unsigned par,int t){if(l>thr)return;size_t h=hs(b)&(ts-1);while(tab[h]){S&s=nx[tab[h]-1];if(s.b==b){if(l<s.l)s.l=l,s.par=par,s.t=t;return;}h=(h+1)&(ts-1);}nx.push_back({b,l,par,t});tab[h]=nx.size();
      if(nx.size()>=hard){tr=true;nth_element(nx.begin(),nx.begin()+cap,nx.end(),[](const S&x,const S&y){return x.l<y.l;});thr=min(thr,nx[cap].l);nx.resize(cap);fill(tab.begin(),tab.end(),0);for(size_t i=0;i<nx.size();i++){size_t h=hs(nx[i].b)&(ts-1);while(tab[h])h=(h+1)&(ts-1);tab[h]=i+1;}}};
    for(size_t i=0;i<cur.size();i++){const S&s=cur[i];if(s.b[w]&bit){put(s.b,s.l,i,-1);continue;}for(int t:at[p]){float l=s.l+L[t];if(l>thr)continue;bool ok=true;for(int j=w;j<W&&ok;j++)ok=!(s.b[j]&M[t][j]);if(!ok)continue;A q=s.b;for(int j=w;j<W;j++)q[j]|=M[t][j];put(q,l,i,t);}}
    if(nx.size()>cap){tr=true;nth_element(nx.begin(),nx.begin()+cap,nx.end(),[](const S&x,const S&y){return x.l<y.l;});nx.resize(cap);}
    cur.swap(nx);peak=max(peak,cur.size());double el=chrono::duration<double>(chrono::steady_clock::now()-t0).count();
    if(cur.empty()){printf("n=%d K=%d symmetric: %s (cell %d of %d, peak %zu, loss allowed %.4f, %.0fs)\n",n,K,tr?"not found, truncated":"IMPOSSIBLE",p,N,peak,lim,el);return 0;}
    if(hist){H.emplace_back();for(auto&s:cur)H.back().push_back({s.par,s.t});}}
  printf("n=%d K=%d symmetric: FOUND, loss %.4f of %.4f, peak %zu%s, %.0fs\n",n,K,cur[0].l,lim,peak,tr?" (truncated)":"",chrono::duration<double>(chrono::steady_clock::now()-t0).count());
  if(hist){unsigned i=0;int k=0;ofstream o(a[4]);o<<n<<"\n";for(int p=N-1;p>=0;p--){auto q=H[p][i];if(q.second>=0){k+=mu[q.second];o<<mu[q.second];for(int x:pc[q.second])o<<" "<<cell[x].first<<" "<<cell[x].second;o<<"\n";}i=q.first;}printf("parts %d, written\n",k);}}
