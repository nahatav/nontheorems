// Segmented sieve of phi and sigma.  phisig LO HI PART PARTS
//  A050498: phi(n)=phi(n+6)=phi(n+12)=phi(n+18); claim n = 0 mod 6.  Prints "AP n" for n != 0 mod 6, counts the rest.
//  A011774: nonprime k | sigma(k)+phi(k); claim: every such k > 1 is Zumkeller.  Prints "Z k" (tested afterwards).
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
typedef uint64_t u;
int main(int c,char**v){u lo=strtoull(v[1],0,10),hi=strtoull(v[2],0,10);int part=atoi(v[3]),parts=atoi(v[4]);
 setvbuf(stdout,0,_IOLBF,1<<12);const u S=1<<19;std::vector<uint32_t> pr;{u R=1;while(R*R<hi+64)R++;std::vector<char> s(R+1,0);for(u i=2;i<=R;i++)if(!s[i]){pr.push_back(i);for(u j=i*i;j<=R;j+=i)s[j]=1;}}
 std::vector<u> ph(S+18),sg(S+18),pd(S+18);u cnt=0,first=0;u id=0;
 for(u L=lo;L<hi;L+=S,id++){if(id%parts!=(u)part)continue;u N=S+18;
  for(u i=0;i<N;i++)ph[i]=sg[i]=pd[i]=1;
  for(uint32_t p:pr){if((u)p*p>=L+N)break;u k=(L+p-1)/p;for(u j=k*p-L;j<N;j+=p,k++){u q=p,s=1+(u)p,f=p-1,t=k;while(t%p==0){t/=p;q*=p;s=s*p+1;f*=p;}ph[j]*=f;sg[j]*=s;pd[j]*=q;}}
  for(u i=0;i<N;i++){u n=L+i;if(pd[i]!=n){u q=n/pd[i];ph[i]*=q-1;sg[i]*=q+1;}}
  for(u i=0;i<S;i++){u n=L+i;if(n>=hi)break;if(ph[i]==ph[i+6]&&ph[i]==ph[i+12]&&ph[i]==ph[i+18]){if(n%6)printf("AP %llu\n",(unsigned long long)n);else cnt++;}
   if((sg[i]+ph[i])%n==0&&sg[i]!=n+1&&n>1)printf("Z %llu\n",(unsigned long long)n);}
 }
 printf("count %llu\n",(unsigned long long)cnt);}
