// circ.cpp : all circulant graphs of order n: largest number of eigenvalues in (-1,0) against (n-1)/2
#include <bits/stdc++.h>
using namespace std;int main(int c,char**a){for(int n=atoi(a[1]);n<=atoi(a[2]);n++){int h=n/2;vector<vector<double>> C(h+1,vector<double>(h+1));for(int j=1;j<=h;j++)for(int s=1;s<=h;s++)C[j][s]=(2*s==n?1:2)*cos(2*M_PI*j*s/n);
  vector<double> L(h+1,0);int best=-1;unsigned arg=0,cur=0;for(unsigned g=0;g<(1u<<h);g++){if(g){int b=__builtin_ctz(g);double s=(cur>>b&1)?-1:1;cur^=1u<<b;for(int j=1;j<=h;j++)L[j]+=s*C[j][b+1];}int k=0;for(int j=1;j<=h;j++)if(L[j]>-1+1e-9&&L[j]<-1e-9)k+=2*j==n?1:2;if(k>best)best=k,arg=cur;}
  printf("n=%d best %d bound %.1f %s  {",n,best,(n-1)/2.0,2*best>n-1?"VIOLATES":2*best==n-1?"equal":"");for(int i=0;i<h;i++)if(arg>>i&1)printf(" %d",i+1);puts(" }");fflush(stdout);}}
