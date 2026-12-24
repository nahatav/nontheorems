// arXiv 2506.03620 Conj 1.4/1.5: 13/66 <= pi(a,b)/pi(ab-a-b) <= 1/2 for coprime 3<=a<b. pi(a,b)=primes <= ab-a-b of the form ax+by.
// n is representable iff n>=kb where k=n*b^-1 mod a. Counts by prefix sums over each residue class mod a.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <numeric>
#include <algorithm>
using namespace std;int main(int c,char**v){int a0=atoi(v[1]),a1=atoi(v[2]);long L=atol(v[3]);vector<char>s(L+1,1);s[0]=s[1]=0;for(long i=2;i*i<=L;i++)if(s[i])for(long j=i*i;j<=L;j+=i)s[j]=0;
 vector<int>pi(L+1);for(long i=1;i<=L;i++)pi[i]=pi[i-1]+s[i];double lo=9,hi=0;int la=0,lb=0,ha=0,hb=0;long t=0,bad=0;
 for(int a=a0;a<=a1;a++){vector<int>P(L+1);for(long i=0;i<=L;i++)P[i]=(i>=a?P[i-a]:0)+s[i];
  for(long b=a+1;a*b-a-b<=L;b++){if(gcd((long)a,b)>1)continue;long S=a*b-a-b;long n=0;for(long k=0;k<a;k++){long x=k*b;if(x>S)break;long top=S-((S-x)%a);n+=P[top]-(x>=a?P[x-a]:0);}
   t++;long q=pi[S];double r=(double)n/q;if(r<lo)lo=r,la=a,lb=b;if(r>hi&&!(a==3&&b==5))hi=r,ha=a,hb=b;if((66*n<13*q)||(2*n>q)||(66*n==13*q&&!(a==3&&b==166))||(2*n==q&&!(a==3&&b==5)))if(bad++<5)printf("HIT a=%d b=%ld n=%ld pi=%ld\n",a,b,n,q);}}
 printf("a %d-%d: pairs=%ld hits=%ld low %.5f (%d,%d) high %.5f (%d,%d)\n",a0,a1,t,bad,lo,la,lb,hi,ha,hb);}
