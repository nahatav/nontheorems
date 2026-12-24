// arXiv 2612.00029 Conjecture 1: fewest connected vertex sets N over connected graphs with n vertices, c cut vertices is
// attained by chains only. Exact minimum of N over all CACTI (blocks = edges or cycles) by Pareto dynamic programming.
// Planted T: root counted in n, root counted as cut iff it has a branch. r = sets containing root, S = the other sets.
// Everything is increasing in r and S, so only Pareto-minimal states matter. Second-best values are not tracked.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <string>
using namespace std;typedef long long L;
struct P{L r,S;};struct Q{L A,F,B,D,W,S;};int M;
template<class V>V&at(vector<V>&v,int n,int c){return v[n*(M+2)+c];}
static bool put(vector<P>&v,P p){for(auto&q:v)if(q.r<=p.r&&q.S<=p.S)return false;v.erase(remove_if(v.begin(),v.end(),[&](const P&q){return p.r<=q.r&&p.S<=q.S;}),v.end());v.push_back(p);return true;}
static bool le(const Q&a,const Q&b){return a.A<=b.A&&a.F<=b.F&&a.B<=b.B&&a.D<=b.D&&a.W+a.S<=b.W+b.S;}
static void putq(vector<Q>&v,Q p){for(auto&q:v)if(le(q,p))return;v.erase(remove_if(v.begin(),v.end(),[&](const Q&q){return le(p,q);}),v.end());v.push_back(p);}
int main(int ac,char**av){M=atoi(av[1]);int sz=(M+2)*(M+2);
 vector<vector<P>>T(sz),B(sz),R(sz); // T planted; B single branch (n,c without root); R product of >=1 branches (n,c without root)
 vector<vector<vector<Q>>>C(M+1,vector<vector<Q>>(sz)); // C[k]: sequences of k planted graphs on a cycle, by (n,c)
 at(T,1,0).push_back({1,0});
 // increasing n: B at n uses T at <=n, R at n uses B<=n, T at n+1 uses R at n
 for(int n=1;n<M;n++){
  if(n>1)for(int c=0;c<=n;c++)if(c>=1)for(auto&p:at(R,n-1,c-1))put(at(T,n,c),p);
  for(int c=0;c<=n;c++)for(auto&p:at(T,n,c)){put(at(B,n,c),{1+p.r,p.S+p.r});putq(at(C[1],n,c),{1+p.r,p.r,1+p.r,1,p.r,p.S});}
  for(int k=2;k<=n;k++)for(int a=1;a<n;a++)for(int c=0;c<=n;c++)for(int d=0;d<=c;d++)for(auto&q:at(C[k-1],a,d))for(auto&p:at(T,n-a,c-d))
    putq(at(C[k],n,c),{q.A+q.F*p.r,q.F*p.r,1+q.B*p.r,q.A+q.D*p.r,q.W+p.r*q.B,q.S+p.S});
  for(int k=2;k<=n;k++)for(int c=0;c<=n;c++)for(auto&q:at(C[k],n,c))put(at(B,n,c),{q.D+q.F,q.S+q.W});
  for(int c=0;c<=n;c++){for(auto&p:at(B,n,c))put(at(R,n,c),p);for(int a=1;a<n;a++)for(int d=0;d<=c;d++)for(auto&p:at(B,a,d))for(auto&q:at(R,n-a,c-d))put(at(R,n,c),{p.r*q.r,p.S+q.S});}
  // whole graph: root it at a cut vertex (>=2 branches), N = r+S
  int V=n+1;for(int c=1;c<=V-2;c++){L best=1LL<<60;for(int a=1;a<n;a++)for(int d=0;d<=c-1;d++)for(auto&p:at(B,a,d))for(auto&q:at(R,n-a,c-1-d))best=min(best,p.r*q.r+p.S+q.S);
   L ch=1LL<<60;int ba=0,ties=0;for(int a=2;2*a<=V-c+2;a++){int b=V-c+2-a;L X=a*(a-1)/2,Y=b*(b-1)/2;L N=(L)(c-1)*(c-2)/2+2*c-1+(c+1)*(X+Y)+X*Y-(a==3)-(b==3);if(N<ch)ch=N,ba=a,ties=1;else if(N==ch)ties++;}
   if(best!=ch)printf("%s n=%d c=%d cactus=%lld chain=%lld\n",best<ch?"HIT":"BUG",V,c,best,ch);else if(V==atoi(av[1])||V==12)printf("ok n=%d c=%d N=%lld chain a=%d ties=%d\n",V,c,ch,ba,ties);}
  size_t t=0;for(auto&v:C)for(auto&w:v)t+=w.size();fprintf(stderr,"n=%d cycle-states=%zu\n",V,t);}
}
