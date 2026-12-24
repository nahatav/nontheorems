// E = { k : k is not x^2 + y^2 + a^5, all >= 0 }.   sq2fifth CLO CHI : chunks of 2^30 numbers, prints the elements of E.
// Sieve with a <= 63 (63^5 < 2^30), then test the survivors with larger a by factoring k - a^5.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <cstdint>
typedef uint64_t u;typedef int64_t L;
static const int B=30;static const L S=1LL<<B;static std::vector<int> pr;
static L isq(L n){L r=(L)sqrtl((long double)n);while(r*r>n)r--;while((r+1)*(r+1)<=n)r++;return r;}
static bool two(L n){if(n==0)return true;while(n%2==0)n/=2;if(n%4==3)return false;
 for(int p:pr){if((L)p*p>n)break;if(n%p==0){int e=0;while(n%p==0){n/=p;e++;}if(p%4==3&&(e&1))return false;if(n%4==3)return false;}}
 return n==1||n%4==1;}
static void fill(std::vector<u>&b,L lo){std::fill(b.begin(),b.end(),0);L hi=lo+S-1;if(hi<0)return;L X=isq(hi);
 for(L x=0;2*x*x<=hi;x++){L r=lo-x*x,y=x;if(r>0){L s=isq(r);if(s*s<r)s++;if(s>y)y=s;}L v=x*x+y*y-lo;for(;v<S;v+=2*y+1,y++)b[v>>6]|=1ULL<<(v&63);}(void)X;}
int main(int c,char**v){L a0=atoll(v[1]),a1=atoll(v[2]);const L W=S/64;{std::vector<char> s(1000001,0);for(L i=2;i<=1000000;i++)if(!s[i]){pr.push_back(i);for(L j=i*i;j<=1000000;j+=i)s[j]=1;}}
 std::vector<u> P(W),Q(W),R(4096);if(a0>0)fill(P,(a0-1)*S);else std::fill(P.begin(),P.end(),0);
 for(L ch=a0;ch<a1;ch++){fill(Q,ch*S);L surv=0,kept=0;
  for(L b=0;b<W;b+=4096){for(L i=0;i<4096;i++)R[i]=Q[b+i];
   for(L a=1;a<64;a++){L f=a*a*a*a*a,ws=f>>6;int bs=f&63;
    auto g=[&](L i)->u{return i>=0?Q[i]:P[W+i];};L i0=b-ws;
    if(i0-1>=0){const u*q=&Q[i0];if(bs)for(L i=0;i<4096;i++)R[i]|=q[i]<<bs|q[i-1]>>(64-bs);else for(L i=0;i<4096;i++)R[i]|=q[i];}
    else for(L i=0;i<4096;i++){u w=g(i0+i)<<bs;if(bs&&i0+i-1>=-W)w|=g(i0+i-1)>>(64-bs);R[i]|=w;}}
   for(L i=0;i<4096;i++){u m=~R[i];while(m){int t=__builtin_ctzll(m);m&=m-1;L k=ch*S+((b+i)<<6)+t;surv++;bool ok=false;
     for(L a=64;!ok&&a*a*a*a*a<=k;a++)ok=two(k-a*a*a*a*a);if(!ok){kept++;printf("%lld\n",(long long)k);}}}}
  fprintf(stderr,"chunk %lld survivors %lld kept %lld\n",(long long)ch,(long long)surv,(long long)kept);fflush(stdout);std::swap(P,Q);}}
