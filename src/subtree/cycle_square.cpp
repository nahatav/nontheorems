// Independent check of the Cameron-Mol counterexample C_22^2: N(H) = sum over vertex sets S of tau(H[S]),
// S(H) = sum |S| tau(H[S]) (Kirchhoff cofactor, long double LU, rounded). For toggled pair {0,d} only sets
// containing both 0 and d change, so N(H_d) = N(G) + sum_{S ∋ 0,d} (tau(H_d[S]) - tau(G[S])).
#include <bits/stdc++.h>
using namespace std; typedef __int128 L; int n;
static long long tau(const unsigned*A, unsigned S){int v[32],k=0;for(unsigned T=S;T;T&=T-1)v[k++]=__builtin_ctz(T);if(k==1)return 1;
 // connectivity
 unsigned seen=1u<<v[0],fr=seen;while(fr){unsigned nx=0;for(unsigned T=fr;T;T&=T-1)nx|=A[__builtin_ctz(T)]&S;nx&=~seen;seen|=nx;fr=nx;}if(seen!=S)return 0;
 long double M[32][32];int m=k-1;for(int i=0;i<m;i++)for(int j=0;j<m;j++)M[i][j]=i==j?(long double)__builtin_popcount(A[v[i]]&S):-(long double)(A[v[i]]>>v[j]&1);
 long double d=1;for(int i=0;i<m;i++){int p=i;for(int r=i+1;r<m;r++)if(fabsl(M[r][i])>fabsl(M[p][i]))p=r;if(p!=i){for(int c=0;c<m;c++)swap(M[i][c],M[p][c]);d=-d;}
  d*=M[i][i];for(int r=i+1;r<m;r++){long double f=M[r][i]/M[i][i];if(f!=0)for(int c=i+1;c<m;c++)M[r][c]-=f*M[i][c];}}
 return llroundl(d);}
string s(L x){bool g=x<0;if(g)x=-x;string r;do{r+=char('0'+x%10);x/=10;}while(x);if(g)r+='-';reverse(r.begin(),r.end());return r;}
int main(int c,char**v){n=atoi(v[1]);unsigned A[32]={0};for(int i=0;i<n;i++)for(int t=1;t<=2;t++){int j=(i+t)%n;A[i]|=1u<<j;A[j]|=1u<<i;}
 L N=0,S=0;unsigned full=(n==32)?~0u:((1u<<n)-1);
 #pragma omp parallel for schedule(dynamic,4096) reduction(+:N,S)
 for(long long X=1;X<=(long long)full;X++){long long t=tau(A,(unsigned)X);N+=t;S+=(L)t*__builtin_popcount((unsigned)X);}
 printf("n=%d N=%s S=%s\n",n,s(N).c_str(),s(S).c_str());
 for(int d=1;d<=n/2;d++){unsigned B[32];memcpy(B,A,sizeof B);B[0]^=1u<<d;B[d]^=1u<<0;unsigned R=full^1u^(1u<<d);L dN=0,dS=0;
  vector<unsigned> subs;for(unsigned U=R;;U=(U-1)&R){subs.push_back(U);if(!U)break;}
  #pragma omp parallel for schedule(dynamic,4096) reduction(+:dN,dS)
  for(long long i=0;i<(long long)subs.size();i++){unsigned X=subs[i]|1u|(1u<<d);long long t=tau(B,X)-tau(A,X);dN+=t;dS+=(L)t*__builtin_popcount(X);}
  L Nh=N+dN,Sh=S+dS;L D=N*Sh-S*Nh;printf("%d %s %s %s %s\n",d,s(Nh).c_str(),s(Sh).c_str(),s(D).c_str(),D>0?"RAISES":"lowers");fflush(stdout);}}
