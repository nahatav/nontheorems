// Exhaustive check of WOWII 40, 84, 189, 199 over graph6 on stdin (n<=16).
// 40 (nontraceable only; traceable case is proved), 84 (only minimum degree 1 matters:
// path>=2rad-1 (Erdos-Saks-Sos) settles minimum degree >=2), 189, 199.
// "dump" argument prints every invariant for cross-validation.
#include <cstdio>
#include <cstring>
#include <vector>
#include <algorithm>
using namespace std; typedef unsigned u;
static int n; static u A[16], F; static inline int pc(u x){return __builtin_popcount(x);} static inline int lo(u x){return __builtin_ctz(x);}
static vector<unsigned char> fo,al; static vector<signed char> ed; static vector<u> en;
static long budget;
static int dfs(int v,u rest){ if(!rest) return 1; if(--budget<0) return -1; u c=A[v]&rest; 
  while(c){int b=-1,bd=99;for(u t=c;t;t&=t-1){int w=lo(t),d=pc(A[w]&rest);if(d<bd){bd=d;b=w;}} c&=~(1u<<b);int r=dfs(b,rest&~(1u<<b));if(r)return r;} return 0;}
static bool ham(){ budget=300; bool unk=false; for(int d=0;d<n&&!unk;d++)for(int v=0;v<n;v++)if(pc(A[v])==d){int r=dfs(v,F&~(1u<<v)); if(r==1)return true; if(r<0){unk=true;break;}}
  if(!unk) return false; fill(en.begin(),en.end(),0); for(int v=0;v<n;v++)en[1u<<v]=1u<<v;
  for(u m=1;m<=F;m++) for(u t=en[m];t;t&=t-1) for(u c=A[lo(t)]&~m;c;c&=c-1) en[m|(c&-c)]|=c&-c;
  return en[F]!=0;}
static int greedyCover(){u r=F;int k=0;while(r){int v=-1,bd=99;for(u t=r;t;t&=t-1){int d=pc(A[lo(t)]&r);if(d<bd){bd=d;v=lo(t);}}k++;r&=~(1u<<v);
  for(;;){u c=A[v]&r;if(!c)break;int b=-1;bd=99;for(u t=c;t;t&=t-1){int d=pc(A[lo(t)]&r);if(d<bd){bd=d;b=lo(t);}}v=b;r&=~(1u<<v);}}return k;}
static int cover(){vector<signed char> B((size_t)(F+1)*n,99);for(int v=0;v<n;v++)B[(size_t)(1u<<v)*n+v]=1;int best=99;
  for(u m=1;m<=F;m++)for(u t=m;t;t&=t-1){int v=lo(t),x=B[(size_t)m*n+v];if(x==99)continue;if(m==F){best=min(best,x);continue;}
    for(u c=F&~m;c;c&=c-1){int w=lo(c);signed char y=x+((A[v]>>w&1)?0:1);signed char&z=B[(size_t)(m|1u<<w)*n+w];if(y<z)z=y;}}return best;}
static int fF,bB,tT; static void sub(){ fo[0]=1;al[0]=0;ed[0]=0;fF=tT=bB=0;
  for(u m=1;m<=F;m++){int l=lo(m);u r=m&(m-1);int e=ed[r]+pc(A[l]&r);ed[m]=min(e,100);al[m]=max(al[r],(unsigned char)(1+al[r&~A[l]]));
    int k=pc(m);bool f=false;if(e<k)for(u t=m;t;t&=t-1){int v=lo(t);if(pc(A[v]&m)<=1){f=fo[m^(1u<<v)];break;}}
    fo[m]=f;if(f){fF=max(fF,k);if(e==k-1)tT=max(tT,k);}}
  for(u m=0;m<=F;m++)if(ed[m]==0)bB=max(bB,pc(m)+al[F&~m]);}
static bool conn(u m){if(!m)return true;u s=m&-m,f=s;while(f){u g=0;for(u t=f;t;t&=t-1)g|=A[lo(t)];f=g&m&~s;s|=f;}return s==m;}
static int kappa(){int k=n-1;for(u m=1;m<=F;m++){int r=n-pc(m);if(r<k&&!conn(m))k=r;}return k;}
static int rad,diam,mxEven; static void dist(){rad=99;diam=0;mxEven=0;for(int v=0;v<n;v++){u s=1u<<v,f=s;int d=0,ev=1;for(;;){u g=0;for(u t=f;t;t&=t-1)g|=A[lo(t)];f=g&~s;if(!f)break;s|=f;d++;if(!(d&1))ev+=pc(f);}rad=min(rad,d);diam=max(diam,d);mxEven=max(mxEven,ev);}}
int main(int c,char**v){bool dump=c>1&&!strcmp(v[1],"dump");char s[256];long N=0,NT=0,L=0,hit=0,t40=0,t84=0,t189=0,t199=0;
 while(fgets(s,256,stdin)){s[strcspn(s,"\r\n")]=0;if(!*s)continue;int k=s[0]-63;if(k!=n){n=k;F=(1u<<n)-1;fo.assign(F+1,0);al.assign(F+1,0);ed.assign(F+1,0);en.assign(F+1,0);}
  memset(A,0,sizeof A);int b=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,b++)if((s[1+b/6]-63)>>(5-b%6)&1){A[i]|=1u<<j;A[j]|=1u<<i;}
  N++;int d1=99,d2=99;for(int i=0;i<n;i++){int d=pc(A[i]);if(d<d1){d2=d1;d1=d;}else if(d<d2)d2=d;}
  if(dump){dist();sub();printf("%s %d %d %d %d %d %d %d %d %d\n",s,(int)ham(),cover(),fF,bB,tT,kappa(),rad,mxEven,d2);continue;}
  bool h=ham(),done=false;
  if(d1==1){L++;dist();if(diam+1<2*rad){sub();done=true;if(tT<2*rad){hit++;printf("HIT84 %s tree=%d rad=%d\n",s,tT,rad);}else if(tT==2*rad)t84++;}}
  if(h)continue;NT++;if(!done)sub();
  int need=2*fF-bB;if(greedyCover()>=need-1){int p=cover();if(p>=need){hit++;printf("HIT40 %s p=%d f=%d b=%d\n",s,p,fF,bB);}else if(p==need-1)t40++;}
  dist();if(mxEven<=1+d2){hit++;printf("HIT189 %s even=%d sigma=%d\n",s,mxEven,d2);}else if(mxEven==2+d2)t189++;
  if(tT-3<=d1){int k=kappa();if(tT-2<=k){hit++;printf("HIT199 %s tree=%d kappa=%d\n",s,tT,k);}else if(tT-3==k)t199++;}}
 if(!dump)printf("DONE graphs=%ld nontraceable=%ld withleaf=%ld hits=%ld tight40=%ld tight84=%ld near189=%ld near199=%ld\n",N,NT,L,hit,t40,t84,t189,t199);}
