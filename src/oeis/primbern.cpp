// A403965 / A403966: a(n) = n# * S(n), S(n) = sum_{k<n} k# B_k (B_1 = -1/2 or +1/2). Claim: squarefree.
// p | a(n) forces p > n, so each prime p needs only n < p. Works mod p^2 (p < 65536).
// usage: primbern LO HI PART PARTS ; prints every (sign, n, p) with p^2 | a(n)
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
typedef uint64_t u;typedef unsigned __int128 U;
static u inv(u a,u m){__int128 t=0,nt=1,r=m,nr=a%m;while(nr){__int128 q=r/nr,x=t-q*nt;t=nt;nt=x;x=r-q*nr;r=nr;nr=x;}return (u)(t<0?t+m:t);}
int main(int c,char**v){u lo=atoi(v[1]),hi=atoi(v[2]);int part=atoi(v[3]),parts=atoi(v[4]);
 std::vector<char> comp(hi+1,0);for(u i=2;i*i<=hi;i++)if(!comp[i])for(u j=i*i;j<=hi;j+=i)comp[j]=1;
 int id=0;long np=0;
 for(u p=lo;p<=hi;p++){if(p<3||comp[p])continue;if(id++%parts!=part)continue;np++;
  u m=p*p;int M=(p-1)/2;                       // even indices 2j <= p-2 -> j < M  (p-1 excluded)
  // f_j=1/(2j)!; t/2*coth(t/2) = C/Sh with C=sum (t/2)^2j/(2j)!, Sh=sum (t/2)^2j/(2j+1)!
  std::vector<u> fact(p),ifa(p);fact[0]=1;for(u i=1;i<p;i++)fact[i]=fact[i-1]*i%m;
  ifa[p-1]=inv(fact[p-1],m);for(u i=p-1;i>0;i--)ifa[i-1]=ifa[i]*i%m;
  u q=inv(4,m);std::vector<uint32_t> s(M+1),g(M+1);std::vector<u> cc(M+1);u w=1;
  for(int j=0;j<M;j++){cc[j]=w*ifa[2*j]%m;s[j]=(uint32_t)(w*ifa[2*j+1]%m);w=w*q%m;}
  // g = C/Sh, s[0]=1
  std::vector<uint32_t> sr(M+1);for(int j=0;j<M;j++)sr[M-1-j]=s[j];
  for(int j=0;j<M;j++){u lo32=0,hi32=0;const uint32_t*a=g.data(),*b=sr.data()+(M-1-j);
   for(int i=0;i<j;i++){u x=(u)a[i]*b[i];lo32+=(uint32_t)x;hi32+=x>>32;}
   u t=(u)((((U)hi32<<32)+lo32)%m);g[j]=(uint32_t)((cc[j]+m-t)%m);}
  // B_2j = g_j (2j)!
  u half=inv(2,m);u S[2]={(1+m-half)%m,(1+half)%m};u pr=1; // S(2)
  for(int sg=0;sg<2;sg++)if(S[sg]==0)printf("HIT sign %d n %d p %llu\n",sg?1:-1,2,(unsigned long long)p);
  for(u k=2;k+1<p;k++){if(!comp[k])pr=pr*k%m;if(k&1)continue;u b=(u)g[k/2]*fact[k]%m*pr%m;
   for(int sg=0;sg<2;sg++){S[sg]=(S[sg]+b)%m;if(S[sg]==0){printf("HIT sign %d n %llu p %llu\n",sg?1:-1,(unsigned long long)k+1,(unsigned long long)p);fflush(stdout);}}}
 }
 printf("done part %d primes %ld\n",part,np);}
