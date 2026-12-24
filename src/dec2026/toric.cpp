// toric.cpp : Pylyavskyy's toric line conjecture (arXiv 2612.21013, Conj 1.3). Overlay m of r perfect matchings of a bipartite torus graph;
// F(x1..xr) = sum over ordered r-tuples of matchings with sum m, all heights on one lattice line, of prod x_i^(position). Claim: e-positive.
// usage: toric cube | toric lattice R p q t [v] (all-ones overlay: twisted square lattice for R=4, honeycomb for R=3) | toric random R SEED SECONDS MAXBLACK
#include <bits/stdc++.h>
using namespace std;typedef __int128 I;typedef unsigned __int128 U;typedef long long ll;
struct Ed{int b,w,cx,cy;};struct Hash{size_t operator()(const U&u)const{return (uint64_t)u*0x9E3779B97F4A7C15ull^(uint64_t)(u>>64)*0xBF58476D1CE4E5B9ull;}};
static vector<Ed> E;static int K;static vector<int> mul_;typedef pair<int,int> P;typedef vector<P> Hs;
struct Mt{U code;P h;};static vector<Mt> Ms;
static void enumM(){Ms.clear();vector<vector<int>> at(K);for(int i=0;i<(int)E.size();i++)if(mul_[i])at[E[i].b].push_back(i);
  function<void(int,uint64_t,U,int,int)> f=[&](int b,uint64_t used,U c,int x,int y){if(b==K){Ms.push_back({c,{x,y}});return;}
    for(int e:at[b])if(!(used>>E[e].w&1))f(b+1,used|1ull<<E[e].w,c+((U)1<<(3*e)),x+E[e].cx,y+E[e].cy);};f(0,0,0,0,0);}
static bool leq(U a){for(int i=0;i<(int)E.size();i++)if((int)((a>>(3*i))&7)>mul_[i])return false;return true;}
typedef map<Hs,ll> Dist;
static vector<unordered_map<U,Dist,Hash>> lev;static size_t work;
static bool build(int k,size_t cap){lev.assign(k+1,{});lev[0][0][{}]=1;work=0;for(int j=1;j<=k;j++)for(auto&z:lev[j-1])for(auto&M:Ms){U c=z.first+M.code;if(++work>cap)return false;if(!leq(c))continue;Dist&d=lev[j][c];
    for(auto&q:z.second){Hs h=q.first;h.insert(upper_bound(h.begin(),h.end(),M.h),M.h);d[h]+=q.second;}}return true;}   // counts ordered tuples
typedef vector<int> Pt;static map<Pt,map<Pt,I>> ec;
static const map<Pt,I>& emon(const Pt&lam,int r){ // e_{lam'} in r variables, coefficients on partitions
  Pt key=lam;key.push_back(-r);auto it=ec.find(key);if(it!=ec.end())return it->second;
  map<Pt,I> f;f[Pt(r,0)]=1;for(int c=0;c<lam[0];c++){int j=0;for(int v:lam)j+=v>c;map<Pt,I> g;vector<int> s(r,0);fill(s.begin(),s.begin()+j,1);
    do{for(auto&z:f){Pt p=z.first;for(int i=0;i<r;i++)p[i]+=s[i];g[p]+=z.second;}}while(prev_permutation(s.begin(),s.end()));f.swap(g);}
  map<Pt,I> o;for(auto&z:f)if(is_sorted(z.first.rbegin(),z.first.rend()))o[z.first]=z.second;return ec[key]=o;}
static string str(I v){bool n=v<0;if(n)v=-v;string s;do s+=char('0'+(int)(v%10));while(v/=10);if(n)s+='-';reverse(s.begin(),s.end());return s;}
static ll perms(const Pt&p){ll a=1,k=1;for(int i=1;i<=(int)p.size();i++){a*=i;if(i>1){k=p[i-1]==p[i-2]?k+1:1;a/=k;}}return a;}
static ll nlines=0,longl=0;static int longest=0;
static int analyse(int r,bool verbose,string&out){ // returns the number of lines with a negative coefficient
  U full=0;for(int i=0;i<(int)E.size();i++)full+=(U)mul_[i]<<(3*i);int a=r/2,b=r-a;Dist all;
  for(auto&z:lev[a]){auto it=lev[b].find(full-z.first);if(it==lev[b].end())continue;for(auto&p:z.second)for(auto&q:it->second){Hs h=p.first;h.insert(h.end(),q.first.begin(),q.first.end());sort(h.begin(),h.end());all[h]+=p.second*q.second;}}
  if(all.empty())return 0;int H=0,V=0;for(auto&p:all.begin()->first){H+=p.first;V+=p.second;}
  set<P> dirs;for(auto&z:all)for(auto&p:z.first)for(auto&q:z.first)if(p<q){int x=q.first-p.first,y=q.second-p.second,g=__gcd(abs(x),abs(y));dirs.insert({x/g,y/g});}
  int bad=0;for(auto&d:dirs){int nx=-d.second,ny=d.first;ll tot=(ll)nx*H+(ll)ny*V;if(tot%r)continue;ll c=tot/r;map<Pt,I> f;vector<pair<Pt,ll>> raw;bool have=false;P o0;int mn=1e9;
    for(auto&z:all){bool ok=true;for(auto&q:z.first)if((ll)nx*q.first+(ll)ny*q.second!=c){ok=false;break;}if(!ok)continue;if(!have){have=true;o0=z.first[0];}
      Pt p;for(auto&q:z.first){int k=d.first?(q.first-o0.first)/d.first:(q.second-o0.second)/d.second;p.push_back(k);mn=min(mn,k);}raw.push_back({p,z.second});}
    if(raw.empty())continue;nlines++;
    for(auto&z:raw){Pt p=z.first;for(int&v:p)v-=mn;sort(p.rbegin(),p.rend());ll k=perms(p);if(z.second%k){puts("BUG: not symmetric");exit(1);}f[p]+=z.second/k;}
    {int w=0;for(auto&z:f)w=max(w,z.first[0]);longl+=w>=2;longest=max(longest,w);}string s;bool neg=false;while(!f.empty()){auto it=prev(f.end());I v=it->second;Pt lam=it->first;if(v==0){f.erase(it);continue;}neg|=v<0;s+=(v<0?" ":" +")+str(v)+"*e";for(int c2=0;c2<lam[0];c2++){int j=0;for(int u:lam)j+=u>c2;s+="_"+to_string(j);}
      for(auto&m:emon(lam,r))f[m.first]-=v*m.second;f.erase(lam);}
    bad+=neg;if(verbose||neg)out+="   line dir ("+to_string(d.first)+","+to_string(d.second)+"):"+s+(neg?"   <== NEGATIVE":"")+"\n";}
  return bad;}
static bool lattice(int hex,int p,int q,int t){ // square torus p x q glued with twist t; hex: drop half of the vertical edges
  if(p%2||(q+t)%2)return false;E.clear();K=p*q/2;auto id=[&](int i,int j){return (j*p+i)/2;};
  for(int j=0;j<q;j++)for(int i=0;i<p;i++)if((i+j)%2==0)for(int k=0;k<4;k++){if(hex&&k==3)continue;int x=i+(k==0)-(k==1),y=j+(k==2)-(k==3),cx=0,cy=0;
    if(y==q){y=0;x-=t;cy=1;}if(y<0){y=q-1;x+=t;cy=-1;}while(x<0){x+=p;cx--;}while(x>=p){x-=p;cx++;}E.push_back({id(i,j),id(x,y),cx,cy});}
  mul_.assign(E.size(),1);return true;}
int main(int c,char**a){string m=a[1];string out;
  if(m=="cube"){lattice(0,4,2,0);// Figure 2 of the paper: inner rungs (columns 1,2) direct, outer rungs (columns 0,3) across the horizontal seam
    int j=0;for(int y=0;y<2;y++)for(int i=0;i<4;i++)if((i+y)%2==0)for(int k=0;k<4;k++,j++)if(k>=2){bool in=i==1||i==2;if(in==(E[j].cy!=0))mul_[j]=0;}
    enumM();build(2,1e8);analyse(3,true,out);printf("control, cube on the torus, paper: +1*e_2_1 +9*e_3 on the horizontal line\n%s",out.c_str());return 0;}
  if(m=="lattice"){int r=atoi(a[2]);if(!lattice(r==3,atoi(a[3]),atoi(a[4]),atoi(a[5]))){puts("bad parity");return 0;}if(E.size()>42){puts("too many edges");return 0;}enumM();if(!build(r-r/2,400000000)){puts("too big");return 0;}int b=analyse(r,c>6,out);
    printf("r=%d %sx%s twist %s matchings %zu negative lines %d\n%s",r,a[3],a[4],a[5],Ms.size(),b,out.c_str());return 0;}
  int r=atoi(a[2]);mt19937 g(atoi(a[3]));double secs=atof(a[4]);int mb=atoi(a[5]);auto t0=chrono::steady_clock::now();ll n=0,skip=0;
  while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<secs){int p=2*(1+g()%6),q=1+g()%4,t=g()%p;if(p*q/2>mb||p*q/2<2||!lattice(g()%3==0,p,q,t))continue;
    vector<int> tot(E.size(),0);vector<vector<int>> at(K);for(int i=0;i<(int)E.size();i++)at[E[i].b].push_back(i);
    for(int k=0;k<r;k++){for(auto&z:at)shuffle(z.begin(),z.end(),g);vector<int> mw(K,-1);
      for(int b=0;b<K;b++){vector<char> vis(K,0);function<bool(int)> aug=[&](int u){for(int e:at[u]){int w=E[e].w;if(vis[w])continue;vis[w]=1;if(mw[w]<0||aug(E[mw[w]].b)){mw[w]=e;return true;}}return false;};aug(b);}
      for(int w=0;w<K;w++)tot[mw[w]]++;}
    vector<Ed> E2;vector<int> m2;for(int i=0;i<(int)E.size();i++)if(tot[i]){E2.push_back(E[i]);m2.push_back(tot[i]);}if(E2.size()>42){skip++;continue;}E=E2;mul_=m2;enumM();
    if(!build(r-r/2,3000000)){skip++;continue;}n++;out.clear();int b=analyse(r,false,out);if(b){printf("NEGATIVE r=%d black=%d edges (b,w,cx,cy,mult):",r,K);for(size_t i=0;i<E.size();i++)printf(" (%d,%d,%d,%d,%d)",E[i].b,E[i].w,E[i].cx,E[i].cy,mul_[i]);printf("\n%s",out.c_str());return 0;}}
  printf("r=%d seed %s: %lld overlays, %lld lines, %lld of them with 3 or more heights (up to %d), %lld skipped as too big, no negative coefficient\n",r,a[3],n,nlines,longl,longest+1,skip);}
