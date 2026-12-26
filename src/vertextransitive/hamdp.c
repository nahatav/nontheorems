/* Independent check: bitmask DP of Hamilton paths from vertex 0 (n <= 26). Prints the end vertices reached. */
#include <stdio.h>
#include <stdlib.h>
int main(){ char name[256]; int n,m;
 while(scanf("%255s %d %d",name,&n,&m)==3){ unsigned adj[32]={0}; for(int i=0;i<m;i++){int u,v; scanf("%d %d",&u,&v); adj[u]|=1u<<v; adj[v]|=1u<<u;}
  if(n>26){ printf("%s skipped\n",name); continue; }
  unsigned *R=calloc(1u<<n,4); R[1]=1;
  for(unsigned s=1;s<(1u<<n);s++){ if(!(s&1)||!R[s]) continue; unsigned e=R[s];
    while(e){ int v=__builtin_ctz(e); e&=e-1; unsigned nb=adj[v]&~s; while(nb){ int w=__builtin_ctz(nb); nb&=nb-1; R[s|1u<<w]|=1u<<w; } } }
  unsigned E=R[(1u<<n)-1]; printf("%s ends:",name); for(int v=1;v<n;v++) if(!(E>>v&1)) printf(" no%d",v); printf("\n"); free(R); } }
