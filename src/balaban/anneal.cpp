// arXiv 1701.02716 Conj 11 (sum-Balaban) and its source's conjecture for the Balaban index: dumbbell-like graphs attain the minimum.
// Best dumbbell-like graph for each n by enumeration, then annealing over all connected graphs. usage: anneal n mode(0 J,1 SJ) seconds seed
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long U;typedef long double D;int n,mode;U A[64];
D val(){int m=0;long w[64];for(int v=0;v<n;v++){m+=__builtin_popcountll(A[v]);U s=1ull<<v,f=s;long t=0;int d=0;while(f){U g=0;for(U T=f;T;T&=T-1)g|=A[__builtin_ctzll(T)];g&=~s;s|=g;d++;t+=(long)d*__builtin_popcountll(g);f=g;}if(__builtin_popcountll(s)<n)return 1e9;w[v]=t;}m/=2;D S=0;for(int u=0;u<n;u++)for(U T=A[u]>>u>>1<<u<<1;T;T&=T-1){int v=__builtin_ctzll(T);S+=mode?1/sqrtl(w[u]+w[v]):1/sqrtl((D)w[u]*w[v]);}return S*m/(m-n+2);}
void tog(int u,int v){A[u]^=1ull<<v;A[v]^=1ull<<u;}
string g6(){string s(1,char(63+n));int b=0,x=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++){x=x*2+(A[i]>>j&1);if(++b==6){s+=char(63+x);b=x=0;}}if(b)s+=char(63+(x<<(6-b)));return s;}
int main(int c,char**v){n=atoi(v[1]);mode=atoi(v[2]);double sec=atof(v[3]);mt19937_64 R(atoi(v[4]));D best=1e9;U B[64];int ba=0,bb=0,bc=0,bl=0;
 for(int a=1;a<n;a++)for(int a2=a;a+a2<n;a2++){int b=n-a-a2;if((long)a*a>8*n&&b<n/2)continue;for(int l=-(a2-1);l<=(b>1?a:0);l++){memset(A,0,sizeof A);int p=a,q=a+b-1;for(int i=0;i<a;i++)for(int j=0;j<i;j++)tog(i,j);for(int i=q+1;i<n;i++)for(int j=q+1;j<i;j++)tog(i,j);for(int i=0;i<a;i++)tog(i,p);for(int i=q+1;i<n;i++)tog(i,q);for(int i=p;i<q;i++)tog(i,i+1);
  if(l>0)for(int i=0;i<l;i++)tog(i,p+1);if(l<0)for(int i=0;i<-l;i++)tog(q,q+1+i);D x=val();if(x<best-1e-15){best=x;memcpy(B,A,sizeof B);ba=a;bb=b;bc=a2;bl=l;}}}
 D gb=best;string gs;auto t0=clock();auto el=[&]{return double(clock()-t0)/CLOCKS_PER_SEC;};int runs=0;
 while(el()<sec){runs++;memcpy(A,B,sizeof A);D x=best;double T0=runs%3==0?.03:runs%3==1?.004:.0005;int K=60000;if(runs%5==4){do{memset(A,0,sizeof A);for(int i=1;i<n;i++)tog(i,i-1-R()%min(i,3));for(int i=0;i<n/2;i++){int a=R()%n,b=R()%n;if(a!=b)tog(a,b);}x=val();}while(x>1e8);T0=.05;}
  for(int k=0;k<K;k++){double T=T0*pow(1e-3,double(k)/K);int e[6],q=1+R()%3;for(int i=0;i<q;i++){int a,b;do{a=R()%n;b=R()%n;}while(a==b);e[2*i]=a;e[2*i+1]=b;tog(a,b);}D y=val();if(y<=x||exp(double((x-y)/T))>(R()>>11)*0x1p-53){x=y;if(x<gb-1e-13){gb=x;gs=g6();}}else for(int i=0;i<q;i++)tog(e[2*i],e[2*i+1]);if(k%2000==0&&el()>sec)break;}}
 printf("n %d %s best dumbbell-like D(%d,%d,%d;%d) %.12Lf runs %d %s\n",n,mode?"SJ":"J ",ba,bb,bc,bl,best,runs,gs.empty()?"nothing better":("BETTER "+to_string((double)gb)+" diff "+to_string((double)((best-gb)*1e6))+"e-6 "+gs).c_str());}
