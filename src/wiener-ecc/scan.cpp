// arXiv 2103.02307. Conj 4.1: W-ecc does not increase when an edge is contracted. Conj 4.3: radius >= 4 implies W-ecc <= that of the path, equality only for the path. stdin graph6.
#include <bits/stdc++.h>
using namespace std;struct S{int n;unsigned A[32];};
int f(const S&g,int&rad){int W=0,e=0;rad=99;for(int v=0;v<g.n;v++){unsigned s=1u<<v,F=s;int d=0;while(1){unsigned x=0;for(unsigned T=F;T;T&=T-1)x|=g.A[__builtin_ctz(T)];x&=~s;if(!x)break;d++;W+=d*__builtin_popcount(x);s|=x;F=x;}e+=d;rad=min(rad,d);}return W/2-e;}
int main(int c,char**v){bool con=atoi(v[1]);string s;long N=0,b1=0,b3=0,r4=0,t=0;while(getline(cin,s)){if(s[0]==':'){puts("need graph6 input");return 1;}S g;g.n=s[0]-63;memset(g.A,0,sizeof g.A);int k=0,m=0;for(int j=1;j<g.n;j++)for(int i=0;i<j;i++,k++)if((s[1+k/6]-63)>>(5-k%6)&1)g.A[i]|=1u<<j,g.A[j]|=1u<<i,m++;N++;int rad,x=f(g,rad),n=g.n;
 if(rad>=4){r4++;S P;P.n=n;memset(P.A,0,sizeof P.A);for(int i=0;i+1<n;i++)P.A[i]|=2u<<i,P.A[i+1]|=1u<<i;int r;int p=f(P,r),mx=0;for(int i=0;i<n;i++)mx=max(mx,__builtin_popcount(g.A[i]));bool path=m==n-1&&mx<=2;if(x>p||(x==p&&!path)){if(b3++<5)printf("4.3 FAILS %s %d vs %d\n",s.c_str(),x,p);}}
 if(con)for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)if(g.A[a]>>b&1){S h;h.n=n-1;memset(h.A,0,sizeof h.A);auto id=[&](int y){return y==b?a:y>b?y-1:y;};for(int i=0;i<n;i++)for(int j=0;j<n;j++)if((g.A[i]>>j&1)&&id(i)!=id(j))h.A[id(i)]|=1u<<id(j);int r;t++;if(f(h,r)>x&&b1++<5)printf("4.1 FAILS %s edge %d %d\n",s.c_str(),a,b);}}
 printf("graphs %ld contractions %ld bad %ld | radius>=4: %ld bad %ld\n",N,t,b1,r4,b3);}
