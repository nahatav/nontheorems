// restart.cpp SECONDS "(v:m)(v:m)..." ... : randomised restarts; prints a permutation and checks it. Finding none proves nothing.
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long u64;static int n,mu[64],ph[64];static u64 nodes,cap_;static mt19937_64 rg(12345);
static int go(u64 R,u64 C,u64 S){if(!R)return 1;if(++nodes>cap_)return -1;int best=99,line=-1,ties=0;bool col=false;u64 opt=0;
  auto see=[&](int k,int l,u64 o,bool cc){if(k<best){best=k;ties=1;line=l;opt=o;col=cc;}else if(k==best&&rg()%++ties==0){line=l;opt=o;col=cc;}};
  for(u64 r=R;r;r&=r-1){int x=__builtin_ctzll(r);u64 o=(S>>x)&C;if(!o)return 0;see(__builtin_popcountll(o),x,o,false);}
  for(u64 c=C;c;c&=c-1){int y=__builtin_ctzll(c);u64 o=(S>>y)&R;if(!o)return 0;see(__builtin_popcountll(o),y,o,true);}
  int L[64],k=0;for(;opt;opt&=opt-1)L[k++]=__builtin_ctzll(opt);shuffle(L,L+k,rg);
  for(int i=0;i<k;i++){int x=col?L[i]:line,y=col?line:L[i],s=x+y;ph[x]=y;u64 S2=S;if(--mu[s]==0)S2&=~(1ull<<s);int v=go(R&~(1ull<<x),C&~(1ull<<y),S2);mu[s]++;if(v)return v;}return 0;}
int main(int c,char**a){double T=atof(a[1]);for(int i=2;i<c;i++){memset(mu,0,sizeof mu);n=0;u64 S=0;int v,m,p=0,q;while(sscanf(a[i]+p,"(%d:%d)%n",&v,&m,&q)==2){mu[v]=m;n+=m;S|=1ull<<v;p+=q;}
  auto t0=chrono::steady_clock::now();int r=-1;u64 tot=0,res=0;u64 F=(1ull<<n)-1;while(r<0&&chrono::duration<double>(chrono::steady_clock::now()-t0).count()<T){nodes=0;cap_=2000*(1+__builtin_ctzll(++res)*4);r=go(F,F,S);tot+=nodes;}
  if(r==1){vector<int> d(64),u(n);bool ok=true;for(int x=0;x<n;x++){d[x+ph[x]]++;ok&=!u[ph[x]]++;}for(int s=0;s<64;s++)ok&=d[s]==mu[s];printf("%s n=%d %s after %llu nodes\n",ok?"REALISED":"BUG",n,a[i],tot);}
  else printf("%s n=%d %s after %llu nodes, %llu restarts\n",r==0?"IMPOSSIBLE (complete search)":"UNSETTLED",n,a[i],tot,res);fflush(stdout);}}
