// N2b on every graph6 input: LE - 2(n-alpha) < -1e-7 is a hit. LE = 2*max_k(S_k - k*2m/n). Jacobi eigenvalues.
#include <cstdio>
#include <cmath>
#include <algorithm>
int main(){char s[99];long g=0,h=0,z=0;double lo=9;while(scanf("%98s",s)==1){int n=s[0]-63,A[16]={0},p=0,m=0;g++;for(int j=1;j<n;j++)for(int i=0;i<j;i++,p++)if((s[1+p/6]-63)>>(5-p%6)&1)A[i]|=1<<j,A[j]|=1<<i,m++;
 static char al[1<<12];al[0]=0;for(int x=1;x<1<<n;x++){int v=__builtin_ctz(x);al[x]=std::max(al[x&(x-1)],(char)(1+al[x&(x-1)&~A[v]]));}
 double M[16][16];for(int i=0;i<n;i++)for(int j=0;j<n;j++)M[i][j]=i==j?__builtin_popcount(A[i]):-(A[i]>>j&1);
 for(int it=0;it<40;it++){double off=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)off+=M[i][j]*M[i][j];if(off<1e-19)break;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){if(fabs(M[i][j])<1e-15)continue;double th=(M[j][j]-M[i][i])/(2*M[i][j]),t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1)),c=1/sqrt(t*t+1),q=t*c;
   for(int r=0;r<n;r++){double a=M[r][i],b=M[r][j];M[r][i]=c*a-q*b;M[r][j]=q*a+c*b;}for(int r=0;r<n;r++){double a=M[i][r],b=M[j][r];M[i][r]=c*a-q*b;M[j][r]=q*a+c*b;}}}
 double LE=0;for(int i=0;i<n;i++)LE+=fabs(M[i][i]-2.0*m/n);double d=LE-2*(n-al[(1<<n)-1]);if(d<-1e-7){if(h++<5)printf("HIT %s %.6f\n",s,d);}else if(d<1e-7)z++;else lo=std::min(lo,d);}
 printf("DONE %ld hits %ld equal %ld next %.5f\n",g,h,z,lo);}
