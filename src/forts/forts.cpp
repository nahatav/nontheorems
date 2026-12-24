// Minimal forts. mode "all": min count per n over graph6 input, report count<n/3.
// mode "join": input rooted at each vertex r; build two copies with roots adjacent, and report the smallest count/n.
#include <cstdio>
#include <cstring>
#include <vector>
#include <cstdlib>
typedef unsigned u;static std::vector<char> f;
static int cnt(int n,const u*A){u N=1u<<n;f.assign(N,0);int c=0; // f: 1 contains a fort
 for(u S=1;S<N;S++){bool sub=false;for(u x=S;x;x&=x-1)if(f[S&~(x&-x)]){sub=true;break;}if(sub){f[S]=1;continue;}
  bool ok=true;for(u x=(N-1)&~S;x;x&=x-1)if(__builtin_popcount(A[__builtin_ctz(x)]&S)==1){ok=false;break;}if(ok){f[S]=1;c++;}}return c;}
int main(int c,char**v){char s[99];long g=0,h=0;double best=9;char bs[99]="";int bc=0,br=0;bool J=!strcmp(v[1],"join");while(scanf("%98s",s)==1){int n=s[0]-63,p=0;u A[32]={0};for(int j=1;j<n;j++)for(int i=0;i<j;i++,p++)if((s[1+p/6]-63)>>(5-p%6)&1)A[i]|=1u<<j,A[j]|=1u<<i;
  for(int r=0;r<(J?n:1);r++){u B[32];int m=n;memcpy(B,A,sizeof B);if(J){for(int i=0;i<n;i++)B[i+n]=A[i]<<n;B[r]|=1u<<(n+r);B[n+r]|=1u<<r;m=2*n;}
   int k=cnt(m,B);g++;double q=(double)k/m;if(q<best){best=q;strcpy(bs,s);bc=k;br=r;}if(3*k<m&&h++<5)printf("HIT %s root %d n=%d forts=%d\n",s,r,m,k);}}
 printf("tested=%ld hits=%ld lowest ratio %.4f (%s root %d, %d forts)\n",g,h,best,bs,br,bc);}
