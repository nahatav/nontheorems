// arXiv 1310.5634 Conj. 11: max over n x n 0/1 matrices B of per(B) per(J-B) (= permanent of a bipartite tournament),
// conjectured = (n+1)/2 * D_{(n+1)/2} * ((n-1)/2)!^3 for odd n > 7.  Simulated annealing.  usage: bipt n seconds seed
#include <bits/stdc++.h>
typedef long long ll; typedef unsigned __int128 u128;
int n;
ll per(const std::vector<int>&rows){ // Ryser with Gray code; rows[i] = bitmask of row i, returns exact permanent
  std::vector<ll> s(n,0); ll tot=0; int N=1<<n;
  for(int g=1,prev=0;g<N;g++){int cur=g^(g>>1),bit=__builtin_ctz(cur^prev),add=(cur>>bit)&1;prev=cur;
    for(int i=0;i<n;i++) if(rows[i]>>bit&1) s[i]+= add?1:-1;
    ll p=1; for(int i=0;i<n&&p;i++) p*=s[i]; tot+= (__builtin_popcount(cur)&1)? -p:p;}
  return (n&1)? -tot:tot;}
u128 f(const std::vector<int>&B,ll&a,ll&b){std::vector<int>C(n);for(int i=0;i<n;i++)C[i]=((1<<n)-1)^B[i];a=per(B);b=per(C);return (u128)a*b;}
std::string s128(u128 x){std::string r;do{r+=char('0'+x%10);x/=10;}while(x);std::reverse(r.begin(),r.end());return r;}
int main(int c,char**v){n=atoi(v[1]);double T=atof(v[2]);std::mt19937_64 R(atoi(v[3]));
  ll D[20]={1,0};for(int i=2;i<20;i++)D[i]=(i-1)*(D[i-1]+D[i-2]);ll fq=1;for(int i=2;i<=(n-1)/2;i++)fq*=i;
  u128 conj=(u128)((n+1)/2)*D[(n+1)/2]*fq*fq*fq; printf("n=%d conjectured value %s\n",n,s128(conj).c_str());fflush(stdout);
  u128 best=0;auto t0=std::chrono::steady_clock::now();int restarts=0;
  while(std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count()<T){restarts++;
    std::vector<int>B(n);for(auto&r:B)r=R()&((1<<n)-1);ll a,b;u128 cur=f(B,a,b);
    auto score=[&](ll a,ll b){return log((double)a+1)+log((double)b+1);};double sc=score(a,b);
    double temp=2.0;for(int it=0;it<400000;it++){int i=R()%n,j=R()%n;B[i]^=1<<j;ll a2,b2;u128 v2=f(B,a2,b2);double s2=score(a2,b2);
      if(s2>=sc||std::uniform_real_distribution<double>(0,1)(R)<exp((s2-sc)/temp)){sc=s2;cur=v2;
        if(cur>best){best=cur;printf("best %s = %lld * %lld  (restart %d) rows",s128(best).c_str(),a2,b2,restarts);for(int r:B)printf(" %d",r);printf("%s\n",best>conj?"  ABOVE CONJECTURE":"");fflush(stdout);}}
      else B[i]^=1<<j; temp*=0.99997; if(temp<0.02)temp=0.02;}}
  printf("done n=%d best %s conj %s restarts %d\n",n,s128(best).c_str(),s128(conj).c_str(),restarts);}
