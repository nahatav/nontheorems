// graph6 on stdin (connected graphs, n<=11). WOWII 232 325 397c 412b(bipartite part) 412d 415b 415c 418b 436c by subset enumeration.
// "-v": print all values per graph (validation). Otherwise prints violations (first 5 per statement) and counts, and near misses.
#include <cstdio>
#include <cstring>
#include <vector>
#include <algorithm>
using namespace std;typedef unsigned U;
#define pc __builtin_popcount
#define lo __builtin_ctz
int main(int c,char**v){bool V=c>1;char s[64];const char*nm[]={"232","325","397c","412b","412d","415b","415c","418b","436c"};long bad[9]={},eq[9]={},N=0;
 vector<U> nb(2048);vector<char> in(2048),al(2048);
 while(scanf("%63s",s)==1){int n=s[0]-63,p=0;U A[11]={};for(int j=0;j<n;j++)for(int i=0;i<j;i++,p++)if((s[1+p/6]-63)>>(5-p%6)&1){A[i]|=1u<<j;A[j]|=1u<<i;}
  N++;U F=(1u<<n)-1,M=F+1;int d[11],D[11][11],e[11],R=99,X=0;for(int i=0;i<n;i++)d[i]=pc(A[i]);
  for(int i=0;i<n;i++){U q=1u<<i,f=q;int k=0;D[i][i]=0;while(f){U g=0;for(U t=f;t;t&=t-1)g|=A[lo(t)];g&=~q;if(!g)break;k++;for(U t=g;t;t&=t-1)D[i][lo(t)]=k;q|=g;f=g;}e[i]=k;R=min(R,k);X=max(X,k);}
  nb[0]=0;in[0]=1;al[0]=0;int gt=99,g2=99,id=99,a2=0,bc=-99,bs=0;U H=0;
  for(U S=1;S<M;S++){int l=lo(S);U T=S&(S-1);nb[S]=nb[T]|A[l];in[S]=in[T]&&!(A[l]&T);al[S]=max((int)al[T],1+al[T&~A[l]]);int k=pc(S);
   if(nb[S]==F&&k<gt)gt=k;if(in[S]&&(nb[S]|S)==F&&k<id)id=k;
   if(in[S]){int x=k-pc(nb[S]);if(x>bc||(x==bc&&k>bs)){bc=x;bs=k;H=S;}else if(x==bc&&k==bs)H|=S;}
   if(k<g2){bool o=1;for(U t=F&~S;t&&o;t&=t-1)o=pc(A[lo(t)]&S)>=2;if(o)g2=k;}
   if(k>a2){bool o=1;for(U t=S;t&&o;t&=t-1)o=pc(A[lo(t)]&S)<=1;if(o)a2=k;}}
  if(bc<=0){int x=0;if(bc<0||(bc==0&&bs==0)){H=0;} (void)x;}                 // the empty set is critical when the maximum difference is 0
  U A2=0,B2=0,P=0,mn=0;int dl=99;for(int i=0;i<n;i++)dl=min(dl,d[i]);for(int i=0;i<n;i++){if(d[i]==2)A2|=1u<<i;if(d[i]<=2)B2|=1u<<i;if(d[i]==1)P|=1u<<i;if(d[i]==dl)mn|=1u<<i;}
  auto comps=[&](U S,int&big){int k=0;big=0;while(S){U q=S&-S,f=q;while(f){U g=nb[f]&S&~q;q|=g;f=g;}S&=~q;k++;big=max(big,pc(q));}return k;};
  auto ep=[&](U S){int k=0;for(U t=F&~S;t;t&=t-1)k+=pc(A[lo(t)]&S)==1;return k;};auto iso=[&](U S){int k=0;for(U t=S;t;t&=t-1)k+=!(A[lo(t)]&S);return k;};
  auto edg=[&](U S){int k=0;for(U t=S;t;t&=t-1)k+=pc(A[lo(t)]&S);return k/2;};
  bool bip=1;for(int i=0;i<n;i++)for(U t=A[i];t;t&=t-1)if((D[0][i]^D[0][lo(t)])%2==0)bip=0;
  int m[9];for(int&x:m)x=99;int big;   // m = slack, violation when < 0
  {int eb=0;for(int i=0;i<n;i++)if(e[i]!=X){int q=99;for(int j=0;j<n;j++)if(e[j]==X)q=min(q,D[i][j]);eb=max(eb,q);}m[0]=2*gt-R-eb;}
  {int q=99;for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(!(A[i]>>j&1))q=min(q,pc((F&~A[i]&~(1u<<i))|(F&~A[j]&~(1u<<j))));
   if(q<99&&q<=1+comps(nb[A2]|A2,big)){int lo_=99,hi=0;for(U S=1;S<M;S++)if(nb[S]==F){bool o=1;for(U t=S;t&&o;t&=t-1)o=nb[S&~(t&-t)]!=F;if(o){int k=pc(S);lo_=min(lo_,k);hi=max(hi,k);}}m[1]=lo_-hi;}}
  {U W[11];for(int i=0;i<n;i++)W[i]=nb[A[i]]|A[i]|1u<<i;int g=99;for(U S=1;S<M;S++)if(pc(S)<g){U q=0;for(U t=S;t;t&=t-1)q|=W[lo(t)];if(q==F)g=pc(S);}m[2]=n-pc(nb[P])+g-g2;}
  if(bip){comps(nb[P],big);m[3]=pc(H)-big-al[A2];m[4]=pc(H)-gt;}
  m[5]=pc(H)-(ep(A2)-1)*iso(B2);m[6]=pc(H)-(ep(B2)-1)*iso(B2);
  {int a=al[F&~mn],E=edg(nb[mn]);if(V||id>a+E){vector<U> en(M,0);for(int i=0;i<n;i++)en[1u<<i]=1u<<i;vector<char> pa(M,0);for(U S=1;S<M;S++){for(U t=S;t;t&=t-1){int x=lo(t);if(en[S&~(1u<<x)]&A[x])en[S]|=1u<<x;}pa[S]=en[S]!=0;}
    vector<int> pp(M,99);pp[0]=0;for(U S=1;S<M;S++)for(U T=S;T;T=(T-1)&S)if((T&(S&-S))&&pa[T])pp[S]=min(pp[S],1+pp[S&~T]);m[7]=a+E*pp[F]-id;}}
  {int q[11];for(int i=0;i<n;i++)q[i]=n-1-d[i];sort(q,q+n,[](int a,int b){return a>b;});int wp=0;for(int k=1;k<=n;k++)if(q[k-1]+1>=k)wp=k;
   vector<int> h(d,d+n);int k=0;while(find(h.begin(),h.end(),0)==h.end()){sort(h.rbegin(),h.rend());int t=h[0];h.erase(h.begin());k++;for(int j=0;j<t;j++)h[j]--;}
   U Dm=0;for(int i=0;i<n;i++)for(U t=A[i];t;t&=t-1){U a=A[lo(t)]|1u<<lo(t);if(!(a&~(A[i]|1u<<i)))Dm|=1u<<i;}int dd=0;for(U t=Dm;t;t&=t-1)dd=max(dd,pc(A[lo(t)]&Dm));m[8]=k*wp+dd-a2;}
  if(V){printf("%s gt=%d g2=%d i=%d a2=%d H=%u bip=%d",s,gt,g2,id,a2,H,bip);for(int i=0;i<9;i++)printf(" %d",m[i]);puts("");continue;}
  for(int i=0;i<9;i++)if(m[i]<0){if(bad[i]++<3)printf("VIOLATION %s %s slack %d\n",nm[i],s,m[i]);}else eq[i]+=m[i]==0;}
 if(!V){printf("graphs %ld |",N);for(int i=0;i<9;i++)printf(" %s: bad %ld tight %ld |",nm[i],bad[i],eq[i]);puts("");}}
