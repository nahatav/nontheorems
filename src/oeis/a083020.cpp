// OEIS A083020 conjecture: 3^(3^n) + 2 is squarefree for every n >= 0.
// For each prime q, v_n = 3^(3^n) mod q^2 satisfies v_{n+1} = v_n^3, so walk n = 0..N and report any n with v_n == -2 (mod q^2).
// usage: a083020 qmax N threads
#include <bits/stdc++.h>
#include <thread>
#include <mutex>
typedef unsigned long long u64; typedef unsigned __int128 u128;
int main(int c,char**v){u64 Q=atoll(v[1]);int N=atoi(v[2]),T=atoi(v[3]);std::vector<char>comp(Q+1,0);std::vector<u64>pr;
  for(u64 i=2;i<=Q;i++){if(!comp[i]){pr.push_back(i);for(u64 j=i*i;j<=Q;j+=i)comp[j]=1;}}
  std::atomic<size_t>nx(0);std::mutex m;std::atomic<long> hits(0);std::vector<std::thread>th;
  for(int t=0;t<T;t++)th.emplace_back([&]{size_t i;while((i=nx++)<pr.size()){u64 q=pr[i];if(q<5)continue;u64 M=q*q,target=M-2,x=3%M;
    for(int n=0;n<=N;n++){ if(x==target){std::lock_guard<std::mutex>L(m);printf("HIT q=%llu n=%d: q^2 divides 3^(3^%d)+2\n",q,n,n);fflush(stdout);hits++;}
      x=(u64)((u128)x*x%M*x%M);}}});
  for(auto&h:th)h.join();printf("done: primes 5..%llu, n = 0..%d, %ld hits\n",Q,N,(long)hits);}
