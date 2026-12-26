/* r-dynamic (r-hued) colouring of planar graphs: Song et al. conjecture (arXiv 2612.15099, Conjecture 1).
   chi_r(G) <= r+3 (r<=2), r+5 (3<=r<=7), floor(3r/2)+1 (r>=8).
   Reads graph6 on stdin. For each r = 3..Delta with bound b(r) < n, decides by exact backtracking whether an r-dynamic
   colouring with b(r) colours exists; prints VIOL if none, UNKNOWN if the node limit is hit.
   usage: nauty-geng -cq N | nauty-planarg -q | rdyn [rmax [offset]]   (offset > 0 lowers every bound, for controls) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 32
static int n, adj[MAXN][MAXN], deg[MAXN], nb[MAXN][MAXN], col[MAXN], ord[MAXN], pos[MAXN], R, K;
static int bound(int r){ return r<=2 ? r+3 : r<=7 ? r+5 : (3*r)/2+1; }
static int okv(int v){ /* all neighbours of v coloured: check distinct colours >= min(r,d) */
  unsigned m=0; for(int i=0;i<deg[v];i++) m|=1u<<col[nb[v][i]];
  int need = deg[v]<R?deg[v]:R; return __builtin_popcount(m)>=need; }
static long nodes;
static int dfs(int k, int maxc){
  if(++nodes > 200000000L) return -1;
  if(k==n) return 1;
  int v=ord[k];
  for(int c=0;c<K && c<=maxc+1;c++){
    int bad=0; for(int i=0;i<deg[v];i++){ int u=nb[v][i]; if(pos[u]<k && col[u]==c){bad=1;break;} }
    if(bad) continue;
    col[v]=c;
    /* check every vertex whose closed neighbourhood is now complete */
    int fail=0;
    for(int w=0;w<n && !fail;w++){
      if(pos[w]>k) continue;
      int last=pos[w]; for(int i=0;i<deg[w];i++) if(pos[nb[w][i]]>last) last=pos[nb[w][i]];
      if(last==k && !okv(w)) fail=1;
    }
    if(!fail){ int r=dfs(k+1, c>maxc?c:maxc); if(r) return r; }
  }
  return 0;
}
int main(int argc,char**argv){
  int rmax = argc>1?atoi(argv[1]):30; int off = argc>2?atoi(argv[2]):0; char s[256]; long g=0, tests=0, viol=0, unk=0;
  while(fgets(s,sizeof s,stdin)){
    int L=strlen(s); while(L&&(s[L-1]=='\n'||s[L-1]=='\r')) s[--L]=0; if(!L) continue;
    n=s[0]-63; memset(adj,0,sizeof adj); int b=0,k=1,x=0;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(b==0){x=s[k++]-63;b=6;} b--; if((x>>b)&1) adj[i][j]=adj[j][i]=1; }
    int D=0; for(int v=0;v<n;v++){deg[v]=0; for(int u=0;u<n;u++) if(adj[v][u]) nb[v][deg[v]++]=u; if(deg[v]>D)D=deg[v];}
    /* order: BFS from a max-degree vertex */
    int seen[MAXN]={0}, h=0,t=0, s0=0; for(int v=0;v<n;v++) if(deg[v]>deg[s0]) s0=v;
    ord[t++]=s0; seen[s0]=1; while(h<t){int v=ord[h++]; for(int i=0;i<deg[v];i++){int u=nb[v][i]; if(!seen[u]){seen[u]=1;ord[t++]=u;}}}
    if(t<n) continue; for(int i=0;i<n;i++) pos[ord[i]]=i;
    g++;
    for(R=3;R<=D && R<=rmax;R++){
      K=bound(R)-off; if(K>=n || K<1) continue;
      tests++; nodes=0; int r=dfs(0,-1);
      if(r==0){ viol++; printf("VIOL %s r=%d bound=%d n=%d\n",s,R,K,n); fflush(stdout); }
      else if(r<0){ unk++; printf("UNKNOWN %s r=%d\n",s,R); fflush(stdout); }
    }
  }
  fprintf(stderr,"graphs %ld tests %ld viol %ld unknown %ld\n",g,tests,viol,unk);
  return 0;
}
