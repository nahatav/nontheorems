// arXiv 1002.1744 Conj. 3.5 (Oneto, Tamone): every numerical semigroup has s_m >= c + d - e.
// s_m: the element s_i with i largest such that nu(s_i) > nu(s_{i+1}) (nu then never decreases); 0 if nu never decreases.
// e multiplicity, c conductor, d largest element of S below c. All semigroups of genus <= G by the generator tree.
// Also checks the paper's theorem s_m = s~ + d whenever s~ >= d' (s~ = max{s in S: s <= d, s - l not in S}, l = c-1-d), as a test of the code.
// usage: sm G threads
#include <bits/stdc++.h>
#include <thread>
#include <mutex>
typedef unsigned long long u64; typedef unsigned __int128 u128;
int G; std::mutex mx; long long cnt[40],bad[40],thm[40],thmbad[40];
inline bool in(u64 gaps,int x){return x<0?false:(x>=64||!((gaps>>x)&1));}
inline u128 rev(u128 S){u128 r=0;for(int i=0;i<128;i++)if((S>>i)&1)r|=(u128)1<<(127-i);return r;}
inline int pc(u128 x){return __builtin_popcountll((u64)x)+__builtin_popcountll((u64)(x>>64));}
inline int nuof(u128 S,u128 Rv,int s){u128 T=Rv>>(127-s);return pc(S&T);}        // #{x in [0,s]: x in S, s-x in S}
inline bool isgen(u64 gaps,int x){u128 S=(~(u128)0^(u128)gaps)&~(u128)1;            // x in S, not a sum of two nonzero elements
  if(!((S>>x)&1))return false;u128 lo=S&((((u128)1)<<x)-1);u128 Rv=rev(lo);return pc(lo&(Rv>>(127-x)))==0;}
void check(u64 gaps,int g,int F,long long*lc){
  int c=F+1,e=1;while(!in(gaps,e))e++;int d=0;for(int x=c-1;x>0;x--)if(in(gaps,x)){d=x;break;}
  // nu(s) = s + 1 - 2g is increasing from 2c - 1 on, so elements up to 2c - 1 (<= 127) are enough.
  int top=2*c-1; static thread_local std::vector<int> el,nu; el.clear();nu.clear();
  u128 S=~(u128)0^(u128)gaps, Rv=rev(S);
  for(int s=0;s<=top;s++)if(in(gaps,s)){el.push_back(s);nu.push_back(nuof(S,Rv,s));}
  int sm=0;for(size_t i=0;i+1<el.size();i++)if(nu[i]>nu[i+1])sm=el[i];
  lc[0]++; if(sm<c+d-e){lc[1]++;std::lock_guard<std::mutex>L(mx);printf("COUNTEREXAMPLE genus %d e=%d c=%d d=%d s_m=%d gaps:",g,e,c,d,sm);for(int x=0;x<64;x++)if(gaps>>x&1)printf(" %d",x);printf("\n");fflush(stdout);}
  // theorem check
  int l=c-1-d; if(d>0){int cp=0;for(int x=d;x>0;x--)if(in(gaps,x)&&!in(gaps,x-1)){cp=x;break;}
    int dp=-1;if(cp>0)for(int x=cp-1;x>=0;x--)if(in(gaps,x)){dp=x;break;}
    int st=-1;for(int x=d;x>=0;x--)if(in(gaps,x)&&!in(gaps,x-l)){st=x;break;}
    if(st>=0&&dp>=0&&st>=dp){lc[2]++;if(sm!=st+d){lc[3]++;}}}}
void dfs(u64 gaps,int g,int F,long long*lc){
  check(gaps,g,F,lc+4*g); if(g==G)return;
  for(int x=std::max(F+1,1);x<64&&x<=2*(g+1)-1;x++){ if(!isgen(gaps,x))continue;
    dfs(gaps|((u64)1<<x),g+1,x,lc);}}
int main(int ac,char**av){G=atoi(av[1]);int T=atoi(av[2]);
  // split work: all semigroups of genus 8 are roots handed out to threads; smaller genera counted once
  std::vector<std::tuple<u64,int,int>> roots;long long small[160]={0};
  std::function<void(u64,int,int)> col=[&](u64 gp,int g,int F){ if(g==8){roots.push_back({gp,g,F});return;} check(gp,g,F,small+4*g);
    for(int x=std::max(F+1,1);x<64&&x<=2*(g+1)-1;x++)if(isgen(gp,x))col(gp|((u64)1<<x),g+1,x);};
  col(0,0,-1); std::atomic<size_t> nx(0); std::vector<std::vector<long long>> loc(T,std::vector<long long>(160,0)); std::vector<std::thread> th;
  for(int t=0;t<T;t++)th.emplace_back([&,t]{size_t i;while((i=nx++)<roots.size()){auto[gp,g,F]=roots[i];dfs(gp,g,F,loc[t].data());}});
  for(auto&h:th)h.join();
  for(int g=0;g<=G;g++){long long a=small[4*g],b=small[4*g+1],c2=small[4*g+2],d2=small[4*g+3];for(auto&v:loc){a+=v[4*g];b+=v[4*g+1];c2+=v[4*g+2];d2+=v[4*g+3];}
    printf("genus %2d: %lld semigroups, %lld counterexamples; theorem s_m = s~+d checked %lld, disagreements %lld\n",g,a,b,c2,d2);}}
