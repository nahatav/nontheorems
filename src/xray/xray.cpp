// xray.cpp : Davis-Schroeder Conjecture 4.17 (arXiv 2606.21532). A partition lambda of n is "complete" if every nondecreasing
// sequence s_0<=..<=s_{n-1} of shape lambda with s_0+..+s_{t-1} >= t(t-1) (equality at t=n) is {x+phi(x)} for a permutation phi of Z_n.
// usage: xray IRR WORKERS WORKER part part ...   (IRR=1 skips sequences with a tight proper prefix, which split into smaller ones)
//        xray brute N   : compares the solver with all N! permutations, over all shapes
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef vector<pair<int,int>> Seq;
static int n,mult_[128];static u64 nodes;static int phi_[64];
static bool solve(u64 R,u64 C,u64 S){           // free rows, free columns, sums with copies left (sums < 64, so n <= 32)
  if(!R)return true;nodes++;
  int best=99,line=-1;bool col=false;u64 opt=0;
  for(u64 r=R;r;r&=r-1){int x=__builtin_ctzll(r);u64 o=(S>>x)&C;int k=__builtin_popcountll(o);if(k<best){best=k;line=x;opt=o;col=false;if(k<=1)goto go;}}
  for(u64 c=C;c;c&=c-1){int y=__builtin_ctzll(c);u64 o=(S>>y)&R;int k=__builtin_popcountll(o);if(k<best){best=k;line=y;opt=o;col=true;if(k<=1)goto go;}}
  go:
  for(;opt;opt&=opt-1){int z=__builtin_ctzll(opt),x=col?z:line,y=col?line:z,s=x+y;phi_[x]=y;
    u64 S2=S;if(--mult_[s]==0)S2&=~(1ull<<s);
    bool ok=solve(R&~(1ull<<x),C&~(1ull<<y),S2);mult_[s]++;if(ok)return true;}
  return false;}
static bool feasible(const Seq&q){memset(mult_,0,sizeof mult_);u64 S=0;for(auto&p:q){mult_[p.first]=p.second;S|=1ull<<p.first;}u64 F=(1ull<<n)-1;return solve(F,F,S);}
static map<int,int> parts;static bool irr;static u64 cnt,tested,bad,mxn;static int W=1,w=0;static Seq cur;static function<void(const Seq&)> leaf;
static int minrest(int v,const map<int,int>&p){int s=0,x=v;for(auto it=p.rbegin();it!=p.rend();++it)for(int i=0;i<it->second;i++)s+=it->first*(++x);return s;}
static void gen(int v,int t,int sum){
  int N=n*(n-1);if(t==n){if(sum==N)leaf(cur);return;}
  int rem=n-t;if(sum+minrest(v,parts)>N||sum+rem*(2*n-2)<N)return;
  vector<int> ks;for(auto&p:parts)if(p.second)ks.push_back(p.first);
  for(int k:ks){auto it=parts.find(k);it->second--;
    for(int u=v+1;u<=2*n-2;u++){int t2=t+k,s2=sum+k*u;if(s2<t2*(t2-1))continue;if(irr&&t2<n&&s2==t2*(t2-1))continue;if(s2>N)break;
      cur.push_back({u,k});gen(u,t2,s2);cur.pop_back();}
    it->second++;}}
int main(int c,char**a){
  if(string(a[1])=="brute"){n=atoi(a[2]);set<vector<int>> X;vector<int>p(n);iota(p.begin(),p.end(),0);
    do{vector<int> m(2*n-1);for(int i=0;i<n;i++)m[i+p[i]]++;X.insert(m);}while(next_permutation(p.begin(),p.end()));
    u64 tot=0,yes=0,wrong=0;map<vector<int>,pair<int,int>> by;
    leaf=[&](const Seq&q){vector<int>m(2*n-1),l;for(auto&z:q){m[z.first]=z.second;l.push_back(z.second);}sort(l.begin(),l.end());bool f=feasible(q),t=X.count(m);tot++;yes+=t;wrong+=f!=t;by[l].first++;by[l].second+=t;};
    function<void(int,int)> P=[&](int r,int m){if(!r){gen(-1,0,0);return;}for(int k=min(r,m);k;k--){parts[k]++;P(r-k,k);if(--parts[k]==0)parts.erase(k);}};P(n,n);
    printf("n=%d sequences %llu realised %llu (permutation x-rays %zu) solver errors %llu; incomplete shapes:",n,tot,yes,X.size(),wrong);
    for(auto&z:by)if(z.second.first!=z.second.second){printf(" {");for(int k:z.first)printf("%d ",k);printf("\b}");}puts("");return 0;}
  irr=atoi(a[1]);W=atoi(a[2]);w=atoi(a[3]);for(int i=4;i<c;i++){int k=atoi(a[i]);parts[k]++;n+=k;}
  if(n>32)return 1;
  leaf=[&](const Seq&q){if((int)(cnt++%W)!=w)return;tested++;nodes=0;bool f=feasible(q);mxn=max(mxn,nodes);
    if(!f){if(bad++<4){printf("NO ");for(auto&z:q)printf("(%d:%d)",z.first,z.second);puts("");fflush(stdout);}}};
  gen(-1,0,0);printf("n=%d shape",n);for(auto&p:parts)printf(" %d^%d",p.first,p.second);printf(" total %llu tested %llu unrealised %llu maxnodes %llu\n",cnt,tested,bad,mxn);}
