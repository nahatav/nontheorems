// Cameron-Mol on arbitrary graphs (graph6 on stdin): G is a counterexample if no added edge raises the mean subtree
// order. tau by Kirchhoff cofactor in long double; non-edges at distance 2 are tried first, stop at the first raise.
#include <bits/stdc++.h>
using namespace std; int n;
static long double tau(const unsigned*A, unsigned S){int v[32],k=0;for(unsigned T=S;T;T&=T-1)v[k++]=__builtin_ctz(T);if(k==1)return 1;
 unsigned seen=1u<<v[0],fr=seen;while(fr){unsigned nx=0;for(unsigned T=fr;T;T&=T-1)nx|=A[__builtin_ctz(T)]&S;nx&=~seen;seen|=nx;fr=nx;}if(seen!=S)return 0;
 long double M[32][32];int m=k-1;for(int i=0;i<m;i++)for(int j=0;j<m;j++)M[i][j]=i==j?(long double)__builtin_popcount(A[v[i]]&S):-(long double)(A[v[i]]>>v[j]&1);
 long double d=1;for(int i=0;i<m;i++){int p=i;for(int r=i+1;r<m;r++)if(fabsl(M[r][i])>fabsl(M[p][i]))p=r;if(p!=i){for(int c=0;c<m;c++)swap(M[i][c],M[p][c]);d=-d;}
  d*=M[i][i];for(int r=i+1;r<m;r++){long double f=M[r][i]/M[i][i];if(f!=0)for(int c=i+1;c<m;c++)M[r][c]-=f*M[i][c];}}
 return d;}
int main(){string s;long N_=0,bad=0;double worst=9;string ws;
 while(getline(cin,s)){n=s[0]-63;unsigned A[32]={0};int k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++)if((s[1+k/6]-63)>>(5-k%6)&1)A[i]|=1u<<j,A[j]|=1u<<i;
  unsigned full=(1u<<n)-1;vector<pair<int,int>>d2,far;for(int x=0;x<n;x++)for(int y=x+1;y<n;y++)if(!(A[x]>>y&1))((A[x]&A[y])?d2:far).push_back({x,y});
  if(d2.empty()&&far.empty())continue;N_++;
  long double N=0,S=0;for(unsigned X=1;X<=full;X++){long double t=tau(A,X);N+=t;S+=t*__builtin_popcount(X);}
  bool raise=false;double best=-9;
  for(auto*L:{&d2,&far})for(auto [x,y]:*L){if(raise)break;unsigned B[32];memcpy(B,A,sizeof B);B[x]|=1u<<y;B[y]|=1u<<x;unsigned R=full^(1u<<x)^(1u<<y);long double dN=0,dS=0;
   for(unsigned U=R;;U=(U-1)&R){unsigned X=U|1u<<x|1u<<y;long double t=tau(B,X)-tau(A,X);dN+=t;dS+=t*__builtin_popcount(X);if(!U)break;}
   long double mg=(S+dS)/(N+dN)-S/N;best=max(best,(double)mg);if(mg>1e-9)raise=true;}
  if(!raise){bad++;printf("COUNTEREXAMPLE %s mu=%.12Lf best=%.3e\n",s.c_str(),S/N,best);fflush(stdout);}
 }
 printf("graphs %ld counterexamples %ld\n",N_,bad);}
