/* grunbaum: Grunbaum's conjecture (1974) on longest cycles and paths, as in arXiv 2602.19669 (Kashima, Ozeki, Zhang) and
   google-deepmind/formal-conjectures (Arxiv/2602.19669, open).
     Gamma(n; k): graphs on n vertices whose longest cycle has n - k vertices and in which every induced subgraph on
                  n - k vertices is Hamiltonian.  Pi(n; k): the same with "longest path" and "traceable".
   Grunbaum conjectured both classes are empty for n > k >= 2. Kashima, Ozeki and Zhang prove Gamma(n; k) empty for
   n < k^2 + 2k + 3 and Pi(n; k) empty for n < k^2 + 2k + 2, so for k = 2 the first open orders are 11 and 10.
   Usage: grunbaum cycle|path k < graph6. A graph is reported (MEMBER) if it lies in the class. For k = 1 the cycle
   class is the hypohamiltonian graphs (the Petersen graph is the only one on 10 vertices): a control.
   Each vertex needs degree >= k + 2 (cycle) or k + 1 (path) for the induced subgraphs to qualify, so callers can
   pass geng -d accordingly. Order of tests: first look for a cycle (path) longer than n - k by backtracking (dense
   graphs fail fast), then test every induced subgraph on n - k vertices. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned int W;
static int n, K, want_cycle; static W adj[24];
static int target, start;

static W reach(W from, W allowed){ W seen = from, fr = from; while (fr){ W nx = 0; for (W f = fr; f; f &= f - 1) nx |= adj[__builtin_ctz(f)]; nx &= allowed & ~seen; seen |= nx; fr = nx; } return seen; }
/* extend a path ending at v with vertex set used, inside allowed; succeed when the path has >= target vertices
   (and, for cycles, closes back to start) */
static int dfs(int v, W used, int len, W allowed){
  if (len >= target){ if (!want_cycle) return 1; if (adj[v] >> start & 1) return 1; }
  W cand = adj[v] & allowed & ~used; if (!cand) return 0;
  if (len + __builtin_popcount(reach(cand, allowed & ~used)) < target) return 0;
  for (W f = cand; f; f &= f - 1){ int u = __builtin_ctz(f); if (dfs(u, used | 1u << u, len + 1, allowed)) return 1; }
  return 0;
}
/* is there a cycle (path) with at least t vertices inside allowed? */
static int has_long(W allowed, int t){
  target = t;
  for (W f = allowed; f; f &= f - 1){ start = __builtin_ctz(f);
    W a = want_cycle ? (allowed & ~((1u << start) - 1)) : allowed;    /* cycles through their smallest vertex */
    if (__builtin_popcount(a) < t) break;
    if (dfs(start, 1u << start, 1, a)) return 1; }
  return 0;
}

int main(int argc, char **argv){
  if (argc < 3){ fprintf(stderr, "usage: grunbaum cycle|path k\n"); return 1; }
  want_cycle = !strcmp(argv[1], "cycle"); K = atoi(argv[2]);
  char line[256]; long ng = 0, longok = 0, members = 0;
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; if (n < 3 || n > 24) continue;
    memset(adj, 0, sizeof adj); int bit = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ adj[i] |= 1u << j; adj[j] |= 1u << i; } bit++; }
    ng++;
    int s = n - K; W all = (1u << n) - 1;
    if (has_long(all, s + 1)) continue;          /* longest cycle (path) longer than n - k */
    longok++;
    int ok = 1;                                  /* every induced subgraph on n - k vertices Hamiltonian (traceable) */
    for (W d = (1u << K) - 1; d <= all && ok; ){
      if (!has_long(all & ~d, s)) ok = 0;
      W c = d & -d, r = d + c; d = (((r ^ d) >> 2) / c) | r; if (K == 0) break;
    }
    if (ok){ members++; printf("MEMBER %s n=%d k=%d %s\n", line, n, K, want_cycle ? "cycle" : "path"); fflush(stdout); }
  }
  printf("graphs=%ld no %s longer than n-k=%ld members=%ld\n", ng, want_cycle ? "cycle" : "path", longok, members);
}
