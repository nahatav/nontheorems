// interlacing of P_{G-v} and P_G (stronger than real-rootedness) for every graph6 line on stdin. y=x^2; Hermite (Hankel) form must be positive semidefinite.
#include <bits/stdc++.h>
using namespace std;typedef long double D;
D eig(vector<vector<D>>&B){int d=B.size();for(int it=0;it<40;it++){D o=0;for(int i=0;i<d;i++)for(int j=i+1;j<d;j++){o+=B[i][j]*B[i][j];if(fabsl(B[i][j])<1e-22L)continue;D th=(B[j][j]-B[i][i])/(2*B[i][j]),t=(th>=0?1:-1)/(fabsl(th)+sqrtl(th*th+1)),C=1/sqrtl(t*t+1),S=t*C;for(int k=0;k<d;k++){D a=B[k][i],b=B[k][j];B[k][i]=C*a-S*b;B[k][j]=S*a+C*b;}for(int k=0;k<d;k++){D a=B[i][k],b=B[j][k];B[i][k]=C*a-S*b;B[j][k]=S*a+C*b;}}if(o<1e-36L)break;}D mn=9;for(int i=0;i<d;i++)mn=min(mn,B[i][i]);return mn;}
int main(int c,char**v){string s;long N=0,bad=0;D worst=1;string ws;const D T[]={0,0,1.0L/3,2.0L/15,17.0L/315,62.0L/2835,1382.0L/155925};
 while(getline(cin,s)){int n=s[0]-63,k=0;vector<int>A(n);for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++)if((s[1+k/6]-63)>>(5-k%6)&1)A[i]|=1<<j,A[j]|=1<<i;
  int M=1<<n;static vector<int>P;P.assign((size_t)M*n,0);vector<D>H(M,0),w(M,0);   // P[S][e]: paths from min(S) through S ending at e
  for(int i=0;i<n;i++)P[(1<<i)*n+i]=1;
  for(int S=1;S<M;S++){int m=__builtin_ctz(S),h=__builtin_popcount(S);for(int e=m;e<n;e++){int x=P[S*n+e];if(!x)continue;if(h>=4&&h%2==0&&A[e]>>m&1)H[S]+=x;int R=A[e]&~S&~((1<<m)-1);while(R){int f=__builtin_ctz(R);R&=R-1;P[(S|1<<f)*n+f]+=x;}}
   if(H[S]!=0)H[S]*=T[h/2];}                       // each cycle met twice: gives 2 t_|S| * #cycles
  w[0]=1;vector<D>co(n/2+1,0);co[0]=1;
  for(int S=1;S<M;S++){int h=__builtin_popcount(S);if(h&1)continue;int m=__builtin_ctz(S),R=S^(1<<m);D r=0;for(int U=A[m]&R;U;U&=U-1)r-=w[R^(U&-U)];for(int Q=R;Q;Q=(Q-1)&R){D q=H[Q|1<<m];if(q!=0)r-=q*w[R^Q];}w[S]=r;co[h/2]+=(h/2&1?-r:r);}
  N++;for(int v0=0;v0<n;v0++){vector<D>cv(n/2+1,0);cv[0]=1;for(int S=1;S<M;S++){int h=__builtin_popcount(S);if((h&1)||(S>>v0&1))continue;cv[h/2]+=(h/2&1?-w[S]:w[S]);}
   int K=n/2+1;vector<D>m(2*K+1);for(int k=0;k<=2*K;k++){D r=k<=n/2?(k&1?-cv[k]:cv[k]):0;for(int i=1;i<=k&&i<=n/2;i++)r-=(i&1?-co[i]:co[i])*m[k-i];m[k]=r;}   // sum m_k x^(-2k) = x P_{G-v}/P_G
   for(int o=0;o<2;o++){int d=o?n/2:(n+1)/2;if(m[1]<1e-15L)continue;vector<vector<D>>B(d,vector<D>(d));bool neg=0;for(int i=0;i<d;i++)if(m[2*i+o]<=0)neg=1;
    D mn;if(neg)mn=-1;else{for(int i=0;i<d;i++)for(int j=0;j<d;j++)B[i][j]=m[i+j+o]/sqrtl(m[2*i+o]*m[2*j+o]);mn=eig(B);}
    if(mn<worst)worst=mn,ws=s+" v"+to_string(v0);if(mn<-1e-11L&&++bad<=6)printf("NOT INTERLACING %s v=%d min %.3Le\n",s.c_str(),v0,mn);}}}
 printf("graphs %ld bad %ld worst %.3Le %s\n",N,bad,worst,ws.c_str());}
