// Filter: connected graphs (graph6) that contain an induced P4 (non-cographs) and have integral Laplacian spectrum (Jacobi, 1e-7).
#include <cstdio>
#include <cmath>
int main(){char s[99];long g=0,nc=0,k=0;while(scanf("%98s",s)==1){int n=s[0]-63,A[16]={0},p=0;g++;for(int j=1;j<n;j++)for(int i=0;i<j;i++,p++)if((s[1+p/6]-63)>>(5-p%6)&1)A[i]|=1<<j,A[j]|=1<<i;
 bool p4=false;for(int b=0;b<n&&!p4;b++)for(int c=0;c<n&&!p4;c++)if(A[b]>>c&1){int X=A[b]&~A[c]&~(1<<c),Y=A[c]&~A[b]&~(1<<b);for(int x=X;x;x&=x-1)if(Y&~A[__builtin_ctz(x)]){p4=true;break;}}
 if(!p4)continue;nc++;double M[16][16];for(int i=0;i<n;i++)for(int j=0;j<n;j++)M[i][j]=i==j?__builtin_popcount(A[i]):-(A[i]>>j&1);
 for(int it=0;it<40;it++){double off=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)off+=M[i][j]*M[i][j];if(off<1e-20)break;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){if(fabs(M[i][j])<1e-15)continue;double th=(M[j][j]-M[i][i])/(2*M[i][j]),t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1)),c=1/sqrt(t*t+1),q=t*c;
   for(int r=0;r<n;r++){double a=M[r][i],b=M[r][j];M[r][i]=c*a-q*b;M[r][j]=q*a+c*b;}for(int r=0;r<n;r++){double a=M[i][r],b=M[j][r];M[i][r]=c*a-q*b;M[j][r]=q*a+c*b;}}}
 bool ok=true;for(int i=0;i<n;i++)if(fabs(M[i][i]-round(M[i][i]))>1e-7)ok=false;if(ok){k++;puts(s);}}
 fprintf(stderr,"graphs=%ld noncographs=%ld laplacian-integral=%ld\n",g,nc,k);}
