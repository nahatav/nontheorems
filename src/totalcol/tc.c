/* Total colouring conjecture (Behzad 1965, Vizing 1964): chi''(G) <= Delta + 2. Proved for Delta <= 5 (Kostochka) and
   for Delta >= 3n/4 (Hilton and Hind 1993), so a counterexample has Delta >= 6 and n >= 9. For each graph (graph6 on
   stdin) with Delta >= 6, colours the total graph (vertices + edges; adjacent or incident elements conflict) with
   Delta + 2 colours by exact DSATUR backtracking. With the argument 'all', tests every graph and also counts those that
   need Delta + 2 (Type 2) as a control.
   Every colouring found is verified. Prints COUNTEREXAMPLE for a graph with no (Delta+2)-total colouring.
   usage: geng -c n | tc        geng -c n | tc all */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static int N, K; static u64 adj[64]; static int col[64];
static long nodes;
static int dsatur(int done){
  nodes++;
  if (done == N) return 1;
  int best = -1, bs = -1, bd = -1;
  for (int v = 0; v < N; v++) if (col[v] < 0){
    u64 used = 0; for (u64 m = adj[v]; m; m &= m - 1){ int u = __builtin_ctzll(m); if (col[u] >= 0) used |= 1ULL << col[u]; }
    int s = __builtin_popcountll(used), d = __builtin_popcountll(adj[v]);
    if (s > bs || (s == bs && d > bd)){ bs = s; bd = d; best = v; } }
  u64 used = 0; for (u64 m = adj[best]; m; m &= m - 1){ int u = __builtin_ctzll(m); if (col[u] >= 0) used |= 1ULL << col[u]; }
  int maxc = -1; for (int v = 0; v < N; v++) if (col[v] > maxc) maxc = col[v];
  for (int c = 0; c < K && c <= maxc + 1; c++) if (!(used >> c & 1)){   /* symmetry: new colour only once */
    col[best] = c; if (dsatur(done + 1)) return 1; col[best] = -1; }
  return 0;
}
static int colourable(int k){ K = k; for (int i = 0; i < N; i++) col[i] = -1; nodes = 0; int r = dsatur(0);
  if (r) for (int v = 0; v < N; v++) for (u64 m = adj[v]; m; m &= m - 1) if (col[__builtin_ctzll(m)] == col[v]){ printf("BUG invalid colouring\n"); exit(1); }
  return r; }
int main(int argc, char **argv){
  char line[256]; long ng = 0, tested = 0, type2 = 0, cex = 0; int want_type = argc > 1;
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    int n = line[0] - 63, eu[64], ev[64], m = 0, deg[16] = {0}, bit = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ eu[m] = i; ev[m] = j; m++; deg[i]++; deg[j]++; } bit++; }
    ng++; int D = 0; for (int i = 0; i < n; i++) if (deg[i] > D) D = deg[i];
    if (D < 6 && !want_type) continue;
    if (n + m > 64){ printf("SKIP too large %s\n", line); continue; }
    tested++; N = n + m; memset(adj, 0, sizeof adj);
    for (int e = 0; e < m; e++){ int a = eu[e], b = ev[e], x = n + e;
      adj[a] |= 1ULL << b; adj[b] |= 1ULL << a;                       /* adjacent vertices */
      adj[a] |= 1ULL << x; adj[x] |= 1ULL << a; adj[b] |= 1ULL << x; adj[x] |= 1ULL << b;   /* incidence */
      for (int f = 0; f < e; f++) if (eu[f] == a || ev[f] == a || eu[f] == b || ev[f] == b){ adj[x] |= 1ULL << (n + f); adj[n + f] |= 1ULL << x; } }
    if (want_type && !colourable(D + 1)) type2++;          /* Type 2 count only with 'all' (proving it is slow) */
    if (!colourable(D + 2)){ cex++; printf("COUNTEREXAMPLE %s Delta=%d\n", line, D); fflush(stdout); }
  }
  printf("graphs=%ld tested=%ld type2(needs Delta+2)=%ld counterexamples=%ld\n", ng, tested, type2, cex);
}
