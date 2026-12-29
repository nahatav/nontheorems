/* Erdos-Gyarfas check for vertex-transitive cubic graphs: is there a cycle of length 4, 8 or 16 through vertex 0?
   Input, one graph per line: <id> <n> then 3n integers, the neighbours of vertex 0, 1, ..., n-1 (0-based).
   Output per graph: "<id> <n> <L>" with the least L in {4, 8, 16} found, or "<id> <n> NONE". */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int *adj, *dist, *vis, *q, n, L;
static int go(int u, int d){
  if (d == L-1) return adj[3*u]==0 || adj[3*u+1]==0 || adj[3*u+2]==0;
  for (int k=0;k<3;k++){ int w=adj[3*u+k]; if (vis[w] || dist[w] > L-d-1) continue; vis[w]=1; if (go(w,d+1)) return 1; vis[w]=0; }
  return 0;
}
int main(int argc, char **argv){ int only = argc > 1 ? atoi(argv[1]) : 0;
  char id[256]; int cap=0;
  while (scanf("%255s %d", id, &n) == 2){
    if (n > cap){ cap=n; adj=realloc(adj,3*sizeof(int)*cap); dist=realloc(dist,sizeof(int)*cap); vis=realloc(vis,sizeof(int)*cap); q=realloc(q,sizeof(int)*cap); }
    for (int i=0;i<3*n;i++) if (scanf("%d",&adj[i])!=1) return 1;
    for (int i=0;i<n;i++){ dist[i]=1<<30; vis[i]=0; }
    int h=0,t=0; dist[0]=0; q[t++]=0;
    while (h<t){ int u=q[h++]; for (int k=0;k<3;k++){ int w=adj[3*u+k]; if (dist[w]>dist[u]+1){ dist[w]=dist[u]+1; q[t++]=w; } } }
    int found=0;
    for (L=4; L<=16 && !found; L*=2){ if (L>n) break; if (only && L != only) continue; memset(vis,0,sizeof(int)*n); vis[0]=1; if (go(0,0)) found=L; }
    /* go(0,0) walks from 0; the closing test at depth L-1 checks adjacency back to 0 */
    if (found) printf("%s %d %d\n", id, n, found); else printf("%s %d NONE\n", id, n);
  }
  return 0;
}
