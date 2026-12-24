// A346607: uphi(n) - A344005(n) >= 0, uphi = prod(p^e-1), A344005(n) = least m >= 1 with n | m(m+1).   batch2 idem N
// A210186: least m > 1 dividing no P_i+P_j (i<j<=n), P_k = k-th primorial; claim prime and < n^2.        batch2 prim M
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <unordered_set>
#include <cstdint>
typedef int64_t L;
static L inv(L a,L m){L t=0,u=1,r=m,s=a%m;while(s){L q=r/s,x=t-q*u;t=u;u=x;x=r-q*s;r=s;s=x;}return t<0?t+m:t;}
int main(int c,char**v){L N=atoll(v[2]);
 std::vector<int> sp(N+1,0);std::vector<int> pr;for(L i=2;i<=N;i++){if(!sp[i]){sp[i]=i;pr.push_back(i);}for(int p:pr){if(p>sp[i]||p*i>N)break;sp[p*i]=p;}}
 if(!strcmp(v[1],"idem")){L bad=0,eq=0;double worst=0;L wn=0;
  for(L n=2;n<=N;n++){L q[12];int k=0;L x=n,u=1;while(x>1){int p=sp[x];L y=1;while(x%p==0){x/=p;y*=p;}q[k++]=y;u*=y-1;}
   L e[12];for(int i=0;i<k;i++){L M=n/q[i];e[i]=(L)((__int128)M*inv(M%q[i]?M%q[i]:1,q[i])%n);if(q[i]==1)e[i]=0;}
   L best=n-1;for(int s=1;s<(1<<k)-1;s++){L t=0;for(int i=0;i<k;i++)if(s>>i&1)t+=e[i];t%=n;/* t = 0 or 1 mod each */ if(t>1&&t-1<best)best=t-1;}
   if(n<=20)printf("%lld:%lld ",(long long)n,(long long)(u-best));
   if(best>u){if(bad++<10)printf("\nFAIL n=%lld least m=%lld uphi=%lld",(long long)n,(long long)best,(long long)u);}else if(best==u&&k>1)eq++;
   if(k>1&&(double)best/u>worst){worst=(double)best/u;wn=n;}}
  printf("\nidem N=%lld failures %lld, equality with 2+ primes %lld, worst ratio %.4f at %lld\n",(long long)N,(long long)bad,(long long)eq,worst,(long long)wn);
 }else{L rec=0;L prev=0;int comp=0,over=0;for(L m=2;m<=N;m++){ // Nm = least j with P_j = -P_i mod m, i<j ; a(n)=m for n in [rec, Nm)
   std::unordered_set<L> S;L P=1;L j=0;for(;;){P=P*(pr[j]%m)%m;j++;if(S.count((m-P)%m))break;S.insert(P);}
   if(j>rec){ // a(n)=m for n=max(rec,1)..j-1
    L a=rec?rec:1;if(m<40)printf("a(%lld..%lld)=%lld ",(long long)a,(long long)j-1,(long long)m);if(sp[m]!=m){comp++;printf("\nCOMPOSITE a(%lld..%lld)=%lld\n",(long long)a,(long long)j-1,(long long)m);}
    if(a>1&&m>=a*a){over++;printf("\nTOO BIG a(%lld)=%lld\n",(long long)a,(long long)m);}rec=j;prev=m;}}
  printf("\nprim M=%lld: a(n) known for n<%lld, last value %lld, composite %d, >=n^2 %d\n",(long long)N,(long long)rec,(long long)prev,comp,over);}
}
