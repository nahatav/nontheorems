/* Locally irregular 2-edge-colourings of snarks (Botler-Lomenha, arXiv 2612.37965, Conjecture 2).
   Reads graph6 lines of connected cubic graphs. For each: girth, bridgeless test, 3-edge-colourability test (Tait).
   A snark here is a bridgeless cubic graph that is not 3-edge-colourable (the paper's Table 1 counts all girths).
   For a cubic graph a red/blue colouring is locally irregular iff every edge joins vertices with different red
   degree (the blue degree is 3 minus the red degree), so we search red sets edge by edge with that test.
   Output per order: snarks by girth and how many have irregular chromatic index 2; any snark of girth >= 4 without a
   2LI-colouring is printed in full.  usage: snirr < graphs.g6 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 64
static int n, m, adj[MAXN][3], eu[MAXN*2], ev[MAXN*2], eid[MAXN][3];
static int parse(const char *s){
  n = s[0]-63; if(n>MAXN) return 0; int k=0, deg[MAXN]={0}; m=0; const char *p=s+1; int bit=0, val=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){
    if(bit==0){ val=*p++-63; bit=6; }
    bit--; if((val>>bit)&1){ if(deg[i]>=3||deg[j]>=3) return 0; adj[i][deg[i]]=j; eid[i][deg[i]++]=m; adj[j][deg[j]]=i; eid[j][deg[j]++]=m; eu[m]=i; ev[m]=j; m++; }
    (void)k;
  }
  for(int i=0;i<n;i++) if(deg[i]!=3) return 0;
  return 1;
}
static int girth(void){
  int best=99, dist[MAXN], par[MAXN], q[MAXN];
  for(int s=0;s<n;s++){ for(int i=0;i<n;i++) dist[i]=-1; int h=0,t=0; q[t++]=s; dist[s]=0; par[s]=-1;
    while(h<t){ int u=q[h++]; for(int a=0;a<3;a++){ int w=adj[u][a]; if(dist[w]<0){ dist[w]=dist[u]+1; par[w]=u; q[t++]=w; }
      else if(w!=par[u]){ int c=dist[u]+dist[w]+1; if(c<best) best=c; } } } }
  return best;
}
static int tin[MAXN], low[MAXN], timer_, bridge;
static void dfsb(int u, int pe){ tin[u]=low[u]=timer_++;
  for(int a=0;a<3;a++){ int w=adj[u][a], e=eid[u][a]; if(e==pe) continue;
    if(tin[w]<0){ dfsb(w,e); if(low[w]<low[u]) low[u]=low[w]; if(low[w]>tin[u]) bridge=1; }
    else if(tin[w]<low[u]) low[u]=tin[w]; } }
static int bridgeless(void){ for(int i=0;i<n;i++) tin[i]=-1; timer_=0; bridge=0; dfsb(0,-1); return !bridge; }
/* 3-edge-colouring: edges in BFS order, backtracking */
static int col[MAXN*2], order[MAXN*2];
static int okc(int e,int c){ int u=eu[e], v=ev[e];
  for(int a=0;a<3;a++){ if(eid[u][a]!=e && col[eid[u][a]]==c) return 0; if(eid[v][a]!=e && col[eid[v][a]]==c) return 0; } return 1; }
static int tait(int k){ if(k==m) return 1; int e=order[k];
  for(int c=0;c<3;c++) if(okc(e,c)){ col[e]=c; if(tait(k+1)) return 1; col[e]=-1; if(k==0) break; } return 0; }
static void mkorder(void){ int seen[MAXN*2]={0}, q[MAXN], vis[MAXN]={0}, h=0,t=0,k=0; q[t++]=0; vis[0]=1;
  while(h<t){ int u=q[h++]; for(int a=0;a<3;a++){ int e=eid[u][a]; if(!seen[e]){ seen[e]=1; order[k++]=e; }
    int w=adj[u][a]; if(!vis[w]){ vis[w]=1; q[t++]=w; } } } }
/* 2LI: red[e] in {0,1}; rd[v] red degree, rem[v] undecided edges at v */
static int red[MAXN*2], rd[MAXN], rem[MAXN];
static int checkv(int v){ /* all edges at v decided: every decided neighbour edge must have differing red degree */
  return 1; (void)v; }
static int edge_ok(int e){ int u=eu[e], v=ev[e]; if(rem[u]==0 && rem[v]==0 && rd[u]==rd[v]) return 0; return 1; }
static int li(int k){
  if(k==m) return 1; int e=order[k], u=eu[e], v=ev[e];
  for(int c=0;c<2;c++){ red[e]=c; rd[u]+=c; rd[v]+=c; rem[u]--; rem[v]--;
    int ok=1;
    if(rem[u]==0) for(int a=0;a<3&&ok;a++){ int f=eid[u][a]; if(red[f]>=0 && !edge_ok(f)) ok=0; }
    if(ok && rem[v]==0) for(int a=0;a<3&&ok;a++){ int f=eid[v][a]; if(red[f]>=0 && !edge_ok(f)) ok=0; }
    if(ok && li(k+1)) return 1;
    rd[u]-=c; rd[v]-=c; rem[u]++; rem[v]++; red[e]=-1; }
  return 0;
}
int main(void){
  static char line[4096]; long long total=0, snarks[8]={0}, two[8]={0}; int N=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\r\n")]=0; if(line[0]=='>'||!line[0]) continue;
    if(!parse(line)) continue; total++; N=n;
    if(!bridgeless()) continue;
    mkorder(); for(int e=0;e<m;e++) col[e]=-1;
    if(tait(0)) continue;
    int g=girth(); if(g>7) g=7; snarks[g]++;
    for(int e=0;e<m;e++) red[e]=-1; for(int v=0;v<n;v++){ rd[v]=0; rem[v]=3; }
    if(li(0)){ two[g]++;
      /* verify the colouring independently */
      for(int e=0;e<m;e++){ int u=eu[e], v=ev[e]; if(rd[u]==rd[v]){ printf("VERIFY_FAIL %s\n", line); } }
    } else printf("NO2LI girth=%d %s\n", g, line);
  }
  printf("n=%d cubic=%lld", N, total);
  for(int g=3;g<8;g++) if(snarks[g]) printf(" girth%d%s: snarks=%lld 2LI=%lld", g, g==7?"+":"", snarks[g], two[g]);
  printf("\n"); (void)checkv; return 0;
}
