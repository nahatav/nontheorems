// Toda primes of n: odd primes p with (p-1) | 4n and p does not divide n.
// Report n with fewer than two Toda primes, for n <= N.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static uint8_t *comp; static uint32_t *spf;
static int isprime(uint64_t x){ return x>=2 && !(comp[x>>3]>>(x&7)&1); }
int main(int argc,char**argv){
  uint64_t N=atoll(argv[1]), M=4*N+2;
  comp=calloc(M/8+1,1); comp[0]|=3;
  for(uint64_t i=2;i*i<=M;i++) if(!(comp[i>>3]>>(i&7)&1)) for(uint64_t j=i*i;j<=M;j+=i) comp[j>>3]|=1<<(j&7);
  spf=calloc(N+1,4);
  for(uint64_t i=2;i<=N;i++) if(!spf[i]) for(uint64_t j=i;j<=N;j+=i) if(!spf[j]) spf[j]=i;
  uint64_t bad=0, hist[3]={0};
  uint64_t pr[64]; int ex[64];
  for(uint64_t n=1;n<=N;n++){
    int c=0; if(n%3) c++; if(n%5) c++;
    if(c>=2){hist[2]++; continue;}
    // factor 4n
    int k=0; uint64_t m=n; int e2=2;
    while(m%2==0){m/=2;e2++;}
    pr[k]=2;ex[k]=e2;k++;
    while(m>1){uint64_t p=spf[m];int e=0;while(m%p==0){m/=p;e++;} pr[k]=p;ex[k]=e;k++;}
    // enumerate divisors d of 4n, skip d=2 and d=4 (p=3,5 handled)
    uint64_t divs[200000]; int nd=1; divs[0]=1;
    for(int i=0;i<k;i++){int cur=nd; uint64_t pp=1; for(int e=1;e<=ex[i];e++){pp*=pr[i]; for(int j=0;j<cur;j++) divs[nd++]=divs[j]*pp;}}
    for(int j=0;j<nd && c<2;j++){uint64_t d=divs[j]; if(d==2||d==4) continue; uint64_t p=d+1; if(p>2 && isprime(p) && n%p) c++;}
    hist[c<2?c:2]++;
    if(c<2){bad++; if(bad<=40) printf("n=%llu has %d Toda prime(s)\n",(unsigned long long)n,c);}
  }
  printf("N=%llu: zero=%llu one=%llu two+=%llu\n",(unsigned long long)N,(unsigned long long)hist[0],(unsigned long long)hist[1],(unsigned long long)hist[2]);
}
