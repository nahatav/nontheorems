// beam.cpp : beam search for partitions of T_n into few footprints. Cells are covered in a fixed order from one side towards the opposite corner;
// a partial tiling is ranked by (parts used) - (LP weight of the cells covered) + noise. usage: beam DUALFILE WIDTH SEED NOISE OUTPREFIX
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long u;const int W=32;  // n <= 45
struct St{array<u,W> b;float key;int par,k;};
int main(int c,char**a){ifstream f(a[1]);int n,m;if(!(f>>n>>m)){puts("no input");return 1;}int N=n*n,w=(N+63)/64;if(w>W)return 1;vector<double> y(N);for(double&x:y)f>>x;int B=atoi(a[2]);mt19937_64 g(atoi(a[3]));float nz=atof(a[4]);
  vector<int> ord(N);{int k=0;for(int r=n-1;r>=0;r--)for(int q=0;q<=2*r;q++)ord[r*r+q]=k++;}   // from the long side r = n-1 up to the apex
  vector<vector<int>> P(m);vector<vector<int>> at(N);vector<array<u,W>> M(m);vector<double> red(m);
  for(int i=0;i<m;i++){int k;f>>k;P[i].resize(k);double s=0;int lo=N;M[i].fill(0);for(int&x:P[i]){f>>x;s+=y[x];int o=ord[x];lo=min(lo,o);M[i][o>>6]|=1ull<<(o&63);}red[i]=1-s;at[lo].push_back(i);}
  vector<array<u,2>> z(N*1);array<u,W> zero;zero.fill(0);vector<u> Z(W);for(auto&x:Z)x=g()|1;
  vector<St> cur{{zero,0,-1,0}},nx;vector<vector<pair<int,int>>> hist;uniform_real_distribution<float> U(0,1);
  struct Cd{float key;int par,t;};vector<Cd> cd;
  for(int p=0;p<N;p++){cd.clear();for(int i=0;i<(int)cur.size();i++){auto&s=cur[i];if(s.b[p>>6]>>(p&63)&1){cd.push_back({s.key,i,-1});continue;}
      for(int t:at[p]){bool ok=true;for(int j=p>>6;j<w&&ok;j++)ok=!(s.b[j]&M[t][j]);if(ok)cd.push_back({(float)(s.key+red[t]),i,t});}}
    if(cd.empty()){printf("n=%d dead end at cell %d\n",n,p);return 0;}
    vector<pair<float,int>> o(cd.size());for(size_t i=0;i<cd.size();i++)o[i]={cd[i].key+nz*U(g),(int)i};
    size_t keep=min<size_t>(o.size(),B*2);if(keep<o.size())nth_element(o.begin(),o.begin()+keep,o.end());o.resize(keep);sort(o.begin(),o.end());
    nx.clear();unordered_set<u> seen;seen.reserve(B*2);vector<pair<int,int>> h;
    for(auto&q:o){if((int)nx.size()>=B)break;Cd&d=cd[q.second];St s=cur[d.par];if(d.t>=0){for(int j=p>>6;j<w;j++)s.b[j]|=M[d.t][j];s.k++;}s.key=d.key;u hh=0;for(int j=p>>6;j<w;j++)hh=(hh^s.b[j])*Z[j%W],hh^=hh>>29;if(!seen.insert(hh).second)continue;nx.push_back(s);h.push_back({d.par,d.t});}
    cur.swap(nx);hist.push_back(move(h));}
  int bi=0;for(int i=0;i<(int)cur.size();i++)if(cur[i].k<cur[bi].k)bi=i;int k=cur[bi].k,conj=(n*n+2*n+10+7)/8;vector<int> S;int i=bi;for(int p=N-1;p>=0;p--){auto q=hist[p][i];if(q.second>=0)S.push_back(q.second);i=q.first;}
  printf("n=%d seed %s: %d parts, conjecture %d%s\n",n,a[3],k,conj,k<conj?"   <== BELOW":"");string fn=string(a[5])+"/T"+to_string(n)+"_"+to_string(k)+".txt";ofstream o(fn);o<<n<<"\n";for(int t:S){for(int x:P[t]){int r=(int)floor(sqrt((double)x)+1e-9);o<<r<<" "<<x-r*r<<" ";}o<<"\n";}}
