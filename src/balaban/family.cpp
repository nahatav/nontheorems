// Cliques K_A and K_B joined by a path of n-A-B inner vertices; the end path vertices see s vertices of K_A and t of K_B. Dumbbell-like graphs are t=1 (or s=1); dumbbell graphs s=t=1.
// Conj 9: best dumbbell has |A-B|<=1 for n>=14.  Conj 11: nothing beats dumbbell-like. usage: family lo hi step [mode]
#include <bits/stdc++.h>
using namespace std;typedef long double D;
int mode=1;
D val(int n,int A,int B,int s,int t){int L=n-A-B;if(L<1)return 1e9;static D w[100000];auto f=[&](int A,int B,int s,int t,D&ws,D&wr){D base=(A-1)+(D)L*(L+1)/2+(D)t*(L+1)+(D)(B-t)*(L+2);ws=base;wr=(A-1)+(D)L*(L+3)/2+(D)t*(L+2)+(D)(B-t)*(L+3);};
 D as,ar,bs,br;f(A,B,s,t,as,ar);f(B,A,t,s,bs,br);for(int i=1;i<=L;i++)w[i]=(D)i*(i-1)/2+(D)(L-i)*(L-i+1)/2+(D)s*i+(D)(A-s)*(i+1)+(D)t*(L+1-i)+(D)(B-t)*(L+2-i);
 auto h=[&](D x,D y){return mode?1/sqrtl(x+y):1/sqrtl(x*y);};D S=0;S+=(D)s*(s-1)/2*h(as,as)+(D)s*(A-s)*h(as,ar)+(D)(A-s)*(A-s-1)/2*h(ar,ar)+(D)t*(t-1)/2*h(bs,bs)+(D)t*(B-t)*h(bs,br)+(D)(B-t)*(B-t-1)/2*h(br,br)+s*h(as,w[1])+t*h(bs,w[L]);for(int i=1;i<L;i++)S+=h(w[i],w[i+1]);
 D m=(D)A*(A-1)/2+(D)B*(B-1)/2+s+t+L-1;return S*m/(m-n+2);}
int main(int c,char**v){int lo=atoi(v[1]),hi=atoi(v[2]),st=atoi(v[3]);if(c>4)mode=atoi(v[4]);long bad9=0,bad11=0,N=0;for(int n=lo;n<=hi;n+=st){N++;D b=1e9;int a0=2,b0=2;int M=min(n-2,int(3*sqrt(n))+4);
  for(int A=2;A<=M;A++)for(int B=A;B<=M;B++){D x=val(n,A,B,1,1);if(x<b){b=x;a0=A;b0=B;}}
  if(b0-a0>1&&mode){bad9++;if(bad9<9)printf("Conj 9 FAILS n %d best D(%d,%d,%d) %.12Lf vs balanced %.12Lf\n",n,a0-1,n-a0-b0+2,b0-1,b,min(val(n,(a0+b0)/2,(a0+b0+1)/2,1,1),val(n,(a0+b0)/2,(a0+b0)/2,1,1)));}
  D g=1e9,d=1e9;int G[4],E[4];for(int A=max(2,a0-4);A<=b0+4;A++)for(int B=max(2,a0-4);B<=A;B++)for(int s=1;s<=A;s++)for(int t=1;t<=B;t++){D x=val(n,A,B,s,t);if(x<g){g=x;G[0]=A;G[1]=B;G[2]=s;G[3]=t;}if((s==1||t==1)&&x<d){d=x;E[0]=A;E[1]=B;E[2]=s;E[3]=t;}}
  if(g<d-1e-15L){bad11++;if(bad11<9)printf("Conj 11 beaten n %d mode %d: A,B,s,t = %d,%d,%d,%d %.15Lf < dumbbell-like %d,%d,%d,%d %.15Lf\n",n,mode,G[0],G[1],G[2],G[3],g,E[0],E[1],E[2],E[3],d);}
  if(n==200||n==13)printf("check n %d best dumbbell D(%d,%d,%d) %.9Lf like A,B,s,t %d,%d,%d,%d %.9Lf\n",n,a0-1,n-a0-b0+2,b0-1,b,E[0],E[1],E[2],E[3],d);fflush(stdout);}
 printf("mode %d n %d..%d step %d values %ld, Conj 9 failures %ld, Conj 11 beaten %ld\n",mode,lo,hi,st,N,bad9,bad11);}
