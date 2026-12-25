/* 1-2 conjecture (Przybyło and Woźniak 2010): every graph has weights w: V ∪ E -> {1,2} such that adjacent vertices get
   different sums s(v) = w(v) + sum of w(e) over edges at v. A proof is claimed in arXiv 2506.14253.
   For each graph (graph6 on stdin): local search first; if it fails, a complete backtracking search over the edges in
   order (a vertex's sum is checked once all its edges are fixed; vertex weights are tried as the two choices of a final
   +0/+1 per vertex). Prints COUNTEREXAMPLE for a graph with no weighting (search complete).
   usage: geng -c n | ot          (compile with -DTRIES=0 to test the backtracking alone) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef TRIES
#define TRIES 3000
#endif
static int n, m, eu[64], ev[64], wv[16], we[64], s[16], lastE[16], adjm[16];
static unsigned rs = 12345; static unsigned rnd(void){ rs ^= rs << 13; rs ^= rs >> 17; rs ^= rs << 5; return rs; }
static int conflicts(void){ int c = 0; for (int e = 0; e < m; e++) if (s[eu[e]] == s[ev[e]]) c++; return c; }
static void sums(void){ for (int v = 0; v < n; v++) s[v] = wv[v]; for (int e = 0; e < m; e++){ s[eu[e]] += we[e]; s[ev[e]] += we[e]; } }
static int local(void){                      /* random walk on conflicts: flip a weight at a conflicting edge */
  for (int v = 0; v < n; v++) wv[v] = 1 + (rnd() & 1);
  for (int e = 0; e < m; e++) we[e] = 1 + (rnd() & 1);
  sums(); int c = conflicts();
  for (int it = 0; it < TRIES && c; it++){
    int e; do e = rnd() % m; while (s[eu[e]] != s[ev[e]]);
    int u = eu[e], v = ev[e], r = rnd() % 3, *slot;
    if (r == 0) slot = &wv[(rnd() & 1) ? u : v];
    else if (r == 1) slot = &we[e];
    else { int f; do f = rnd() % m; while (eu[f] != u && ev[f] != u && eu[f] != v && ev[f] != v); slot = &we[f]; }
    *slot = 3 - *slot; sums(); int c2 = conflicts();
    if (c2 <= c || rnd() % 8 == 0) c = c2; else { *slot = 3 - *slot; sums(); }
  }
  return c == 0;
}
/* exact: assign edges in order 0..m-1 (sorted by larger endpoint); vertex weight of v chosen right after its last edge */
static int part[16];
static long nodes;
static int fixed[16];
static int check_vertex(int v){            /* all edges of v fixed and wv[v] chosen: compare with fixed neighbours */
  for (int u = 0; u < n; u++) if ((adjm[v] >> u & 1) && fixed[u] && part[u] == part[v]) return 0; return 1; }
static int order_v[64][16], nord[64];
static int dfs(int e){
  nodes++;
  if (e == m){ for (int v = 0; v < n; v++) if (lastE[v] < 0) wv[v] = 1;
    sums(); if (conflicts()){ printf("BUG: backtracking returned an invalid weighting\n"); exit(1); } return 1; }
  for (int w = 1; w <= 2; w++){
    we[e] = w; part[eu[e]] += w; part[ev[e]] += w;
    /* vertices whose last edge is e: choose their vertex weights (2 choices each, at most 2 vertices) */
    int k = nord[e], ok = 0;
    for (int mask = 0; mask < (1 << k) && !ok; mask++){
      int good = 1, j;
      for (j = 0; j < k; j++){ int v = order_v[e][j]; wv[v] = 1 + (mask >> j & 1); part[v] += wv[v]; fixed[v] = 1; if (!check_vertex(v)){ good = 0; j++; break; } }
      if (good && dfs(e + 1)) ok = 1;
      for (int i = 0; i < j; i++){ int v = order_v[e][i]; part[v] -= 1 + (mask >> i & 1); fixed[v] = 0; }
    }
    part[eu[e]] -= w; part[ev[e]] -= w;
    if (ok) return 1;
  }
  return 0;
}
int main(void){
  char line[256]; long ng = 0, hard = 0, cex = 0;
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; m = 0; memset(adjm, 0, sizeof adjm); int bit = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ eu[m] = i; ev[m] = j; m++; adjm[i] |= 1 << j; adjm[j] |= 1 << i; } bit++; }
    ng++; if (m == 0) continue;               /* edges come out of geng in order of larger endpoint j */
    if (local()) continue;
    hard++;
    for (int v = 0; v < n; v++) lastE[v] = -1;
    for (int e = 0; e < m; e++){ lastE[eu[e]] = e; lastE[ev[e]] = e; }
    for (int e = 0; e < m; e++) nord[e] = 0;
    for (int v = 0; v < n; v++){ if (lastE[v] < 0) continue; order_v[lastE[v]][nord[lastE[v]]++] = v; }
    memset(part, 0, sizeof part); memset(fixed, 0, sizeof fixed); nodes = 0;
    if (!dfs(0)){ cex++; printf("COUNTEREXAMPLE %s (nodes %ld)\n", line, nodes); fflush(stdout); }
  }
  printf("graphs=%ld needed-backtracking=%ld counterexamples=%ld\n", ng, hard, cex);
}
