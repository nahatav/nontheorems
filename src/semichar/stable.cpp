// arXiv 1112.6125 Conj 1.1, stabilised: random p-groups M, W elementary central in M, G = M glued to extraspecial groups p^(1+4) along each generator of W.
// p=2: f is trivial on W (Mermin square), so f = a(m)b(v) with a on M/W and a(mn)=a(m)a(n)s([m,n]) whenever [m,n] in W, s a character of W.
// p odd: a on M with a(mn)=a(m)a(n)a([m,n])^(1/2) whenever [m,n] in W. The conjecture for G says log count >= log|M|.
// Groups M: subgroups of unitriangular matrix groups over Z/p^a, then random central quotients.
// log_p of the number of semicharacters = log_p of the order of <x_g | x_g + x_h = x_gh for commuting g,h>.  usage: pgroups p seconds seed maxorder
#include <bits/stdc++.h>
using namespace std;typedef vector<vector<int>> Tab;typedef unsigned short W;mt19937_64 R;int p,E,q;
int val(int x){int e=0;while(x%p==0){x/=p;e++;}return e;}int inv(int a){long r=1,b=a;long e=(long)q/p*(p-1)-1;while(e){if(e&1)r=r*b%q;b=b*b%q;e>>=1;}return r;}
struct How{int n;vector<vector<int>>P;vector<int>ev;How(int n):n(n),P(n),ev(n,E){}
 void add(vector<int>r){vector<vector<int>>S{r};while(!S.empty()){r=S.back();S.pop_back();for(int j=0;j<n;j++)if(r[j]){int e=val(r[j]);if(P[j].empty()||e<ev[j]){int u=inv(r[j]/pow1(e)%q);for(int k=j;k<n;k++)r[k]=(long)r[k]*u%q;if(e){auto t=r;int m=pow1(E-e);for(int k=j;k<n;k++)t[k]=(long)t[k]*m%q;S.push_back(t);}swap(P[j],r);ev[j]=e;if(r.empty())goto done;}
   {int c=r[j]/pow1(ev[j]);auto&Q=P[j];for(int k=j;k<n;k++)r[k]=((r[k]-(long)c*Q[k])%q+q)%q;}}done:;}}
 static int pow1(int e){int x=1;while(e--)x*=p;return x;}int tot(){int s=0;for(int e:ev){if(e>=E)return -1;s+=e;}return s;}};

int stable(const Tab&T,const vector<int>&Wg){int N=T.size();vector<int>iv(N);for(int a=0;a<N;a++)for(int b=0;b<N;b++)if(T[a][b]==0)iv[a]=b;
 int r=Wg.size();vector<int>We{0},Wc{0};vector<vector<int>>ex{vector<int>(r,0)};for(int i=0;i<r;i++){int s=We.size();for(int t=1;t<p;t++)for(int j=0;j<s;j++){We.push_back(T[Wg[i]][We[(t-1)*s+j]]);auto e=ex[j];e[i]=t;ex.push_back(e);}}
 vector<int>inW(N,-1);for(size_t i=0;i<We.size();i++){if(inW[We[i]]>=0)return -9;inW[We[i]]=i;}
 vector<int>co(N,-1),rp;for(int g=0;g<N;g++)if(co[g]<0){for(int w:We)co[T[w][g]]=rp.size();rp.push_back(g);}
 // unknowns: seeds (added on demand) after r coordinates for W: p=2 the signs s, p odd the values a(w_i)
 int K=rp.size(),n=r+K;static vector<vector<int>>X;X.assign(K,{});How H(n);int half=(q+1)/2;for(int i=0;i<r;i++){vector<int>v(n);v[i]=p;H.add(v);}
 vector<int>kn;size_t done=0;int seeds=0,nx=0;auto push=[&](int c,vector<int>v){X[c]=v;kn.push_back(c);};push(co[0],vector<int>(n,0));
 while(1){while(done<kn.size()){int i=kn[done];for(size_t u=0;u<=done;u++){int j=kn[u],a=rp[i],b=rp[j],ab=T[a][b],cm=T[ab][iv[T[b][a]]];if(inW[cm]<0)continue;int c=co[ab];vector<int>v(n);for(int k=0;k<n;k++)v[k]=X[i][k]+X[j][k];auto&e=ex[inW[cm]];
     if(p==2)for(int k=0;k<r;k++)v[k]+=e[k];else{auto&d=ex[inW[T[ab][iv[rp[c]]]]];for(int k=0;k<r;k++)v[k]+=(long)half*e[k]%q+q-d[k];}   // a(ab)=a(a)a(b)a([a,b])^(1/2), ab=rp*w
     for(int&x:v)x%=q;if(X[c].empty())push(c,v);else{for(int k=0;k<n;k++)v[k]=(v[k]-X[c][k]+q)%q;H.add(v);}}done++;}
  while(nx<K&&!X[nx].empty())nx++;if(nx==K)break;vector<int>v(n);v[r+seeds++]=1;push(nx,v);}
 int t=0;for(int k=0;k<r+seeds;k++){if(H.ev[k]>=E)return -1;t+=H.ev[k];}return t;}
int cls(const Tab&T){int N=T.size(),id=0;for(int a=0;a<N;a++)if(T[a][a]==a)id=a;vector<int>iv(N);for(int a=0;a<N;a++)for(int b=0;b<N;b++)if(T[a][b]==id)iv[a]=b;set<int>L;for(int a=0;a<N;a++)L.insert(a);int c=0;while(L.size()>1){set<int>S{id};vector<int>g;for(int a:L)for(int b=0;b<N;b++){int x=T[T[iv[a]][iv[b]]][T[a][b]];if(S.insert(x).second)g.push_back(x);}vector<int>Q(S.begin(),S.end());for(size_t i=0;i<Q.size();i++)for(int y:g){int x=T[Q[i]][y];if(S.insert(x).second)Q.push_back(x);}L=S;c++;}return c;}
int main(int c,char**v){p=atoi(v[1]);double sec=atof(v[2]);R.seed(atoi(v[3]));int mx=atoi(v[4]);E=p==2?7:5;q=How::pow1(E);auto t0=chrono::steady_clock::now();map<array<int,3>,long>H;long N=0;
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<sec){int n=3+R()%5,a=R()%4==0?2:1,m=How::pow1(a);typedef vector<char> Mat;auto mul=[&](const Mat&x,const Mat&y){Mat z(n*n);for(int i=0;i<n;i++)for(int j=i;j<n;j++){int s=0;for(int k=i;k<=j;k++)s+=x[i*n+k]*y[k*n+j];z[i*n+j]=s%m;}return z;};
  int g=2+R()%4,dens=1+R()%4;vector<Mat>G;for(int i=0;i<g;i++){Mat x(n*n,0);for(int r=0;r<n;r++){x[r*n+r]=1;if(m>p&&R()%4==0)x[r*n+r]=1+p*(R()%(m/p));for(int s=r+1;s<n;s++)if((int)(R()%4)<dens)x[r*n+s]=R()%m;}G.push_back(x);}
  Mat I(n*n,0);for(int i=0;i<n;i++)I[i*n+i]=1;map<Mat,int>ix{{I,0}};vector<Mat>L{I};size_t cap=mx*(p==2?8:9);for(size_t i=0;i<L.size()&&L.size()<=cap;i++)for(auto&x:G){Mat y=mul(L[i],x);if(ix.emplace(y,L.size()).second)L.push_back(y);}if(L.size()>cap||L.size()<(size_t)p*p*p)continue;
  int M=L.size();Tab T(M,vector<int>(M));for(int i=0;i<M;i++)for(int j=0;j<M;j++)T[i][j]=ix[mul(L[i],L[j])];
  for(int step=0;step<8;step++){int M=T.size();if(M<=mx){int lg=lround(log(M)/log(p));vector<int>Om{0};for(int a=1;a<M;a++){bool ok=1;for(int b=0;b<M&&ok;b++)ok=T[a][b]==T[b][a];int x=0;for(int i=0;i<p;i++)x=T[x][a];if(ok&&x==0)Om.push_back(a);}for(int tr=0;tr<2;tr++){vector<int>Wg;set<int>sp{0};int lim=tr?1:9;for(int t=0;t<40&&(int)Wg.size()<lim;t++){int z=Om[R()%Om.size()];if(sp.count(z))continue;Wg.push_back(z);set<int>s2;int y=0;for(int i=0;i<p;i++){for(int x:sp)s2.insert(T[x][y]);y=T[y][z];}sp=s2;}if(Wg.empty())continue;if(tr&&Om.size()==(size_t)p)continue;int k=stable(T,Wg);N++;if(k>=0){int cl=k<=lg?cls(T):0;H[{lg,min(k-lg,3),k<=lg?cl:0}]++;if(k<lg){printf("COUNTEREXAMPLE p %d order %d class %d log count %d < %d; from matrices n=%d mod %d, %d quotient steps; gens:",p,M,cl,k,lg,n,m,step);for(auto&x:G){printf(" [");for(char e:x)printf("%d",e);printf("]");}printf(" W rank %d",(int)Wg.size());puts("");fflush(stdout);}}}}
   vector<int>Z;for(int a=1;a<M;a++){bool ok=1;for(int b=0;b<M&&ok;b++)ok=T[a][b]==T[b][a];int x=0;for(int i=0;i<p;i++)x=T[x][a];if(ok&&x==0)Z.push_back(a);}if(Z.empty()||M<=p*p*p)break;int z=Z[R()%Z.size()];vector<int>id(M,-1),rp;for(int a=0;a<M;a++)if(id[a]<0){int x=a;for(int i=0;i<p;i++){id[x]=rp.size();x=T[z][x];}rp.push_back(a);}Tab U(rp.size(),vector<int>(rp.size()));for(size_t i=0;i<rp.size();i++)for(size_t j=0;j<rp.size();j++)U[i][j]=id[T[rp[i]][rp[j]]];T=U;}}
 printf("p %d groups %ld; (log order, log count - log order [3 = 3 or more], class if tight): ",p,N);for(auto&x:H)printf("(%d,%d,%d):%ld ",x.first[0],x.first[1],x.first[2],x.second);puts("");}
