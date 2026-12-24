// droman W < "n m edges": is there a double Roman dominating function (values 0,2,3 suffice) of weight <= W? Exhaustive branch and bound.
#include <cstdio>
#include <vector>
#include <cstdlib>
using namespace std;int n,m,W,D=0;vector<int>N[64];int ord_[64],pos_[64],val[64],need_[64],last_[64];long long nodes=0;
// need_[v] = 2 - (units received): own value>=2 gives 2, neighbour 3 gives 2, neighbour 2 gives 1.
bool go(int i,int w,int dem){nodes++;if(dem<=0)return true;if(i==n)return false;
 if(2LL*(D+1)*(W-w)<3LL*dem)return false; // each unit of weight supplies at most 2(D+1)/3 units (valid for D>=2)
 int v=ord_[i];static const int c[3]={3,2,0};
 for(int k=0;k<3;k++){int x=c[k];if(w+x>W)continue;int d2=dem;vector<pair<int,int>>u;
  auto give=[&](int a,int g){int o=need_[a];u.push_back({a,o});d2-=(o>0?o:0);need_[a]=o-g;d2+=(need_[a]>0?need_[a]:0);};
  if(x){give(v,2);for(int a:N[v])give(a,x==3?2:1);}
  bool ok=true;if(last_[v]<=i&&need_[v]>0)ok=false;for(int a:N[v])if(last_[a]<=i&&need_[a]>0)ok=false;
  if(ok&&go(i+1,w+x,d2))return true;
  for(int j=u.size()-1;j>=0;j--)need_[u[j].first]=u[j].second;}
 return false;}
int main(int c,char**a){W=atoi(a[1]);if(scanf("%d%d",&n,&m)!=2)return 1;for(int i=0,x,y;i<m;i++){if(scanf("%d%d",&x,&y)!=2)return 1;N[x].push_back(y);N[y].push_back(x);}
 for(int i=0;i<n;i++){if((int)N[i].size()>D)D=N[i].size();pos_[i]=-1;need_[i]=2;}
 int k=0;while(k<n){int b=-1,s=-1;for(int v=0;v<n;v++)if(pos_[v]<0){int q=0;for(int u:N[v]){q+=pos_[u]>=0?10:0;for(int t:N[u])q+=pos_[t]>=0;}if(q>s)s=q,b=v;}pos_[b]=k;ord_[k++]=b;}
 for(int v=0;v<n;v++){last_[v]=pos_[v];for(int u:N[v])if(pos_[u]>last_[v])last_[v]=pos_[u];}
 bool r=go(0,0,2*n);printf("%s %lld\n",r?"yes":"no",nodes);}
