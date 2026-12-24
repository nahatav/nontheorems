// greedy a N : A100113, squarefree EKG. Claim: a prime p (not 2,5,13,31) is preceded by 2p and followed by 3p.
// greedy b N : A352187. Smallest unused m with gcd(m,a(n-1))>1 and gcd(m,a(n-2))=1 (second condition dropped when impossible).
//   Claim 2: when a prime p appears, all smaller numbers have appeared.  Claim 3: a prime first divides 2p, followed by p, 3p.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <numeric>
int main(int c,char**v){bool A=v[1][0]=='a';long N=atol(v[2]),M=N*6;
 std::vector<int> sp(M+1,0),pr;for(long i=2;i<=M;i++){if(!sp[i]){sp[i]=i;pr.push_back(i);}for(int p:pr){if(p>sp[i]||p*i>M)break;sp[p*i]=p;}}
 std::vector<char> used(M+1,0),seenp(M+1,0);std::vector<int> ptr(M+1,1);
 if(A)for(int p:pr){if((long)p*p>M)break;for(long j=(long)p*p;j<=M;j+=(long)p*p)used[j]=1;}
 long x=1,y=2,z=0,low=1,bad=0,bad2=0,bad3=0,np=0,mx=2;used[1]=used[2]=1;seenp[2]=1;
 std::vector<long> h={1,2};long pend=0,pend3=0;
 for(long n=3;n<=N;n++){long best=0;
  for(int pass=0;pass<2&&!best;pass++){long t=y;while(t>1){int p=sp[t];while(t%p==0)t/=p;
    if(!A&&pass==0&&x%p==0)continue;
    long k=ptr[p];while(k*p<=M&&used[k*p])k++;ptr[p]=k;
    for(;k*p<=M;k++){long m=k*p;if(best&&m>=best)break;if(used[m])continue;if(!A&&pass==0&&std::gcd(m,x)>1)continue;best=m;break;}}
   if(A)break;}
  if(!best){printf("table too small at n=%ld\n",n);return 1;}
  if(pend){if(best!=3*pend){if(bad++<15)printf("A n=%ld prime %ld followed by %ld\n",n-1,pend,best);}pend=0;}
  if(pend3){if(best!=3*pend3&&bad3++<15)printf("claim3 n=%ld prime %ld followed by %ld\n",n-1,pend3,best);pend3=0;}
  if(sp[best]==best){np++;if(A){if(y!=2*best&&bad++<15)printf("A n=%ld prime %ld preceded by %ld\n",n,best,y);pend=best;}
   else{while(used[low])low++;if(low<best&&bad2++<15)printf("claim2 n=%ld prime %ld appears before %ld\n",n,best,low);}}
  if(!A){long t=best;while(t>1){int p=sp[t];while(t%p==0)t/=p;if(!seenp[p]){seenp[p]=1;if(best!=2L*p&&bad3++<15)printf("claim3 n=%ld prime %d first divides %ld\n",n,p,best);}}
   if(best%2==0&&sp[best/2]==best/2&&best>4)z=best/2; else if(z){if(best!=z){if(bad3++<15)printf("claim3 n=%ld after 2*%ld comes %ld\n",n,z,best);}else pend3=z;z=0;}}
  used[best]=1;x=y;y=best;if(best>mx)mx=best;if(n<=30)h.push_back(best);}
 for(long q:h)printf("%ld,",q);printf("\nN=%ld primes %ld exceptions A %ld, claim2 %ld, claim3 %ld, largest term %ld\n",N,np,bad,bad2,bad3,mx);}
