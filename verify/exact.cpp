// Independent exact solver. stdin lines: "graph6 name"; prints "graph6 name value" (value -1 if the node limit is hit).
// Labelled problems by ordered branch and bound with a counting bound; forcing-type numbers by recursive subset enumeration on adjacency lists.
#include <cstdio>
#include <cstring>
#include <cstdlib>
#include <string>
#include <vector>
#include <algorithm>
#include <iostream>
using namespace std;int n;vector<int>N[64];bool a[64][64];long long nodes,LIM=400000000LL;int D;
// ---- labelled domination problems
enum{DOM,TOT,IND,RES,ROM,DRO,R2,R3};int P,L,cst[4];int lab[64],ord_[64],pos_[64];int W;
static bool okv(int v){ // is v fine once all neighbours are labelled?
 int c[4]={0,0,0,0};for(int u:N[v])c[lab[u]]++;int x=lab[v];
 switch(P){case DOM:return x||c[1];case TOT:return c[1]>0;case IND:return x?c[1]==0:c[1]>0;case RES:return x||(c[1]&&c[0]);case ROM:return x||c[2];case DRO:return x||c[2]||c[1]>1;case R2:return x||(c[1]&&c[2]);default:return x||(c[1]&&c[2]&&c[3]);}}
static double unmet(int i){ // demand still open, in units where one vertex demands 1 (vertices with unlabelled closed neighbourhood parts count fully unless already served)
 double s=0;for(int v=0;v<n;v++){if(lab[v]>0&&P!=TOT)continue;int c[4]={0,0,0,0};for(int u:N[v])if(lab[u]>=0)c[lab[u]]++;
  switch(P){case DOM:case IND:case RES:case TOT:s+=!c[1];break;case ROM:s+=!c[2];break;case DRO:s+=c[2]?0:c[1]>1?0:c[1]?.5:1;break;case R2:s+=(2-(c[1]>0)-(c[2]>0))/2.;break;default:s+=(3-(c[1]>0)-(c[2]>0)-(c[3]>0))/3.;}}return s;}
static double rate(){switch(P){case TOT:return D;case ROM:return max(1.,(D+1)/2.);case DRO:return max((D+1)/3.,(1+D/2.)/2);case R2:return 1+D/2.;case R3:return 1+D/3.;default:return D+1;}}
static int go(int i,int w,int used){if(++nodes>LIM)return -1;if(i==n)return 1;if(w+unmet(i)/rate()>W+1e-9)return 0;int v=ord_[i];
 for(int x=L-1;x>=0;x--){if(w+cst[x]>W)continue;if((P==R2||P==R3)&&x>used+1)continue;lab[v]=x;bool ok=true;
  auto full=[&](int u){if(lab[u]<0)return false;for(int t:N[u])if(lab[t]<0)return false;return true;};
  if(P==IND&&x)for(int u:N[v])if(lab[u]==1)ok=false;
  if(ok&&full(v)&&!okv(v))ok=false;for(int u:N[v])if(ok&&full(u)&&!okv(u))ok=false;
  if(ok){int r=go(i+1,w+cst[x],max(used,x));if(r)return lab[v]=-1,r;}}
 lab[v]=-1;return 0;}
static int label(int p){P=p;static const int ls[]={2,2,2,2,3,3,3,4};static const int cs[8][4]={{0,1},{0,1},{0,1},{0,1},{0,1,2},{0,2,3},{0,1,1},{0,1,1,1}};L=ls[p];for(int i=0;i<L;i++)cst[i]=cs[p][i];nodes=0;memset(lab,-1,sizeof lab);for(W=0;W<=2*n;W++){int r=go(0,0,0);if(r<0)return -1;if(r)return W;}return -1;}
// ---- alpha, min maximal matching, burning
static int al(vector<int>c){if(++nodes>LIM)return -1000;if(c.empty())return 0;int b=-1,bd=-1;for(int v:c){int d=0;for(int u:c)d+=a[v][u];if(d<=1){vector<int>e;for(int u:c)if(u!=v&&!a[u][v])e.push_back(u);return 1+al(e);}if(d>bd)bd=d,b=v;}
 vector<int>e,f;for(int u:c)if(u!=b){f.push_back(u);if(!a[u][b])e.push_back(u);}return max(1+al(e),al(f));}
static bool us[64];static int mm(int k){if(++nodes>LIM)return -1;int x=-1,y=-1,free_=0;for(int u=0;u<n;u++)if(!us[u])for(int v:N[u])if(v>u&&!us[v]){free_++;if(x<0)x=u,y=v;}
 if(x<0)return 1;if(k*(2*D-1)<free_)return 0;for(int e=0;e<2;e++){int p=e?y:x,q=e?x:y;for(int v:N[p])if(!us[v]&&!(e&&v==q)){us[p]=us[v]=true;int r=mm(k-1);us[p]=us[v]=false;if(r)return r;}}return 0;}
static int ds[64][64];static int burn(vector<int>&rad,unsigned long long cov){if(++nodes>LIM)return -1;unsigned long long F=n==64?~0ULL:(1ULL<<n)-1;if(cov==F)return 1;if(rad.empty())return 0;int u=__builtin_ctzll(F&~cov);
 for(size_t i=0;i<rad.size();i++){int r=rad[i];rad.erase(rad.begin()+i);for(int v=0;v<n;v++)if(ds[u][v]<=r){unsigned long long c=cov;for(int w=0;w<n;w++)if(ds[v][w]<=r)c|=1ULL<<w;int q=burn(rad,c);if(q){rad.insert(rad.begin()+i,r);return q;}}rad.insert(rad.begin()+i,r);}return 0;}
// ---- subset enumeration
typedef vector<char> S;
static void force(S&b,int k){bool c=true;while(c){c=false;for(int v=0;v<n;v++)if(b[v]){int w=0;for(int u:N[v])w+=!b[u];if(w&&w<=k){for(int u:N[v])b[u]=1;c=true;}}}}
static vector<int> comps(const S&out,vector<int>&id){id.assign(n,-1);vector<int>sz;for(int r=0;r<n;r++)if(!out[r]&&id[r]<0){int c=sz.size();sz.push_back(0);vector<int>st{r};id[r]=c;while(!st.empty()){int v=st.back();st.pop_back();sz[c]++;for(int u:N[v])if(!out[u]&&id[u]<0)id[u]=c,st.push_back(u);}}return sz;}
static bool full(const S&b){for(char x:b)if(!x)return false;return true;}
static bool pred(int t,const S&s){vector<int>id;S b=s;switch(t){
 case 0:force(b,1);return full(b);
 case 1:while(!full(b)){auto z=comps(b,id);bool c=false;for(int v=0;v<n&&!c;v++)if(b[v])for(int u:N[v])if(!b[u]){int q=0;for(int w:N[v])q+=!b[w]&&id[w]==id[u];if(q==1){b[u]=1;c=true;break;}}if(!c)return false;}return true;
 case 2:{S o(n);for(int i=0;i<n;i++)o[i]=!s[i];if(comps(o,id).size()!=1)return false;force(b,1);return full(b);}
 case 3:for(int v=0;v<n;v++)if(s[v]){bool k=false;for(int u:N[v])k|=s[u];if(!k)return false;}force(b,1);return full(b);
 case 4:force(b,2);return full(b);
 case 5:for(int v=0;v<n;v++)if(s[v])for(int u:N[v])b[u]=1;force(b,1);return full(b);
 case 6:{int k=0;for(char x:s)k+=!x;for(int z:comps(s,id))if(z>(k+1)/2)return false;return true;}
 default:for(int v=0;v<n;v++)if(s[v])for(int u:N[v])b[u]=1;if(!full(b))return false;return comps(s,id).size()<=1;}}
static int rec(int t,S&s,int i,int k){if(k==0){if(++nodes>30000000)return -1;return pred(t,s);}for(int v=i;v+k<=n;v++){s[v]=1;int r=rec(t,s,v+1,k-1);s[v]=0;if(r)return r;}return 0;}
int main(){string g,m;const char*l[]={"domination","total_domination","independent_domination","restrained_domination","roman_domination","double_roman_domination","two_rainbow_domination","three_rainbow_domination"},*f[]={"zero_forcing","positive_semidefinite_zero_forcing","connected_zero_forcing","total_zero_forcing","two_forcing","power_domination","well_splitting","outer_connected_domination"};
 while(cin>>g>>m){n=g[0]-63;memset(a,0,sizeof a);int q=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,q++)a[i][j]=a[j][i]=(g[1+q/6]-63)>>(5-q%6)&1;D=0;for(int i=0;i<n;i++){N[i].clear();for(int j=0;j<n;j++)if(a[i][j])N[i].push_back(j);D=max(D,(int)N[i].size());pos_[i]=-1;}
  for(int k=0;k<n;k++){int b=-1,s=-1;for(int v=0;v<n;v++)if(pos_[v]<0){int t=0;for(int u:N[v])t+=pos_[u]>=0;t=t*100-(int)N[v].size()+t;if(b<0||t>s)s=t,b=v;}pos_[b]=k;ord_[k]=b;}
  int r=-2;nodes=0;string z=m.substr(0,m.rfind("_number"));for(int i=0;i<8;i++){if(z==l[i])r=label(i);if(z==f[i]){S s(n,0);nodes=0;for(int k=1;k<=n;k++){int t=rec(i,s,0,k);if(t){r=t<0?-1:k;break;}}}}
  if(z=="independence"){vector<int>c;for(int i=0;i<n;i++)c.push_back(i);r=al(c);if(nodes>LIM)r=-1;}
  if(z=="min_maximal_matching")for(int k=1;;k++){int t=mm(k);if(t){r=t<0?-1:k;break;}}
  if(z=="burning"){for(int i=0;i<n;i++)for(int j=0;j<n;j++)ds[i][j]=i==j?0:a[i][j]?1:99;for(int k=0;k<n;k++)for(int i=0;i<n;i++)for(int j=0;j<n;j++)ds[i][j]=min(ds[i][j],ds[i][k]+ds[k][j]);for(int k=1;;k++){vector<int>R;for(int i=k-1;i>=0;i--)R.push_back(i);int t=burn(R,0);if(t){r=t<0?-1:k;break;}}}
  printf("%s %s %d\n",g.c_str(),m.c_str(),r);fflush(stdout);}}
