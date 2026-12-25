/* Distance antimagic conjecture (Kamatchi and Arumugam, 2013; AIM problem list "Graph Theory: structural properties,
   labelings", Conjecture 1.45): a graph G has a bijection f: V -> {1..n} whose weights w(v) = sum of f over the open
   neighbourhood N(v) are pairwise distinct  <=>  no two vertices have the same open neighbourhood.
   ("Only if" is clear.) Reported checked for all graphs with at most 8 vertices.
   For each graph (graph6 on stdin, connected or not) with distinct open neighbourhoods: random labelings first, then an
   exhaustive backtracking search. A graph with no labeling is printed as COUNTEREXAMPLE (the search is complete).
   usage: geng n | dam            (D = {1}, open neighbourhoods)
          geng -c n | dam D      (D-antimagic, D given as digits, e.g. 01 for {0,1}, 12 for {1,2}; connected graphs;
                                  the D-neighbourhood of v is {u : d(u,v) in D}; Simanjuntak et al. 2021 conjecture) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef TRIES
#define TRIES 2000
#endif
typedef unsigned int u32;
static int n; static u32 nb[32]; static int ord[32], pos[32], lab[32], w[32], usedlab[64], lastpos[32];
static long nodes;
static int rnd_try(int tries){
  int p[32];
  for (int t = 0; t < tries; t++){
    for (int i = 0; i < n; i++) p[i] = i + 1;
    for (int i = n - 1; i > 0; i--){ int j = rand() % (i + 1), x = p[i]; p[i] = p[j]; p[j] = x; }
    int ws[32], ok = 1; static unsigned char seen[1024]; memset(seen, 0, n * n + 1);
    for (int v = 0; v < n && ok; v++){ int s = 0; for (u32 m = nb[v]; m; m &= m - 1) s += p[__builtin_ctz(m)]; ws[v] = s; if (seen[s]) ok = 0; seen[s] = 1; }
    if (ok) return 1;
  }
  return 0;
}
/* backtracking: assign labels to vertices in order ord[]; a vertex's weight is fixed once its last neighbour is labelled */
static int full[32][32], nfull[32];
static int dfs(int d){
  nodes++;
  if (d == n) return 1;
  int v = ord[d];
  for (int L = 1; L <= n; L++) if (!usedlab[L]){
    usedlab[L] = 1; lab[v] = L; int ok = 1, k;
    for (k = 0; k < nfull[d]; k++){                     /* weights completed at this depth */
      int x = full[d][k], s = 0; for (u32 m = nb[x]; m; m &= m - 1) s += lab[__builtin_ctz(m)];
      w[x] = s;
      for (int j = 0; j < n; j++) if (j != x && w[j] == s){ ok = 0; break; }
      if (!ok) break;
    }
    if (ok && dfs(d + 1)) return 1;
    for (int j = 0; j <= k && j < nfull[d]; j++) w[full[d][j]] = -1 - full[d][j];
    usedlab[L] = 0;
  }
  return 0;
}
int main(int argc, char **argv){
  int Dm = 2; if (argc > 1){ Dm = 0; for (char *c = argv[1]; *c; c++) Dm |= 1 << (*c - '0'); }
  char line[256]; long ng = 0, eligible = 0, hard = 0, cex = 0; srand(12345);
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; memset(nb, 0, sizeof nb); int bit = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ nb[i] |= 1u << j; nb[j] |= 1u << i; } bit++; }
    ng++;
    if (Dm != 2){                                     /* replace adjacency by D-neighbourhoods via BFS distances */
      u32 adj0[32]; memcpy(adj0, nb, sizeof adj0); u32 dn[32];
      for (int s = 0; s < n; s++){ int dist[32]; for (int i = 0; i < n; i++) dist[i] = -1; dist[s] = 0; int q[32], h = 0, t = 0; q[t++] = s;
        while (h < t){ int x = q[h++]; for (u32 m = adj0[x]; m; m &= m - 1){ int y = __builtin_ctz(m); if (dist[y] < 0){ dist[y] = dist[x] + 1; q[t++] = y; } } }
        dn[s] = 0; for (int i = 0; i < n; i++) if (dist[i] >= 0 && dist[i] < 31 && (Dm >> dist[i] & 1)) dn[s] |= 1u << i; }
      memcpy(nb, dn, sizeof nb);
    }
    int distinct = 1; for (int i = 0; i < n && distinct; i++) for (int j = i + 1; j < n; j++) if (nb[i] == nb[j]){ distinct = 0; break; }
    if (!distinct) continue;
    eligible++;
    if (rnd_try(TRIES)) continue;
    hard++;
    /* order: greedy, pick next the vertex that completes the most weights */
    int done[32] = {0}; for (int d = 0; d < n; d++){
      int best = -1, bs = -1; for (int v = 0; v < n; v++) if (!done[v]){ int s = 0;
        for (int x = 0; x < n; x++) if ((nb[x] >> v & 1)){ u32 rest = nb[x] & ~(1u << v); int all = 1; for (u32 m = rest; m; m &= m - 1) if (!done[__builtin_ctz(m)]) all = 0; s += all; }
        if (s > bs){ bs = s; best = v; } }
      done[best] = 1; ord[d] = best; }
    for (int i = 0; i < n; i++) pos[ord[i]] = i;
    for (int d = 0; d < n; d++) nfull[d] = 0;
    for (int x = 0; x < n; x++){ int lp = -1; for (u32 m = nb[x]; m; m &= m - 1){ int u = __builtin_ctz(m); if (pos[u] > lp) lp = pos[u]; }
      if (lp < 0){ w[x] = 0; continue; }      /* isolated vertex: weight 0, fixed */
      full[lp][nfull[lp]++] = x; }
    for (int x = 0; x < n; x++) if (nb[x]) w[x] = -1 - x;
    memset(usedlab, 0, sizeof usedlab); nodes = 0;
    if (!dfs(0)){ cex++; printf("COUNTEREXAMPLE %s (search nodes %ld)\n", line, nodes); fflush(stdout); }
  }
  printf("graphs=%ld distinct-neighbourhood=%ld needed-backtracking=%ld counterexamples=%ld\n", ng, eligible, hard, cex);
}
