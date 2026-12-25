// arXiv 1806.01821 (J. P. Smith), Conjecture 5.2: every interval [H,G] of the poset of graphs under induced
// containment, and of its subposet of connected graphs, has a unimodal rank function.
// Reads graph6 lines (all graphs on n vertices, e.g. from geng) and, for every G and every induced subgraph H of G,
// counts the isomorphism classes F with H <= F <= G at each order. Prints every non-unimodal interval found.
// build: g++ -O2 -o unimodal unimodal.cpp -lnauty      usage: geng n | unimodal
#include <nauty.h>
#include <bits/stdc++.h>
using std::vector;using std::string;using std::map;using std::pair;using std::cin;using std::sort;using std::iota;typedef unsigned long long u64;
static int N;
static u64 tri(int k,const int*vs,const u64*adj){u64 b=0;int p=0;for(int i=0;i<k;i++)for(int j=i+1;j<k;j++,p++)if(adj[vs[i]]>>vs[j]&1)b|=1ULL<<p;return b;}
static u64 canon(int k,u64 key){ // canonical upper-triangle bits of the labelled graph 'key' on k vertices
  graph g[16],cg[16];int lab[16],ptn[16],orb[16];static DEFAULTOPTIONS_GRAPH(o);o.getcanon=TRUE;statsblk st;
  EMPTYGRAPH(g,1,k);int p=0;for(int i=0;i<k;i++)for(int j=i+1;j<k;j++,p++)if(key>>p&1)ADDONEEDGE(g,i,j,1);
  densenauty(g,lab,ptn,orb,&o,&st,1,k,cg);u64 b=0;p=0;for(int i=0;i<k;i++)for(int j=i+1;j<k;j++,p++)if(ISELEMENT(GRAPHROW(cg,i,1),j))b|=1ULL<<p;return b;}
static vector<u64> T[8];static vector<char> Tset[8];
static u64 canonc(int k,u64 key){if(k<=7){if(!Tset[k][key]){T[k][key]=canon(k,key);Tset[k][key]=1;}return T[k][key];}return canon(k,key);}
static bool connected(int k,u64 key){u64 seen=1,fr=1;while(fr){u64 nf=0;for(int i=0;i<k;i++)if(fr>>i&1){int p=0;for(int a=0;a<k;a++)for(int b=a+1;b<k;b++,p++)if(key>>p&1){if(a==i&&!(seen>>b&1))nf|=1ULL<<b;if(b==i&&!(seen>>a&1))nf|=1ULL<<a;}}seen|=nf;fr=nf;}return seen==(1ULL<<k)-1;}
int main(int argc,char**argv){
  for(int k=1;k<=7;k++){T[k].assign(1ULL<<(k*(k-1)/2),0);Tset[k].assign(1ULL<<(k*(k-1)/2),0);}
  string s;long ng=0,nint=0,bad=0,badc=0;
  while(std::getline(cin,s)){if(s.empty())continue;
    int n=s[0]-63;N=n;u64 adj[16]={0};int p=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,p++){int c=s[1+p/6]-63;if(c>>(5-p%6)&1){adj[i]|=1ULL<<j;adj[j]|=1ULL<<i;}}
    ng++;int M=1<<n;vector<int> cls(M,-1);vector<int> ksz;vector<char> conn;vector<int> rep;map<pair<int,u64>,int> id;
    int vs[16];
    for(int m=1;m<M;m++){int k=0;for(int i=0;i<n;i++)if(m>>i&1)vs[k++]=i;u64 key=tri(k,vs,adj);u64 c=canonc(k,key);
      auto it=id.find({k,c});if(it==id.end()){int x=id.size();id[{k,c}]=x;ksz.push_back(k);conn.push_back(connected(k,c));rep.push_back(m);cls[m]=x;}else cls[m]=it->second;}
    int C=id.size(),W=(C+63)/64;vector<u64> down((size_t)C*W,0);
    vector<int> order(C);iota(order.begin(),order.end(),0);sort(order.begin(),order.end(),[&](int a,int b){return ksz[a]<ksz[b];});
    for(int x:order){u64*d=&down[(size_t)x*W];d[x/64]|=1ULL<<(x%64);int m=rep[x];if(ksz[x]>1)for(int i=0;i<n;i++)if(m>>i&1){int y=cls[m^(1<<i)];u64*e=&down[(size_t)y*W];for(int w=0;w<W;w++)d[w]|=e[w];}}
    bool Gc=conn[cls[M-1]];
    for(int h=0;h<C;h++)for(int cc=0;cc<2;cc++){ if(cc&&(!Gc||!conn[h]))continue;
      vector<long> r(n+1,0);for(int f=0;f<C;f++)if((down[(size_t)f*W+h/64]>>(h%64))&1){if(cc&&!conn[f])continue;r[ksz[f]]++;}
      nint++;int a=ksz[h];bool dec=false,ok=true;for(int k=a+1;k<=n;k++){if(r[k]<r[k-1])dec=true;else if(r[k]>r[k-1]&&dec){ok=false;break;}}
      if(!ok){(cc?badc:bad)++;if(bad+badc<=40){printf("%s G=%s H(k=%d,canon=%llx):",cc?"CONN":"ALL",s.c_str(),a,(unsigned long long)id.begin()->second*0+0);for(auto&kv:id)if(kv.second==h)printf("%llx",(unsigned long long)kv.first.second);printf(" ranks");for(int k=a;k<=n;k++)printf(" %ld",r[k]);printf("\n");fflush(stdout);}}
    }
  }
  fprintf(stderr,"graphs %ld intervals %ld nonunimodal_all %ld nonunimodal_conn %ld\n",ng,nint,bad,badc);
}
