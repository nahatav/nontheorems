/* Erdős–Nešetřil conjecture (Erdős Problem 149) at maximum degree 4: every graph with Delta <= 4 has a strong edge
   colouring (edges at distance <= 1 in the line graph get different colours) with 20 colours. Known bound 21
   (Huang, Santana, Yu 2018). Reads graph6 (use geng -D4 n mine:maxe with mine >= 21, since 20 edges trivially suffice),
   colours the square of the line graph with K colours by exact DSATUR, verifies each colouring, and prints
   COUNTEREXAMPLE for graphs needing more than K. Also reports the largest strong chromatic index seen when run with
   'max' (slow: proves lower bounds).   usage: geng -c -D4 n 21:2n | sec [K]   (default K = 20) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static int N, K; static u64 adj[64]; static int col[64];
static int dsatur(int done){
  if (done == N) return 1;
  int best = -1, bs = -1, bd = -1;
  for (int v = 0; v < N; v++) if (col[v] < 0){
    u64 used = 0; for (u64 m = adj[v]; m; m &= m - 1){ int u = __builtin_ctzll(m); if (col[u] >= 0) used |= 1ULL << col[u]; }
    int s = __builtin_popcountll(used), d = __builtin_popcountll(adj[v]);
    if (s > bs || (s == bs && d > bd)){ bs = s; bd = d; best = v; } }
  u64 used = 0; for (u64 m = adj[best]; m; m &= m - 1){ int u = __builtin_ctzll(m); if (col[u] >= 0) used |= 1ULL << col[u]; }
  int maxc = -1; for (int v = 0; v < N; v++) if (col[v] > maxc) maxc = col[v];
  for (int c = 0; c < K && c <= maxc + 1; c++) if (!(used >> c & 1)){ col[best] = c; if (dsatur(done + 1)) return 1; col[best] = -1; }
  return 0;
}
static int colourable(int k){ K = k; for (int i = 0; i < N; i++) col[i] = -1; int r = dsatur(0);
  if (r) for (int v = 0; v < N; v++) for (u64 m = adj[v]; m; m &= m - 1) if (col[__builtin_ctzll(m)] == col[v]){ printf("BUG\n"); exit(1); }
  return r; }
int main(int argc, char **argv){
  int KK = argc > 1 && strcmp(argv[1], "max") ? atoi(argv[1]) : 20, wantmax = argc > 1 && !strcmp(argv[1], "max");
  char line[256]; long ng = 0, cex = 0; int maxidx = 0; char maxg[256] = "";
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    int n = line[0] - 63, eu[64], ev[64], m = 0, bit = 0; static int A[32][32]; memset(A, 0, sizeof A);
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ if (m < 64){ eu[m] = i; ev[m] = j; } m++; A[i][j] = A[j][i] = 1; } bit++; }
    if (m > 64){ printf("SKIP %s\n", line); continue; }
    ng++; N = m; memset(adj, 0, sizeof adj);
    for (int e = 0; e < m; e++) for (int f = 0; f < e; f++){
      int a = eu[e], b = ev[e], c = eu[f], d = ev[f];
      if (a == c || a == d || b == c || b == d || A[a][c] || A[a][d] || A[b][c] || A[b][d]){ adj[e] |= 1ULL << f; adj[f] |= 1ULL << e; } }
    if (wantmax){ int k = 1; while (!colourable(k)) k++; if (k > maxidx){ maxidx = k; strcpy(maxg, line); } continue; }
    if (!colourable(KK)){ cex++; printf("COUNTEREXAMPLE %s needs more than %d colours\n", line, KK); fflush(stdout); }
  }
  if (wantmax) printf("graphs=%ld largest strong chromatic index=%d (%s)\n", ng, maxidx, maxg);
  else printf("graphs=%ld K=%d counterexamples=%ld\n", ng, KK, cex);
}
