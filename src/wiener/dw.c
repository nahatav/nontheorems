/* dw: DeLaVina-Waller (2008) Conjecture 7: a connected graph G with diameter d >= 3 on n = 2d + 1 vertices has
   W(G) <= W(C_n) = n(n^2 - 1)/8. Reads connected graphs (graph6, one order per run) on stdin. Among graphs with
   n = 2d + 1, prints any with W > W(C_n) (VIOL), every graph with W = W(C_n) other than C_n (EQUAL), and the largest W
   reached with the number of edges of the graphs reaching it. */
#include <stdio.h>
#include <string.h>
#define MX 64
int main(void){
  char line[512]; long ng = 0, inclass = 0, viol = 0, eq = 0; long best = -1, nbest = 0; int bestm = 0; char bg[512] = "";
  static int adj[MX][MX], deg[MX];
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    int n = line[0] - 63, bit = 0, m = 0; memset(deg, 0, sizeof deg);
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ adj[i][deg[i]++] = j; adj[j][deg[j]++] = i; m++; } bit++; }
    ng++; if (n % 2 == 0 || n < 7) continue;
    int d = (n - 1)/2; long W = 0; int D = 0, bad = 0;
    for (int s = 0; s < n && !bad; s++){
      int dist[MX], q[MX], h = 0, t = 0; for (int i = 0; i < n; i++) dist[i] = -1; dist[s] = 0; q[t++] = s;
      while (h < t){ int x = q[h++]; for (int k = 0; k < deg[x]; k++){ int y = adj[x][k]; if (dist[y] < 0){ dist[y] = dist[x] + 1; q[t++] = y; } } }
      if (t < n){ bad = 1; break; }
      for (int i = s+1; i < n; i++){ W += dist[i]; if (dist[i] > D) D = dist[i]; }
      for (int i = 0; i < s; i++) if (dist[i] > d){ bad = 1; break; }   /* early exit: diameter too large */
      if (D > d) bad = 1;
    }
    if (bad || D != d) continue;
    inclass++;
    long Wc = (long)n*(n*n - 1)/8;
    int cyc = (m == n); for (int i = 0; i < n && cyc; i++) if (deg[i] != 2) cyc = 0;
    if (W > Wc){ viol++; printf("VIOL %s W=%ld W(C_n)=%ld m=%d\n", line, W, Wc, m); fflush(stdout); }
    else if (W == Wc && !cyc){ eq++; printf("EQUAL %s W=%ld m=%d\n", line, W, m); fflush(stdout); }
    if (W > best){ best = W; nbest = 0; bestm = m; strcpy(bg, line); }
    if (W == best) nbest++;
  }
  printf("graphs=%ld with diameter (n-1)/2: %ld; violations=%ld other-equality=%ld; max W %ld (%ld graphs, e.g. %s with %d edges)\n", ng, inclass, viol, eq, best, nbest, bg, bestm);
}
