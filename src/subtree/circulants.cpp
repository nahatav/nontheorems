// Cameron-Mol over circulants: for each n, every connection set C ⊆ {1..n/2} up to multiplication by units,
// connected and not complete; the graph is a counterexample if no added chord {0,d} (d ∉ C) raises the mean
// subtree order. tau by Kirchhoff cofactor in long double (dense graphs have more than 2^63 trees, so no rounding
// to integers); the margin mu(G+e) - mu(G) is reported, and |margin| < 1e-9 counts as a tie for an exact recheck.
#include <bits/stdc++.h>
using namespace std; typedef __int128 L; int n;
static long double tau(const unsigned*A, unsigned S){int v[32],k=0;for(unsigned T=S;T;T&=T-1)v[k++]=__builtin_ctz(T);if(k==1)return 1;
 unsigned seen=1u<<v[0],fr=seen;while(fr){unsigned nx=0;for(unsigned T=fr;T;T&=T-1)nx|=A[__builtin_ctz(T)]&S;nx&=~seen;seen|=nx;fr=nx;}if(seen!=S)return 0;
 long double M[32][32];int m=k-1;for(int i=0;i<m;i++)for(int j=0;j<m;j++)M[i][j]=i==j?(long double)__builtin_popcount(A[v[i]]&S):-(long double)(A[v[i]]>>v[j]&1);
 long double d=1;for(int i=0;i<m;i++){int p=i;for(int r=i+1;r<m;r++)if(fabsl(M[r][i])>fabsl(M[p][i]))p=r;if(p!=i){for(int c=0;c<m;c++)swap(M[i][c],M[p][c]);d=-d;}
  d*=M[i][i];for(int r=i+1;r<m;r++){long double f=M[r][i]/M[i][i];if(f!=0)for(int c=i+1;c<m;c++)M[r][c]-=f*M[i][c];}}
 return d;}
string s(L x){bool g=x<0;if(g)x=-x;string r;do{r+=char('0'+x%10);x/=10;}while(x);if(g)r+='-';reverse(r.begin(),r.end());return r;}
int red(int x){x%=n;if(x<0)x+=n;return min(x,n-x);}
int main(int c,char**v){n=atoi(v[1]);int h=n/2;vector<int>units;for(int u=1;u<n;u++)if(__gcd(u,n)==1)units.push_back(u);
 long tested=0,found=0;unsigned full=(1u<<n)-1;
 for(unsigned C=1;C<(1u<<h);C++){ // bit d-1 <-> distance d
  bool canon=true;for(int u:units){unsigned D=0;for(int d=1;d<=h;d++)if(C>>(d-1)&1)D|=1u<<(red(u*d)-1);if(D<C){canon=false;break;}}if(!canon)continue;
  int g=n;for(int d=1;d<=h;d++)if(C>>(d-1)&1)g=__gcd(g,d);if(g!=1)continue;if(C==(1u<<h)-1)continue;
  unsigned A[32]={0};for(int i=0;i<n;i++)for(int d=1;d<=h;d++)if(C>>(d-1)&1){int j=(i+d)%n;A[i]|=1u<<j;A[j]|=1u<<i;}
  // order candidate chords: smallest missing distance first
  vector<int>miss;for(int d=1;d<=h;d++)if(!(C>>(d-1)&1))miss.push_back(d);
  long double N=0,S=0;
  #pragma omp parallel for schedule(dynamic,8192) reduction(+:N,S)
  for(long long X=1;X<=(long long)full;X++){long double t=tau(A,(unsigned)X);N+=t;S+=t*__builtin_popcount((unsigned)X);}
  tested++;bool raise=false;string rec;
  for(int d:miss){unsigned B[32];memcpy(B,A,sizeof B);B[0]^=1u<<d;B[d]^=1u;unsigned R=full^1u^(1u<<d);long double dN=0,dS=0;
   vector<unsigned>subs;for(unsigned U=R;;U=(U-1)&R){subs.push_back(U);if(!U)break;}
   #pragma omp parallel for schedule(dynamic,8192) reduction(+:dN,dS)
   for(long long i=0;i<(long long)subs.size();i++){unsigned X=subs[i]|1u|(1u<<d);long double t=tau(B,X)-tau(A,X);dN+=t;dS+=t*__builtin_popcount(X);}
   long double mg=(S+dS)/(N+dN)-S/N;char b[64];snprintf(b,64," %d:%.3Le",d,mg);rec+=b;if(mg>-1e-9){if(mg<1e-9)rec+="(TIE)";else{raise=true;break;}}}
  string cs;for(int d=1;d<=h;d++)if(C>>(d-1)&1)cs+=to_string(d)+",";
  if(!raise){found++;printf("COUNTEREXAMPLE n=%d C={%s} N=%.6Le mu=%.12Lf%s\n",n,cs.c_str(),N,S/N,rec.c_str());fflush(stdout);}
 }
 printf("n=%d circulants=%ld counterexamples=%ld\n",n,tested,found);fflush(stdout);}
