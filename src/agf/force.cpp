// graph6 on stdin (n<=64) -> "g6 Z lo hi Zp lo hi Zc lo hi Zt lo hi F2 lo hi pd lo hi ws lo hi oc lo hi" by enumerating all k-subsets, k=1,2,...; budget caps the work, then lo=k, hi=n.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <functional>
using namespace std;typedef unsigned long long U;static int n;static U A[64],F;
#define pc __builtin_popcountll
#define tz __builtin_ctzll
static U kf(U B,int k){bool c=true;while(c){c=false;for(U t=B;t;t&=t-1){U w=A[tz(t)]&~B;if(w&&pc(w)<=k){B|=w;c=true;}}}return B;}
static U comp(U M,U s){U r=s&-s,o=0;while(r!=o){U f=r&~o;o=r;for(;f;f&=f-1)r|=A[tz(f)]&M;}return r;}
static U psd(U B){bool c=true;while(c&&B!=F){c=false;U W=F&~B;while(W){U C=comp(F&~B,W&-W);W&=~C;for(U t=B;t;t&=t-1){U w=A[tz(t)]&C;if(w&&!(w&(w-1))){B|=w;c=true;break;}}if(c)break;}}return B;}
static bool conn(U S){return !S||comp(S,S)==S;}
static bool noiso(U S){for(U t=S;t;t&=t-1)if(!(A[tz(t)]&S))return false;return true;}
static U nbh(U S){U r=S;for(U t=S;t;t&=t-1)r|=A[tz(t)];return r;}
static bool wsp(U S){U W=F&~S;int lim=(pc(W)+1)/2;while(W){U C=comp(F&~S,W);if(pc(C)>lim)return false;W&=~C;}return true;}
template<class P>static void solve(const char*nm,int lb,long long bud,P ok){long long used=0;for(int k=lb;k<=n;k++){U s=k==64?~0ULL:(1ULL<<k)-1;while(1){if(ok(s)){printf(" %s %d %d",nm,k,k);return;}if(++used>bud){printf(" %s %d %d",nm,k,n);return;}
  U c=s&-s,r=s+c;if(!r)break;s=(((r^s)>>2)/c)|r;if(s&~F)break;}}printf(" %s %d %d",nm,n+1,n);}
int main(int c,char**v){static char b[4096];long long B=c>1?atoll(v[1]):3000000;while(fgets(b,4096,stdin)){b[strcspn(b,"\r\n")]=0;n=b[0]-63;if(n<1||n>62)continue;memset(A,0,sizeof A);int q=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,q++)if((b[1+q/6]-63)>>(5-q%6)&1)A[i]|=1ULL<<j,A[j]|=1ULL<<i;F=(1ULL<<n)-1;
 int d=64;for(int i=0;i<n;i++)if(pc(A[i])<d)d=pc(A[i]);if(d<1)d=1;printf("%s",b);
 solve("Z",d,B,[](U s){return kf(s,1)==F;});solve("Zp",d,B/4,[](U s){return psd(s)==F;});solve("Zc",d,B,[](U s){return conn(s)&&kf(s,1)==F;});solve("Zt",d<2?2:d,B,[](U s){return noiso(s)&&kf(s,1)==F;});
 solve("F2",1,B,[](U s){return kf(s,2)==F;});solve("pd",1,B,[](U s){return kf(nbh(s),1)==F;});solve("ws",1,B,wsp);solve("oc",1,B,[](U s){return nbh(s)==F&&conn(F&~s);});puts("");fflush(stdout);}}
