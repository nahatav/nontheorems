// arXiv 1605.04267 Conj 1: G with no induced C4 has Grundy number >= min degree + 1. graph6 on stdin.
#include <bits/stdc++.h>
using namespace std;
int main(){string s;long N=0,K=0,bad=0;map<int,long>gap;while(getline(cin,s)){N++;int n=s[0]-63,A[16]={0},k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++)if((s[1+k/6]-63)>>(5-k%6)&1)A[i]|=1<<j,A[j]|=1<<i;bool ok=1;int d=99;
 for(int i=0;i<n&&ok;i++){d=min(d,__builtin_popcount(A[i]));for(int j=0;j<i&&ok;j++)if(!(A[i]>>j&1)){int C=A[i]&A[j];for(int T=C;T;T&=T-1){int x=__builtin_ctz(T);if(C&~A[x]&~(1<<x)){ok=0;break;}}}}
 if(!ok)continue;K++;static vector<signed char>g;g.assign(1<<n,0);                 // Grundy of induced subgraphs: 1+max over maximal independent sets
 for(int S=1;S<1<<n;S++){int b=0;int lo=S&-S;(void)lo;for(int I=S;I;I=(I-1)&S){if(g[S^I]+1<=b)continue;bool in=1;int D=I;for(int T=I;T;T&=T-1){int x=__builtin_ctz(T);if(A[x]&I){in=0;break;}D|=A[x];}if(in&&!(S&~D))b=g[S^I]+1;}g[S]=b;}
 int G=g[(1<<n)-1];gap[G-d-1]++;if(G<d+1&&++bad<9)printf("COUNTEREXAMPLE %s delta %d grundy %d\n",s.c_str(),d,G);}
 printf("read %ld C4-free %ld bad %ld gaps:",N,K,bad);for(auto&p:gap)printf(" %d:%ld",p.first,p.second);puts("");}
