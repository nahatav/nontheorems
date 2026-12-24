// arXiv 1112.6125 Conj 1.1 on random p-groups: subgroups of unitriangular matrix groups over Z/p^a, then random central quotients.
// log_p of the number of semicharacters = log_p of the order of <x_g | x_g + x_h = x_gh for commuting g,h>.  usage: pgroups p seconds seed maxorder
#include <bits/stdc++.h>
using namespace std;typedef vector<vector<int>> Tab;typedef unsigned short W;mt19937_64 R;int p,E,q;
int val(int x){int e=0;while(x%p==0){x/=p;e++;}return e;}int inv(int a){long r=1,b=a;long e=(long)q/p*(p-1)-1;while(e){if(e&1)r=r*b%q;b=b*b%q;e>>=1;}return r;}
struct How{int n;vector<vector<int>>P;vector<int>ev;How(int n):n(n),P(n),ev(n,E){}
 void add(vector<int>r){vector<vector<int>>S{r};while(!S.empty()){r=S.back();S.pop_back();for(int j=0;j<n;j++)if(r[j]){int e=val(r[j]);if(P[j].empty()||e<ev[j]){int u=inv(r[j]/pow1(e)%q);for(int k=j;k<n;k++)r[k]=(long)r[k]*u%q;if(e){auto t=r;int m=pow1(E-e);for(int k=j;k<n;k++)t[k]=(long)t[k]*m%q;S.push_back(t);}swap(P[j],r);ev[j]=e;if(r.empty())goto done;}
   {int c=r[j]/pow1(ev[j]);auto&Q=P[j];for(int k=j;k<n;k++)r[k]=((r[k]-(long)c*Q[k])%q+q)%q;}}done:;}}
 static int pow1(int e){int x=1;while(e--)x*=p;return x;}int tot(){int s=0;for(int e:ev){if(e>=E)return -1;s+=e;}return s;}};
int count(const Tab&T){int N=T.size();vector<int>Z;for(int a=0;a<N;a++){bool c=1;for(int b=0;b<N&&c;b++)c=T[a][b]==T[b][a];if(c)Z.push_back(a);}
 // f(z t)=f(z)+f(t): unknowns f on coset representatives and on all of Z
 vector<int>rep(N,-1),zp(N),ti(N,-1),tr;for(int g=0;g<N;g++)if(rep[g]<0){tr.push_back(g);for(int z:Z){int x=T[z][g];rep[x]=g;zp[x]=z;ti[x]=tr.size()-1;}}
 int k=tr.size();vector<int>zi(N);for(int i=0;i<(int)Z.size();i++)zi[Z[i]]=k+i;How H(k+Z.size());int n=H.n;vector<int>r(n);
 for(int a:Z)for(int b:Z)if(a<=b){fill(r.begin(),r.end(),0);r[zi[a]]++;r[zi[b]]++;r[zi[T[a][b]]]--;for(int&x:r)x=((x%q)+q)%q;H.add(r);}
 for(int i=0;i<k;i++)for(int j=i;j<k;j++){int a=tr[i],b=tr[j];if(T[a][b]!=T[b][a])continue;int c=T[a][b];fill(r.begin(),r.end(),0);r[i]++;r[j]++;r[ti[c]]--;r[zi[zp[c]]]--;for(int&x:r)x=((x%q)+q)%q;H.add(r);}
 return H.tot();}
int cls(const Tab&T){int N=T.size(),id=0;for(int a=0;a<N;a++)if(T[a][a]==a)id=a;vector<int>iv(N);for(int a=0;a<N;a++)for(int b=0;b<N;b++)if(T[a][b]==id)iv[a]=b;set<int>L;for(int a=0;a<N;a++)L.insert(a);int c=0;while(L.size()>1){set<int>S{id};vector<int>g;for(int a:L)for(int b=0;b<N;b++){int x=T[T[iv[a]][iv[b]]][T[a][b]];if(S.insert(x).second)g.push_back(x);}vector<int>Q(S.begin(),S.end());for(size_t i=0;i<Q.size();i++)for(int y:g){int x=T[Q[i]][y];if(S.insert(x).second)Q.push_back(x);}L=S;c++;}return c;}
int main(int c,char**v){p=atoi(v[1]);double sec=atof(v[2]);R.seed(atoi(v[3]));int mx=atoi(v[4]);E=p==2?7:5;q=How::pow1(E);auto t0=chrono::steady_clock::now();map<array<int,3>,long>H;long N=0;
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<sec){int n=3+R()%5,a=R()%4==0?2:1,m=How::pow1(a);typedef vector<char> Mat;auto mul=[&](const Mat&x,const Mat&y){Mat z(n*n);for(int i=0;i<n;i++)for(int j=i;j<n;j++){int s=0;for(int k=i;k<=j;k++)s+=x[i*n+k]*y[k*n+j];z[i*n+j]=s%m;}return z;};
  int g=2+R()%4,dens=1+R()%4;vector<Mat>G;for(int i=0;i<g;i++){Mat x(n*n,0);for(int r=0;r<n;r++){x[r*n+r]=1;if(m>p&&R()%4==0)x[r*n+r]=1+p*(R()%(m/p));for(int s=r+1;s<n;s++)if((int)(R()%4)<dens)x[r*n+s]=R()%m;}G.push_back(x);}
  Mat I(n*n,0);for(int i=0;i<n;i++)I[i*n+i]=1;map<Mat,int>ix{{I,0}};vector<Mat>L{I};size_t cap=mx*(p==2?8:9);for(size_t i=0;i<L.size()&&L.size()<=cap;i++)for(auto&x:G){Mat y=mul(L[i],x);if(ix.emplace(y,L.size()).second)L.push_back(y);}if(L.size()>cap||L.size()<(size_t)p*p*p)continue;
  int M=L.size();Tab T(M,vector<int>(M));for(int i=0;i<M;i++)for(int j=0;j<M;j++)T[i][j]=ix[mul(L[i],L[j])];
  for(int step=0;step<8;step++){int M=T.size();if(M<=mx){int k=count(T),lg=lround(log(M)/log(p));N++;if(k>=0){int cl=k<=lg?cls(T):0;H[{lg,min(k-lg,3),k<=lg?cl:0}]++;if(k<lg){printf("COUNTEREXAMPLE p %d order %d class %d log count %d < %d; from matrices n=%d mod %d, %d quotient steps; gens:",p,M,cl,k,lg,n,m,step);for(auto&x:G){printf(" [");for(char e:x)printf("%d",e);printf("]");}puts("");fflush(stdout);}}}
   vector<int>Z;for(int a=1;a<M;a++){bool ok=1;for(int b=0;b<M&&ok;b++)ok=T[a][b]==T[b][a];int x=0;for(int i=0;i<p;i++)x=T[x][a];if(ok&&x==0)Z.push_back(a);}if(Z.empty()||M<=p*p*p)break;int z=Z[R()%Z.size()];vector<int>id(M,-1),rp;for(int a=0;a<M;a++)if(id[a]<0){int x=a;for(int i=0;i<p;i++){id[x]=rp.size();x=T[z][x];}rp.push_back(a);}Tab U(rp.size(),vector<int>(rp.size()));for(size_t i=0;i<rp.size();i++)for(size_t j=0;j<rp.size();j++)U[i][j]=id[T[rp[i]][rp[j]]];T=U;}}
 printf("p %d groups %ld; (log order, log count - log order [3 = 3 or more], class if tight): ",p,N);for(auto&x:H)printf("(%d,%d,%d):%ld ",x.first[0],x.first[1],x.first[2],x.second);puts("");}
