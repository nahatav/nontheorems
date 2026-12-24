// cluster.cpp CLUSTERS NODECAP WORKERS WORKER part part ... : all irreducible admissible sequences of the shape whose values form at most
// CLUSTERS runs of consecutive integers. Exact solver with a node cap; anything over the cap is reported as HARD, never as realised.
#include <cstdio>
#define main xray_main
#include "xray.cpp"
#undef main
static u64 capn;static int G;
static int solve2(u64 R,u64 C,u64 S){          // 1 yes, 0 no, -1 cap
  if(!R)return 1;if(++nodes>capn)return -1;int best=99,line=-1;bool col=false;u64 opt=0;
  for(u64 r=R;r;r&=r-1){int x=__builtin_ctzll(r);u64 o=(S>>x)&C;int k=__builtin_popcountll(o);if(k<best){best=k;line=x;opt=o;col=false;if(!k)return 0;}}
  for(u64 c=C;c;c&=c-1){int y=__builtin_ctzll(c);u64 o=(S>>y)&R;int k=__builtin_popcountll(o);if(k<best){best=k;line=y;opt=o;col=true;if(!k)return 0;}}
  for(;opt;opt&=opt-1){int z=__builtin_ctzll(opt),x=col?z:line,y=col?line:z,s=x+y;u64 S2=S;if(--mult_[s]==0)S2&=~(1ull<<s);
    int v=solve2(R&~(1ull<<x),C&~(1ull<<y),S2);mult_[s]++;if(v)return v;}
  return 0;}
static void genc(int v,int t,int sum,int g){
  int N=n*(n-1);if(t==n){if(sum==N)leaf(cur);return;}
  int rem=n-t;if(sum+minrest(v,parts)>N||sum+rem*(2*n-2)<N)return;
  vector<int> ks;for(auto&p:parts)if(p.second)ks.push_back(p.first);
  for(int k:ks){parts[k]--;int t2=t+k;
    for(int u=v+1;u<=2*n-2;u++){int g2=g+(u>v+1||v<0);if(g2>G)break;int s2=sum+k*u;if(s2>N)break;if(s2<t2*(t2-1))continue;if(t2<n&&s2==t2*(t2-1))continue;
      cur.push_back({u,k});genc(u,t2,s2,g2);cur.pop_back();}
    parts[k]++;}}
int main(int c,char**a){G=atoi(a[1]);capn=atoll(a[2]);W=atoi(a[3]);w=atoi(a[4]);for(int i=5;i<c;i++){int k=atoi(a[i]);parts[k]++;n+=k;}
  if(n>32)return 1;u64 hard=0,big=0;auto pr=[&](const char*s,const Seq&q){printf("%s ",s);for(auto&z:q)printf("(%d:%d)",z.first,z.second);puts("");fflush(stdout);};
  leaf=[&](const Seq&q){if((int)(cnt++%W)!=w)return;tested++;nodes=0;memset(mult_,0,sizeof mult_);u64 S=0;for(auto&p:q){mult_[p.first]=p.second;S|=1ull<<p.first;}
    u64 F=(n==64?~0ull:(1ull<<n)-1);int r=solve2(F,F,S);big=max(big,nodes);if(r==0&&bad++<5)pr("NO",q);if(r<0&&hard++<(getenv("ALLHARD")?100000:3))pr("HARD",q);};
  genc(-1,0,0,0);printf("n=%d clusters<=%d shape",n,G);for(auto&p:parts)printf(" %d^%d",p.first,p.second);printf(" tested %llu unrealised %llu hard %llu maxnodes %llu\n",tested,bad,hard,big);}
