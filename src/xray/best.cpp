// best.cpp K SECONDS parts ALPHA MAXSET : BEST-FIRST variant of auto.cpp (hunts, proves nothing unless it says FINISHED with 0 skipped).
// auto.cpp K MAXSTATES parts : decides, for ALL n at once, every sequence whose excess  e_t = s_0+..+s_{t-1} - t(t-1)  stays <= K.
// After the sums <= v are placed, used rows and used columns are {0..t-1} up to displacement: two partitions of total size e_t.
// State = (excess, last value - 2t, limited part used?, SET of possible (rows,columns)). An empty set that can still return to excess 0 is a counterexample.
// parts: e.g. "12" = any numbers of 1s and 2s; "2+3" = any 2s and at most one 3.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef pair<u64,u64> Cfg; typedef vector<Cfg> Set;
struct St{int e,l,f;Set s;int par,m,d;};
static u64 rev(u64 x){x=__builtin_bswap64(x);x=(x>>4&0x0f0f0f0f0f0f0f0full)|(x&0x0f0f0f0f0f0f0f0full)<<4;x=(x>>2&0x3333333333333333ull)|(x&0x3333333333333333ull)<<2;return(x>>1&0x5555555555555555ull)|(x&0x5555555555555555ull)<<1;}
static void put(u64 R,u64 C,int T,int m,int m0,u64 lo,vector<Cfg>&out){   // choose m free cells X+Y=T with X increasing; window bit i = position t-32+i
  if(!m){out.push_back({R>>m0|0,C>>m0|0});return;}
  u64 fr=~R,fc=rev(~C);int sh=T-63;u64 o=fr&(sh>=0?(sh<64?fc<<sh:0):(-sh<64?fc>>-sh:0))&lo;
  for(;o;o&=o-1){int X=__builtin_ctzll(o),Y=T-X;put(R|1ull<<X,C|1ull<<Y,T,m-1,m0,X==63?0:~0ull<<(X+1),out);}}
int main(int c,char**a){
  int K=atoi(a[1]);double secs=atof(a[2]),al=atof(a[4]);size_t mxs=atoll(a[5]),skipped=0,done=0;int emax=0;auto T0=chrono::steady_clock::now();string p=a[3];vector<int> many,one;bool pl=false;for(char ch:p){if(ch=='+')pl=true;else(pl?one:many).push_back(ch-'0');}
  // numeric states that can return to excess 0:  key (e,l,f)
  auto step=[&](int e,int l,int m,int d,int&e2,int&l2){(void)l;e2=e+m*(d-m+1);l2=d-2*m;return e2>=0&&e2<=K;};
  int L=4*K+40;auto id=[&](int e,int l,int f){return(e*(2*L+1)+l+L)*2+f;};vector<char> good((K+1)*(2*L+1)*2,0);
  for(int l=-L;l<=L;l++)good[id(0,l,0)]=good[id(0,l,1)]=1;
  for(bool ch=true;ch;){ch=false;for(int e=1;e<=K;e++)for(int l=-L;l<=L;l++)for(int f=0;f<2;f++)if(!good[id(e,l,f)]){
    for(int z=0;z<2&&!good[id(e,l,f)];z++){if(z&&f)break;for(int m:z?one:many)for(int d=l+1;d<=K+4;d++){int e2,l2;if(step(e,l,m,d,e2,l2)&&l2>=-L&&good[id(e2,l2,f|z)]){good[id(e,l,f)]=1;ch=true;break;}}}}}
  const u64 HALF=0xffffffffull;vector<St> S;S.push_back({0,-1,0,{{HALF,HALF}},-1,0,0});
  auto h=[](int e,int l,int f,const Set&s){u64 x=e*1000003ull+(l+500)*7919ull+f;for(auto&q:s){x=(x^q.first)*0x9E3779B97F4A7C15ull;x^=x>>29;x=(x^q.second)*0xBF58476D1CE4E5B9ull;x^=x>>31;}return x;};
  unordered_set<u64> seen;size_t minsz=1e9;auto show=[&](int i){vector<pair<int,int>>r;for(;S[i].par>=0;i=S[i].par)r.push_back({S[i].m,S[i].d});reverse(r.begin(),r.end());int t=0;for(auto&q:r){printf("(%d:%d)",2*t+q.second,q.first);t+=q.first;}printf(" t=%d",t);};
  priority_queue<pair<double,int>> Q;Q.push({0,0});
  while(!Q.empty()){int i=Q.top().second;Q.pop();done++;
    if(!(done&63)&&chrono::duration<double>(chrono::steady_clock::now()-T0).count()>secs){printf("K=%d parts %s alpha %.1f: %zu states, %zu expanded, %zu skipped, highest excess expanded %d, no counterexample; last",K,a[3],al,S.size(),done,skipped,emax);show(i);puts("");return 0;}
    emax=max(emax,S[i].e);
    int e=S[i].e,l=S[i].l,f=S[i].f;
    for(int z=0;z<2;z++){if(z&&f)break;for(int m:z?one:many)for(int d=l+1;d<=K+4;d++){int e2,l2;if(!step(e,l,m,d,e2,l2)||!good[id(e2,l2,f|z)])continue;
      if(e2==0&&e==0&&false)continue;
      vector<Cfg> o;for(auto&q:S[i].s)put(q.first,q.second,d+64,m,m,~0ull,o);sort(o.begin(),o.end());o.erase(unique(o.begin(),o.end()),o.end());
      if(o.empty()){S.push_back({e2,l2,f|z,o,(int)i,m,d});printf("K=%d parts %s COUNTEREXAMPLE prefix ",K,a[3]);show(S.size()-1);printf(" excess %d last %d\n",e2,l2);return 0;}
      if(e2==0){l2=max(l2,-4);if(l2<-1)l2=-1;}      // after a tight point the next value is >= 2t anyway
      minsz=min(minsz,o.size());u64 k=h(e2,l2,f|z,o);if(o.size()>mxs){skipped++;continue;}if(seen.insert(k).second){double pr=-(log2((double)o.size())-al*sqrt((double)e2));S.push_back({e2,l2,f|z,o,(int)i,m,d});Q.push({pr,(int)S.size()-1});}}}Set().swap(S[i].s);}
  printf("K=%d parts %s FINISHED: %zu states, %zu skipped\n",K,a[3],S.size(),skipped);}
