// WOWII 133 for connected C4-free graphs (feed nauty-geng -cf): path >= rad + (2m-3t)/n.
// In a C4-free graph N(v) induces a matching plus isolated vertices, so l(v)=deg(v)-tri(v).
#include <cstdio>
#include <cstring>
#include <algorithm>
using namespace std;typedef unsigned u;static int n;static u A[32],F;static int best,goal;
static inline int pc(u x){return __builtin_popcount(x);} static inline int lo(u x){return __builtin_ctz(x);}
static void ext(int v,u avail,int len){if(len>best)best=len;if(best>=goal)return;u c=A[v]&avail;u rest=avail&~A[v];for(;c&&best<goal;c&=c-1)ext(lo(c),rest,len+1);}
int main(int c,char**v){bool dump=c>1;char s[256];long N=0,hit=0,tight=0;
 while(fgets(s,256,stdin)){s[strcspn(s,"\r\n")]=0;if(!*s)continue;n=s[0]-63;F=n==32?~0u:(1u<<n)-1;memset(A,0,sizeof A);int b=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++,b++)if((s[1+b/6]-63)>>(5-b%6)&1){A[i]|=1u<<j;A[j]|=1u<<i;}
  N++;int m2=0,t6=0,rad=99;for(int i=0;i<n;i++){m2+=pc(A[i]);for(u t=A[i];t;t&=t-1)t6+=pc(A[i]&A[lo(t)]);
   u S=1u<<i,f=S;int d=0;for(;;){u g=0;for(u t=f;t;t&=t-1)g|=A[lo(t)];f=g&~S;if(!f)break;S|=f;d++;}rad=min(rad,d);}
  int suml=m2-t6/2;int need=rad+(suml+n-1)/n;best=0;goal=dump?99:need+1;
  for(int i=0;i<n&&best<goal;i++)ext(i,F&~(1u<<i),1);
  if(dump){printf("%s %d %d %d\n",s,best,rad,suml);continue;}
  if(best<need){hit++;printf("HIT133 %s path=%d rad=%d suml=%d\n",s,best,rad,suml);}else if(best==need)tight++;}
 if(!dump)printf("DONE graphs=%ld hits=%ld tight=%ld\n",N,hit,tight);}
