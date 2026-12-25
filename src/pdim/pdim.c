/* arXiv 2612.35538: probabilistic metric dimension. Reads connected graphs (graph6) on stdin.
   For notion s (standard: vertex pairs), e (edge pairs), m (all pairs of vertices and edges) computes
   N_k = number of non-resolving k-sets, E[M] = sum_{k<n} p_k n/(n-k), p_k = N_k/C(n,k), and Var(M).
   M = sum_k T_k [X_k non-resolving], T_k ~ Geom((n-k)/n), X_k a uniform k-set; upward closure gives
   E[M^2] = sum_k E[T_k^2] p_k + 2 sum_{j<k} E[T_j] E[T_k] p_k.
   Prints per notion the min and max of E[M] and of Var(M), with the number of graphs attaining each
   (tolerance 1e-9) and one example. usage: geng -c n | pdim */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#define MX 16
int n, adj[MX][MX], d[MX][MX];
double C[MX+1][MX+1];
typedef struct { double v; long cnt; char ex[64]; } rec;
rec lo[3][2], hi[3][2];
static void upd(rec *r, double v, int ismin, const char *g){
  if (r->cnt == 0 || (ismin ? v < r->v - 1e-9 : v > r->v + 1e-9)) { r->v = v; r->cnt = 1; strncpy(r->ex, g, 63); }
  else if (v <= r->v + 1e-9 && v >= r->v - 1e-9) r->cnt++;
}
static unsigned char flag[1 << MX];
int main(void){
  char line[256]; long ng = 0;
  for (int i = 0; i <= MX; i++) { C[i][0] = 1; for (int j = 1; j <= i; j++) C[i][j] = C[i-1][j-1] + (j <= i-1 ? C[i-1][j] : 0); }
  while (fgets(line, sizeof line, stdin)) {
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; memset(adj, 0, sizeof adj);
    int bit = 0; const char *p = line + 1;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
      int byte = p[bit / 6] - 63; if (byte >> (5 - bit % 6) & 1) adj[i][j] = adj[j][i] = 1; bit++; }
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) d[i][j] = i == j ? 0 : adj[i][j] ? 1 : 99;
    for (int k = 0; k < n; k++) for (int i = 0; i < n; i++) for (int j = 0; j < n; j++)
      if (d[i][k] + d[k][j] < d[i][j]) d[i][j] = d[i][k] + d[k][j];
    /* elements: vertices 0..n-1, then edges */
    int ne = 0, eu[MX*MX], ev[MX*MX];
    for (int i = 0; i < n; i++) for (int j = i+1; j < n; j++) if (adj[i][j]) { eu[ne] = i; ev[ne] = j; ne++; }
    int tot = n + ne; static int code[MX*MX+MX][MX];
    for (int x = 0; x < tot; x++) for (int s = 0; s < n; s++)
      code[x][s] = x < n ? d[s][x] : (d[s][eu[x-n]] < d[s][ev[x-n]] ? d[s][eu[x-n]] : d[s][ev[x-n]]);
    int full = (1 << n) - 1;
    for (int t = 0; t < 3; t++) {
      memset(flag, 0, (size_t)1 << n);
      int a0 = t == 1 ? n : 0, a1 = t == 0 ? n : tot;
      for (int x = a0; x < a1; x++) for (int y = x+1; y < a1; y++) {
        int cm = 0; for (int s = 0; s < n; s++) if (code[x][s] == code[y][s]) cm |= 1 << s;
        flag[cm] = 1; }  /* sets inside cm do not distinguish x,y */
      for (int b = 0; b < n; b++) for (int S = full; S >= 0; S--) if (!(S >> b & 1) && flag[S | 1 << b]) flag[S] = 1;
      double N[MX+1] = {0};
      for (int S = 0; S <= full; S++) if (flag[S]) N[__builtin_popcount(S)] += 1;
      double pk[MX+1], E = 0, E2 = 0, mt[MX+1], m2[MX+1];
      for (int k = 0; k < n; k++) { double q = (double)(n-k)/n; pk[k] = N[k] / C[n][k]; mt[k] = 1/q; m2[k] = (2-q)/(q*q); E += pk[k]*mt[k]; }
      for (int k = 0; k < n; k++) { E2 += m2[k]*pk[k]; for (int j = 0; j < k; j++) E2 += 2*mt[j]*mt[k]*pk[k]; }
      double V = E2 - E*E;
      upd(&lo[t][0], E, 1, line); upd(&hi[t][0], E, 0, line); upd(&lo[t][1], V, 1, line); upd(&hi[t][1], V, 0, line);
    }
    ng++;
  }
  const char *nm[3] = {"standard", "edge", "mixed"};
  printf("graphs=%ld\n", ng);
  for (int t = 0; t < 3; t++) printf("%s: minE %.12f (%ld) %s | maxE %.12f (%ld) %s | minVar %.12f (%ld) %s | maxVar %.12f (%ld) %s\n", nm[t],
    lo[t][0].v, lo[t][0].cnt, lo[t][0].ex, hi[t][0].v, hi[t][0].cnt, hi[t][0].ex, lo[t][1].v, lo[t][1].cnt, lo[t][1].ex, hi[t][1].v, hi[t][1].cnt, hi[t][1].ex);
  return 0;
}
