// Clique blow-ups of graphs without induced C4 (arXiv 1605.04267 Conj 1: Grundy >= min degree + 1).
// f(w) = Grundy number of the blow-up with clique sizes w <= cap; one colour class = a maximal independent set of the support. usage: blowup cap < graph6
#include <bits/stdc++.h>
using namespace std;typedef unsigned char u8;
int main(int c,char**v){int cap=atoi(v[1]);string s;long N=0,W=0,bad=0,tight=0;while(getline(cin,s)){int n=s[0]-63,A[12]={0},k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++)if((s[1+k/6]-63)>>(5-k%6)&1)A[i]|=1<<j,A[j]|=1<<i;bool ok=1;
 for(int i=0;i<n&&ok;i++)for(int j=0;j<i&&ok;j++){if(A[i]>>j&1){if((A[i]|1<<i)==(A[j]|1<<j))ok=0;}else{int C=A[i]&A[j];for(int T=C;T;T&=T-1){int x=__builtin_ctz(T);if(C&~A[x]&~(1<<x)){ok=0;break;}}}}   // twins are covered by smaller bases
 if(!ok)continue;N++;int B=cap+1;vector<int>pw(n+1,1);for(int i=0;i<n;i++)pw[i+1]=pw[i]*B;vector<vector<int>>mis(1<<n);
 for(int I=1;I<1<<n;I++){int D=I;bool in=1;for(int T=I;T;T&=T-1){int x=__builtin_ctz(T);if(A[x]&I){in=0;break;}D|=A[x];}if(!in)continue;int off=0;for(int T=I;T;T&=T-1)off+=pw[__builtin_ctz(T)];int F=D&~I;for(int U=F;;U=(U-1)&F){mis[I|U].push_back(off);if(!U)break;}}
 static vector<u8>f;f.assign(pw[n],0);int d[12]={0},mask=0;for(int x=1;x<pw[n];x++){int i=0;while(d[i]==cap){d[i]=0;mask&=~(1<<i);i++;}d[i]++;mask|=1<<i;int b=0;for(int o:mis[mask])b=max(b,(int)f[x-o]);f[x]=b+1;
  if(mask==(1<<n)-1){W++;int m=999;for(int a=0;a<n;a++){int t=d[a];for(int T=A[a];T;T&=T-1)t+=d[__builtin_ctz(T)];m=min(m,t);}if(f[x]==m)tight++;if(f[x]<m){bad++;int tot=0;for(int a=0;a<n;a++)tot+=d[a];if(bad<=5){printf("COUNTEREXAMPLE base %s weights",s.c_str());for(int a=0;a<n;a++)printf(" %d",d[a]);printf(" order %d mindeg+1 %d grundy %d\n",tot,m,f[x]);fflush(stdout);}}}}}
 printf("cap %d bases %ld blow-ups %ld tight %ld bad %ld\n",cap,N,W,tight,bad);}
