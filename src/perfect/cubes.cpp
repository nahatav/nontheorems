// All x >= y >= z >= 0 with x^3+y^3+z^3 = N, for N = 2^(p-1)(2^p-1).  usage: cubes p threads   (p <= 31, so everything fits in 64 bits)
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#include <mutex>
typedef long long ll;
ll rt(ll n){ll r=cbrtl((long double)n);while(r*r*r>n)r--;while((r+1)*(r+1)*(r+1)<=n)r++;return r;}
int main(int c,char**v){int p=atoi(v[1]),T=atoi(v[2]);ll N=(1LL<<(p-1))*((1LL<<p)-1),top=rt(N),lo=rt(N/3);if(p>31)return 1;
  bool ok[63]={};for(ll a=0;a<63;a++)for(ll b=0;b<63;b++)ok[(a*a*a+b*b*b)%63]=1;
  std::atomic<ll> nx(lo),used(0);std::mutex m;int found=0;std::vector<std::thread> t;
  for(int i=0;i<T;i++)t.emplace_back([&]{ll x;while((x=nx++)<=top){ll M=N-x*x*x;if(!ok[M%63])continue;used++;ll a=std::min(x,rt(M)),b=0,A=a*a*a,B=0;
    while(a>=b){ll s=A+B;if(s==M){std::lock_guard<std::mutex> g(m);printf("%lld^3 + %lld^3 + %lld^3\n",x,a,b);found++;}
      if(s>M){A-=3*a*a-3*a+1;a--;}else{B+=3*b*b+3*b+1;b++;}}}});
  for(auto&h:t)h.join();printf("p=%d N=%lld: %d representations, largest term %lld to %lld, %lld values tested\n",p,N,found,lo,top,(ll)used);}
