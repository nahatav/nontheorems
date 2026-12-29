/* Erdos-Gyarfas (#64) on vertex-transitive cubic graphs given in sparse6, one per line (header lines skipped).
   For each graph: least L in {4, 8, 16, 32, 64} with an L-cycle through vertex 0 (enough by vertex-transitivity),
   with a node budget per L. Prints a summary line per graph only when L >= 32 or on trouble; final counts on stderr. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int *adj, *dist, *vis, *q, *deg, n, L; static long long budget;
static int go(int u, int d){
  if (--budget < 0) return -1;
  if (d == L-1) return adj[3*u]==0 || adj[3*u+1]==0 || adj[3*u+2]==0;
  for (int k=0;k<3;k++){ int w=adj[3*u+k]; if (vis[w] || dist[w] > L-d-1) continue; vis[w]=1; int r=go(w,d+1); if (r) return r; vis[w]=0; }
  return 0;
}
static char line[1<<26];
int main(int argc, char **argv){
  const char *tag = argc > 1 ? argv[1] : "";
  long long cnt[70] = {0}, total = 0, bad = 0; int cap = 0, maxn = 0;
  while (fgets(line, sizeof line, stdin)){
    char *s = line; if (s[0] == '>') { char *e = strstr(s, "<<"); if (!e) continue; s = e + 2; }
    if (s[0] != ':') continue; s++;
    size_t len = strcspn(s, "\r\n"); unsigned char *p = (unsigned char*)s, *end = p + len;
    if (p[0] < 126) { n = p[0]-63; p += 1; }
    else if (p[1] < 126) { n = ((p[1]-63)<<12) | ((p[2]-63)<<6) | (p[3]-63); p += 4; }
    else { n = 0; for (int i=2;i<8;i++) n = (n<<6) | (p[i]-63); p += 8; }
    if (n > cap){ cap = n; adj=realloc(adj,3*sizeof(int)*cap); dist=realloc(dist,sizeof(int)*cap); vis=realloc(vis,sizeof(int)*cap); q=realloc(q,sizeof(int)*cap); deg=realloc(deg,sizeof(int)*cap); }
    memset(deg, 0, sizeof(int)*n);
    int k = 1; while ((1 << k) < n) k++;
    long long nbits = (long long)(end - p) * 6, pos = 0; int v = 0, ok = 1;
    #define BIT(i) ((p[(i)/6]-63) >> (5 - (i)%6) & 1)
    while (pos + 1 + k <= nbits){
      int b = BIT(pos); pos++; int x = 0; for (int i=0;i<k;i++){ x = (x<<1) | BIT(pos); pos++; }
      if (b) v++;
      if (x >= n || v >= n) break;
      if (x > v) v = x;
      else { if (deg[x] >= 3 || deg[v] >= 3 || x == v) { ok = 0; break; } adj[3*x+deg[x]++] = v; adj[3*v+deg[v]++] = x; }
    }
    for (int i=0;i<n && ok;i++) if (deg[i] != 3) ok = 0;
    total++;
    if (!ok){ bad++; printf("%s #%lld n=%d BADGRAPH\n", tag, total, n); continue; }
    if (n > maxn) maxn = n;
    for (int i=0;i<n;i++) dist[i]=1<<30;
    int h=0,t=0; dist[0]=0; q[t++]=0;
    while (h<t){ int u=q[h++]; for (int j=0;j<3;j++){ int w=adj[3*u+j]; if (dist[w]>dist[u]+1){ dist[w]=dist[u]+1; q[t++]=w; } } }
    if (t != n){ bad++; printf("%s #%lld n=%d DISCONNECTED\n", tag, total, n); continue; }
    int found = 0, timeout = 0;
    for (L=4; L<=64 && L<=n && !found; L*=2){ memset(vis,0,sizeof(int)*n); vis[0]=1; budget=4000000000LL; int r=go(0,0); if (r==1) found=L; else if (r<0){ timeout=L; break; } }
    cnt[found]++;
    if (found >= 32 || !found) printf("%s #%lld n=%d %s%d\n", tag, total, n, found ? "L=" : (timeout ? "TIMEOUT at " : "NONE up to 64, last "), found ? found : (timeout ? timeout : L/2));
    fflush(stdout);
  }
  fprintf(stderr, "%s graphs %lld bad %lld maxn %d  L4 %lld L8 %lld L16 %lld L32 %lld L64 %lld none %lld\n", tag, total, bad, maxn, cnt[4], cnt[8], cnt[16], cnt[32], cnt[64], cnt[0]);
  return 0;
}
