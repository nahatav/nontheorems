// WOWII 392d local test. H = G minus pendants and supports. Each vertex of H is T (has a support neighbour) or W (has none).
// Taking all pendants and supports, 392d follows if some D in V(H) has: every T-vertex outside D has a neighbour in D,
// every W-vertex outside D has two, and |D| <= mu(H)+mu(H[W]). Search all connected H (graph6 on stdin) and all labelings
// with degree>=2 on W. A HIT is only a lead: it still needs an actual G.
#include <cstdio>
#include <cstring>
#include <vector>
#include <algorithm>
int main(){char s[99];long g=0,l=0,h=0,t=0;while(scanf("%98s",s)==1){int n=s[0]-63,A[12]={0},p=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,p++)if((s[1+p/6]-63)>>(5-p%6)&1)A[i]|=1<<j,A[j]|=1<<i;
 int N=1<<n;std::vector<char>mu(N,0);for(int m=1;m<N;m++){int v=__builtin_ctz(m),r=m&(m-1),b=mu[r];for(int q=A[v]&r;q;q&=q-1)b=std::max(b,1+mu[r&~(q&-q)]);mu[m]=b;}
 int d1=0;for(int v=0;v<n;v++)if(__builtin_popcount(A[v])<2)d1|=1<<v;
 std::vector<int>good[13];for(int D=0;D<N;D++){int bad0=0,bad1=0;for(int v=0;v<n;v++)if(!(D>>v&1)){int c=__builtin_popcount(A[v]&D);if(!c)bad0=1;if(c<2)bad1|=1<<v;}if(!bad0)good[__builtin_popcount(D)].push_back(bad1);}
 g++;for(int W=0;W<N;W++)if(!(W&d1)){l++;int b=mu[N-1]+mu[W],c=0;bool ok=false;for(c=0;c<=n&&!ok;c++)for(int x:good[c])if(!(x&W)){ok=true;break;}c--;
  if(c>b){if(h++<5)printf("HIT %s W=%d cost=%d bound=%d\n",s,W,c,b);}else if(c==b)t++;}}
 printf("DONE graphs=%ld labelings=%ld hits=%ld tight=%ld\n",g,l,h,t);}
