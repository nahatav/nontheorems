// outerem.cpp : conjecture of Lee, Alikhani, Lau, Kocay (arXiv 1207.2977): every maximal outerplanar graph of prime order p is k-edge-magic iff k = 2 (mod p).
// "only if" is a counting identity (2*sum of labels = p*c); the open part is existence for k = 2: labels 2..2p-2 on the 2p-3 edges, all vertex sums equal mod p.
// Residues used: 0, 1, p-1 once, all others twice. Random residues on the p-3 chords + common sum c fix the outer (odd) cycle uniquely; accept if the multiset fits.
// usage: outerem p TRIES [SAMPLE]   prints, per graph up to symmetry, the edges with labels 2..2p-2 (checked by verify/check_outerem.py)
#include <bits/stdc++.h>
using namespace std;typedef vector<pair<int,int>> T;static int p;
static void gen(int a,int b,T&cur,vector<pair<int,int>>&todo,set<T>&out,size_t cap){ // triangulate intervals
  if(b-a<2){if(todo.empty()){T s=cur;sort(s.begin(),s.end());T best;for(int r=0;r<p;r++)for(int f=0;f<2;f++){T t;for(auto&e:s){int x=(e.first+r)%p,y=(e.second+r)%p;if(f)x=(p-x)%p,y=(p-y)%p;if(x>y)swap(x,y);t.push_back({x,y});}sort(t.begin(),t.end());if(best.empty()||t<best)best=t;}out.insert(best);return;}
    auto q=todo.back();todo.pop_back();gen(q.first,q.second,cur,todo,out,cap);todo.push_back(q);return;}
  for(int m=a+1;m<b;m++){size_t c0=cur.size();if(m-a>1)cur.push_back({a,m});if(b-m>1)cur.push_back({m,b});todo.push_back({m,b});gen(a,m,cur,todo,out,cap);todo.pop_back();cur.resize(c0);}}
int main(int c,char**a){p=atoi(a[1]);long long tries=atoll(a[2]);int sample=c>3?atoi(a[3]):0;mt19937_64 R(7);set<T> S;
  if(!sample){T cur;vector<pair<int,int>> td;gen(0,p-1,cur,td,S,0);}
  else while((int)S.size()<sample){T t;function<void(int,int)> f=[&](int x,int y){if(y-x<2)return;int m=x+1+R()%(y-x-1);if(m-x>1)t.push_back({x,m});if(y-m>1)t.push_back({m,y});f(x,m);f(m,y);};f(0,p-1);sort(t.begin(),t.end());S.insert(t);}
  vector<int> pool;for(int l=2;l<=2*p-2;l++)pool.push_back(l%p);int inv2=(p+1)/2,fail=0;long long worst=0;
  for(auto&t:S){bool ok=false;long long k;for(k=0;k<tries&&!ok;k++){for(int i=0;i<p-3;i++)swap(pool[i],pool[i+R()%(2*p-3-i)]);vector<int> s(p,0);for(int i=0;i<p-3;i++)s[t[i].first]+=pool[i],s[t[i].second]+=pool[i];
      int need[64]={0};for(int i=p-3;i<2*p-3;i++)need[pool[i]]++;int alt=0;for(int i=0;i<p;i++)alt+=(i%2?-1:1)*(-s[i]);alt=((alt%p)+p)%p; // x[i-1]+x[i]=c-s[i], x[i]= edge (i,i+1)
      for(int C=0;C<p&&!ok;C++){ // x[p-1]: sum over i of (-1)^i (C-s[i]) = 2*x[p-1]  (p odd)
        vector<int> x(p);x[p-1]=(long long)(C+alt)%p*inv2%p;int cnt[64]={0};bool g=++cnt[x[p-1]]<=need[x[p-1]];int pr=x[p-1];for(int i=0;i<p-1&&g;i++){x[i]=(((C-s[i]-pr)%p)+p)%p;pr=x[i];g=++cnt[pr]<=need[pr];}
        if(!g||(x[p-2]+x[p-1]+s[p-1]-C)%p)continue;ok=true;bool used[64]={0};auto lab=[&](int r){int l=r<2?r+p:r;if(l<=p-1||l>=p){if(used[r])l=r+p;used[r]=true;}return l;};
        for(int i=0;i<p-3;i++)printf("%d-%d:%d ",t[i].first,t[i].second,lab(pool[i]));for(int i=0;i<p;i++)printf("%d-%d:%d ",i,(i+1)%p,lab(x[i]));puts("");}}
    worst=max(worst,k);if(!ok){fail++;printf("NONE FOUND");for(auto&e:t)printf(" %d-%d",e.first,e.second);puts("");}}
  fprintf(stderr,"p=%d: %zu graphs, no labelling found for %d (most tries used %lld)\n",p,S.size(),fail,worst);}
