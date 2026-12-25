/* Overfull conjecture (Chetwynd and Hilton 1986): a graph G with Delta(G) > n/3 is Class 2 (needs Delta + 1 edge colours)
   iff it has an overfull subgraph H with Delta(H) = Delta(G) (|V(H)| odd, |E(H)| > Delta(H) (|V(H)| - 1)/2). The "if"
   direction is easy. For each graph (graph6 on stdin) with Delta > n/3: look for such an H among induced subgraphs on
   odd vertex sets; if none, the graph must be Delta-edge-colourable: exact DSATUR on the line graph with the edges at one
   maximum-degree vertex pre-coloured 0..Delta-1 (symmetry), colouring verified. Failure prints COUNTEREXAMPLE.
   usage: geng -c n | of        geng -c n | of third   (uses Delta >= n/3: the Petersen graph minus a vertex is then flagged) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static int N, K; static u64 adj[64]; static int col[64];
static long nodes, limit;
static int dsatur(int done){
  if (++nodes > limit) return -1;
  if (done == N) return 1;
  int best = -1, bs = -1, bd = -1;
  for (int v = 0; v < N; v++) if (col[v] < 0){
    u64 used = 0; for (u64 m = adj[v]; m; m &= m - 1){ int u = __builtin_ctzll(m); if (col[u] >= 0) used |= 1ULL << col[u]; }
    int s = __builtin_popcountll(used), d = __builtin_popcountll(adj[v]);
    if (s > bs || (s == bs && d > bd)){ bs = s; bd = d; best = v; } }
  u64 used = 0; for (u64 m = adj[best]; m; m &= m - 1){ int u = __builtin_ctzll(m); if (col[u] >= 0) used |= 1ULL << col[u]; }
  for (int c = 0; c < K; c++) if (!(used >> c & 1)){ col[best] = c; int r = dsatur(done + 1); if (r) return r; col[best] = -1; }
  return 0;
}
int main(int argc, char **argv){
  int third = argc > 1 && !strcmp(argv[1], "third");
  char line[256]; long ng = 0, tested = 0, withH = 0, coloured = 0, cex = 0, undecided = 0;
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    int n = line[0] - 63, eu[64], ev[64], m = 0, deg[16] = {0}, bit = 0; unsigned nbm[16] = {0};
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ eu[m] = i; ev[m] = j; m++; deg[i]++; deg[j]++; nbm[i] |= 1u << j; nbm[j] |= 1u << i; } bit++; }
    ng++; int D = 0, hub = 0; for (int i = 0; i < n; i++) if (deg[i] > D){ D = deg[i]; hub = i; }
    if (third ? 3 * D < n : 3 * D <= n) continue;
    tested++;
    int found = 0;                                              /* overfull induced subgraph with the same Delta */
    for (unsigned S = 1; S < (1u << n) && !found; S++){
      int k = __builtin_popcount(S); if (!(k & 1) || k < 3) continue;
      int e = 0, dmax = 0; for (int v = 0; v < n; v++) if (S >> v & 1){ int d = __builtin_popcount(nbm[v] & S); e += d; if (d > dmax) dmax = d; }
      e /= 2; if (dmax == D && 2 * e > D * (k - 1)) found = 1; }
    if (found){ withH++; continue; }
    N = m; K = D; memset(adj, 0, sizeof adj);
    for (int e = 0; e < m; e++) for (int f = 0; f < e; f++) if (eu[e] == eu[f] || eu[e] == ev[f] || ev[e] == eu[f] || ev[e] == ev[f]){ adj[e] |= 1ULL << f; adj[f] |= 1ULL << e; }
    for (int e = 0; e < m; e++) col[e] = -1;
    int c = 0, pre = 0; for (int e = 0; e < m; e++) if (eu[e] == hub || ev[e] == hub){ col[e] = c++; pre++; }
    nodes = 0; limit = 2000000000L; int r = dsatur(pre);
    if (r == 1){ for (int v = 0; v < N; v++) for (u64 q = adj[v]; q; q &= q - 1) if (col[__builtin_ctzll(q)] == col[v]){ printf("BUG\n"); return 1; } coloured++; }
    else if (r == 0){ cex++; printf("COUNTEREXAMPLE %s n=%d Delta=%d: Class 2 with no overfull subgraph\n", line, n, D); fflush(stdout); }
    else { undecided++; printf("UNDECIDED %s\n", line); fflush(stdout); }
  }
  printf("graphs=%ld Delta>%sn/3: %ld, with overfull subgraph %ld, Delta-colourable %ld, counterexamples %ld, undecided %ld\n", ng, third ? "=" : "", tested, withH, coloured, cex, undecided);
}
