// Erdos 699 and the Erdos-Szekeres strengthening: list all (n,i,j), 2<=i<j<=n/2, with no prime p>i
// dividing both C(n,i) and C(n,j). (i=1 is trivially fine.) A 699 counterexample is such a triple where
// p=i also fails. Kummer: for p>i, p|C(n,i) iff n mod p<i. A prime in (n-i,n] settles every j.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;typedef unsigned u;typedef unsigned long long U;
static bool divs(u n,u j,u p){while(j){if(j%p>n%p)return true;j/=p;n/=p;}return false;}
int main(int c,char**v){u L=atoi(v[1]),H=atoi(v[2]);vector<u> sp(H+1,0);
 for(U i=2;i<=H;i++)if(!sp[i]){sp[i]=i;for(U k=i*i;k<=H;k+=i)if(!sp[k])sp[k]=i;}
 long exc=0,cex=0;int maxi=0;
 #pragma omp parallel for schedule(dynamic,20000) reduction(+:exc,cex)
 for(u n=max(L,6u);n<=H;n++){vector<pair<u,pair<u,u>>> P;u g=0;while(sp[n-g]!=n-g)g++;
  for(u i=1;i<=g&&i<n/2;i++){u r=i-1,x=n-r;while(x>1){u p=sp[x],q=1;while(x%p==0){x/=p;q*=p;}if(p>i)P.push_back({p,{q,r}});}
   P.erase(remove_if(P.begin(),P.end(),[&](auto&a){return a.first<=i;}),P.end());if(i<2)continue;
   u q=1,s=0;double bc=1e18;for(auto&a:P){double k=(a.second.second+1.0)/a.second.first;if(k<bc){bc=k;q=a.second.first;s=a.second.second;}}
   for(U b=0;b<=n/2;b+=q)for(u e=0;e<=(q==1?0:s);e++){u j=b+e;if(j<=i||j>n/2)continue;bool ok=true;for(auto&a:P)if(divs(n,j,a.first)){ok=false;break;}
     if(ok){exc++;bool pr=sp[i]==i;bool save=pr&&divs(n,i,i)&&divs(n,j,i);if(!save)cex++;
      #pragma omp critical
      {printf("%s n=%u i=%u j=%u\n",save?"EXC":"HIT699",n,i,j);fflush(stdout);}}}}}
 printf("DONE range=%u..%u strict_exceptions=%ld counterexamples699=%ld\n",L,H,exc,cex);}
