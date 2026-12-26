/* H*-connectedness of a vertex-transitive graph: for s = 0 and every admissible t (t != 0; t in the other colour
   class if the graph is bipartite), look for a Hamilton path from s to t by exhaustive DFS with pruning:
   every unvisited vertex other than t keeps >= 2 available neighbours (unvisited or the current end), t keeps >= 1,
   a neighbour of the current end with exactly 2 is a forced next vertex, and the unvisited vertices stay connected.
   Input lines: name n m u1 v1 ... um vm.  Usage: hstar [nodelimit]
   Output per graph: name n m bipartite targets found none unknown, then NONE/UNKNOWN lines. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 512
static int restarts; static long long rlimit, posasteps;
static int n, deg[MAXN], adj[MAXN][16], vis[MAXN], path[MAXN], tgt, col[MAXN];
static long long nodes, limit; static int aborted, randomized; static unsigned long long rs=88172645463325252ULL;
static unsigned rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (unsigned)(rs>>11); }
static int avail(int v, int cur){ int c=0; for(int i=0;i<deg[v];i++){ int w=adj[v][i]; if(!vis[w]||w==cur) c++; } return c; }
static int connected_rest(int cur){ /* unvisited vertices connected, and reachable from cur */
  static int st[MAXN], seen[MAXN]; int sp=0, cnt=0, tot=0;
  for(int v=0;v<n;v++){ seen[v]=0; if(!vis[v]) tot++; }
  seen[cur]=1; st[sp++]=cur;
  while(sp){ int v=st[--sp]; for(int i=0;i<deg[v];i++){ int w=adj[v][i]; if(!vis[w]&&!seen[w]){ seen[w]=1; cnt++; st[sp++]=w; } } }
  return cnt==tot;
}
static int dfs(int cur, int len){
  if(++nodes>limit){ aborted=1; return 0; }
  if(len==n) return cur==tgt;
  if(cur==tgt) return 0;
  /* degree pruning */
  int forced=-1;
  for(int v=0;v<n;v++) if(!vis[v]){
    int a=avail(v,cur);
    if(v==tgt){ if(a<1) return 0; continue; }
    if(a<2) return 0;
  }
  for(int i=0;i<deg[cur];i++){ int w=adj[cur][i]; if(vis[w]||w==tgt) continue;
    if(avail(w,cur)==2){ if(forced>=0&&forced!=w) return 0; forced=w; } }
  if(!connected_rest(cur)) return 0;
  int cand[16], key[16], k=0;
  for(int i=0;i<deg[cur];i++){ int w=adj[cur][i]; if(vis[w]) continue; if(forced>=0&&w!=forced) continue;
    if(w==tgt && len!=n-1) continue; cand[k]=w; key[k]=avail(w,cur); k++; }
  if(randomized) for(int i=0;i<k;i++) key[i]=key[i]*64+(int)(rnd()%64);
  for(int i=1;i<k;i++) for(int j=i;j>0&&key[j]<key[j-1];j--){ int t=key[j];key[j]=key[j-1];key[j-1]=t; t=cand[j];cand[j]=cand[j-1];cand[j-1]=t; }
  for(int i=0;i<k;i++){ int w=cand[i]; vis[w]=1; path[len]=w; if(dfs(w,len+1)) return 1; vis[w]=0; if(aborted) return 0; }
  return 0;
}

/* Posa rotation-extension: path from s = 0 with a free end; extend to an unvisited neighbour of the end when possible,
   otherwise pick a neighbour w = P[i] of the end and reverse P[i+1..end]. Once the path is spanning, keep rotating
   until the end is t. Returns 1 with path[] filled on success. */
static int posa(int t, long long steps){
  static int pos[MAXN]; int len=1; path[0]=0;
  for(int v=0;v<n;v++) pos[v]=-1; pos[0]=0;
  for(long long it=0; it<steps; it++){
    int e=path[len-1];
    if(len==n && e==t) return 1;
    int cand[16], k=0;
    for(int i=0;i<deg[e];i++){ int w=adj[e][i]; if(pos[w]<0 && !(w==t && len<n-1)) cand[k++]=w; }
    if(k){ int w=cand[rnd()%k]; pos[w]=len; path[len++]=w; continue; }
    /* rotate */
    k=0; for(int i=0;i<deg[e];i++){ int w=adj[e][i]; if(pos[w]>=0 && pos[w]<len-2) cand[k++]=w; }
    if(!k){ /* restart */ for(int v=0;v<n;v++) pos[v]=-1; pos[0]=0; len=1; continue; }
    int w=cand[rnd()%k], i=pos[w];
    for(int a=i+1,b=len-1;a<b;a++,b--){ int x=path[a]; path[a]=path[b]; path[b]=x; }
    for(int a=i+1;a<len;a++) pos[path[a]]=a;
    /* t must not be an interior vertex if the path is not yet spanning: if t got inside, it is fine (pos of t is
       fixed only at the end), so allow it but then the final end must be t again via rotation */
  }
  return 0;
}
int main(int argc,char**argv){
  limit = argc>1 ? atoll(argv[1]) : 50000000LL; restarts = argc>2 ? atoi(argv[2]) : 0; rlimit = argc>3 ? atoll(argv[3]) : 200000; posasteps = argc>4 ? atoll(argv[4]) : 2000000;
  char name[256]; int m;
  while(scanf("%255s %d %d",name,&n,&m)==3){
    memset(deg,0,sizeof deg);
    for(int i=0;i<m;i++){ int u,v; if(scanf("%d %d",&u,&v)!=2) return 1; adj[u][deg[u]++]=v; adj[v][deg[v]++]=u; }
    for(int v=0;v<n;v++) col[v]=-1; col[0]=0; int bip=1, q[MAXN], h=0, tl=0; q[tl++]=0;
    while(h<tl){ int v=q[h++]; for(int i=0;i<deg[v];i++){ int w=adj[v][i]; if(col[w]<0){col[w]=1-col[v]; q[tl++]=w;} else if(col[w]==col[v]) bip=0; } }
    if(tl<n){ printf("%s disconnected\n",name); continue; }
    int found=0,none=0,unk=0,targets=0; static char buf[65536]; int bl=0; buf[0]=0;
    for(int t=1;t<n;t++){
      if(bip && col[t]==col[0]) continue;
      targets++; tgt=t; memset(vis,0,sizeof vis); vis[0]=1; path[0]=0; nodes=0; aborted=0;
      /* randomized short tries first (heavy-tailed run times), then the long exhaustive search */
      int r=posa(t, posasteps); long long sv=limit;
      if(r){ memset(vis,0,sizeof vis); }
      for(int a=0;!r&&a<2*restarts;a++){ limit = a<restarts ? rlimit/10 : rlimit; randomized=1;
        memset(vis,0,sizeof vis); vis[0]=1; nodes=0; aborted=0; r=dfs(0,1);
        if(!r && !aborted) break; }           /* a complete search without a path settles it */
      limit=sv;
      if(!r && aborted){ randomized=0; memset(vis,0,sizeof vis); vis[0]=1; nodes=0; aborted=0; r=dfs(0,1); }
      if(r){ found++;
        /* verify the path */
        int ok = path[n-1]==t; static int seen[MAXN]; memset(seen,0,sizeof seen);
        for(int i=0;i<n;i++){ if(seen[path[i]]) ok=0; seen[path[i]]=1; }
        for(int i=0;i+1<n;i++){ int e=0; for(int j=0;j<deg[path[i]];j++) if(adj[path[i]][j]==path[i+1]) e=1; if(!e) ok=0; }
        if(!ok){ printf("BUG %s t=%d\n",name,t); return 2; }
      } else if(aborted){ unk++; if(bl<65000) bl+=snprintf(buf+bl,65536-bl,"  UNKNOWN 0-%d (%lld nodes)\n",t,nodes); }
      else { none++; if(bl<65000) bl+=snprintf(buf+bl,65536-bl,"  NONE 0-%d (%lld nodes)\n",t,nodes); }
    }
    printf("%s n=%d m=%d bipartite=%d targets=%d found=%d none=%d unknown=%d\n%s",name,n,m,bip,targets,found,none,unk,buf);
    fflush(stdout);
  }
  return 0;
}
