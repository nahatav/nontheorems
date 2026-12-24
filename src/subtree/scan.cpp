// arXiv 1911.05794 Conj 1.2: every connected non-complete G has a non-edge uv with mu(G+uv) > mu(G). Reports the smallest margins max_uv mu(G+uv)-mu(G).
#include <bits/stdc++.h>
using namespace std;int n;
static double tau(const int*A,int S){int v[12],k=0;for(int T=S;T;T&=T-1)v[k++]=__builtin_ctz(T);if(k==1)return 1;double M[12][12];int m=k-1;for(int i=0;i<m;i++)for(int j=0;j<m;j++)M[i][j]=i==j?__builtin_popcount(A[v[i]]&S):-(A[v[i]]>>v[j]&1);double d=1;for(int i=0;i<m;i++){if(M[i][i]<1e-9)return 0;d*=M[i][i];for(int r=i+1;r<m;r++)if(M[r][i]!=0){double f=M[r][i]/M[i][i];for(int c=i+1;c<m;c++)M[r][c]-=f*M[i][c];}}return d;}
int main(int c,char**v){string s;long N=0,bad=0;vector<pair<double,string>>top;while(getline(cin,s)){n=s[0]-63;int A[12]={0},k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++)if((s[1+k/6]-63)>>(5-k%6)&1)A[i]|=1<<j,A[j]|=1<<i;
 double a=0,b=0;for(int S=1;S<1<<n;S++){double t=tau(A,S);a+=t;b+=t*__builtin_popcount(S);}double mu=b/a,best=-9;bool any=0;
 for(int x=0;x<n;x++)for(int y=0;y<x;y++)if(!(A[x]>>y&1)){any=1;A[x]|=1<<y;A[y]|=1<<x;int R=((1<<n)-1)^(1<<x)^(1<<y);double p=a,q=b;for(int U=R;;U=(U-1)&R){int S=U|1<<x|1<<y;double t1=tau(A,S);A[x]^=1<<y;A[y]^=1<<x;double t0=tau(A,S);A[x]|=1<<y;A[y]|=1<<x;p+=t1-t0;q+=(t1-t0)*__builtin_popcount(S);if(!U)break;}A[x]^=1<<y;A[y]^=1<<x;best=max(best,q/p-mu);if(best>0.12)goto done;}
 done:if(!any)continue;N++;if(best<1e-7){bad++;printf("CANDIDATE %s %.3e\n",s.c_str(),best);}top.push_back({best,s});if(top.size()>2000){nth_element(top.begin(),top.begin()+6,top.end());top.resize(6);}}
 sort(top.begin(),top.end());printf("graphs %ld bad %ld smallest margins:",N,bad);for(int i=0;i<(int)min<size_t>(4,top.size());i++)printf(" %s %.5f",top[i].second.c_str(),top[i].first);puts("");}
