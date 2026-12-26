/* zhan: Thomassen's chord conjecture, Harvey's conjecture and Zhan's conjecture (as stated in arXiv 2402.04572 and in
   google-deepmind/formal-conjectures, Arxiv/2402.04572).
     Thomassen (1976): every longest cycle of a 3-connected graph has a chord.
     Harvey (2017):    every longest cycle of a 2-connected graph with minimum degree >= 3 has a chord.
     Zhan:             if G is k-connected, k >= 2, and x != y, every longest x-y path P has at least k - 1 internal
                       vertices all of whose neighbours lie on P.
   Both reduce to vertex sets. A longest cycle C has no chord exactly when its vertex set induces a cycle (G[V(C)] has
   |V(C)| edges), so Thomassen and Harvey fail iff some induced cycle has length equal to the circumference. For Zhan,
   the vertices "all of whose neighbours lie on P" depend only on V(P), so it suffices to range over the vertex sets of
   longest x-y paths. Both come from a subset dynamic program: ends[x][mask] = the vertices v such that some path from
   x with vertex set mask ends at v. Zhan is tested with k = kappa(G), the strongest case.

   Reads graph6 (n <= 16) on stdin. Prints VIOL lines and a summary. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned int W;
static int n; static W adj[16];
static W *ends;          /* ends[mask] for one start vertex */

static int connected_without(W removed){
  W left = ((1u << n) - 1) & ~removed; if (!left) return 1;
  W seen = left & -left, frontier = seen;
  while (frontier){ W nxt = 0; for (W f = frontier; f; f &= f - 1) nxt |= adj[__builtin_ctz(f)]; nxt &= left & ~seen; seen |= nxt; frontier = nxt; }
  return seen == left;
}
static int kappa(void){
  W all = (1u << n) - 1; int complete = 1;
  for (int i = 0; i < n; i++) if ((adj[i] | (1u << i)) != all) complete = 0;
  if (complete) return n - 1;
  for (int k = 0; k < n - 1; k++){
    /* any separator of size k? enumerate subsets of size k */
    for (W s = (k == 0) ? 0 : (1u << k) - 1; s < (1u << n); ){
      if (!connected_without(s)) return k;
      if (k == 0) break;
      W c = s & -s, r = s + c; s = (((r ^ s) >> 2) / c) | r;
    }
  }
  return n - 1;
}
static void paths_from(int x){
  W N = 1u << n; memset(ends, 0, sizeof(W)*N);
  ends[1u << x] = 1u << x;
  for (W mask = 0; mask < N; mask++){ W e = ends[mask]; if (!e) continue;
    for (W f = e; f; f &= f - 1){ int v = __builtin_ctz(f); for (W g = adj[v] & ~mask; g; g &= g - 1){ int u = __builtin_ctz(g); ends[mask | (1u << u)] |= 1u << u; } } }
}

int main(void){
  char line[256]; long ng = 0, t3 = 0, h2 = 0, vT = 0, vH = 0, vZ = 0, zt = 0, nchl = 0; int minzslack = 99; char gz[256] = "";
  ends = malloc(sizeof(W) << 16);
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; if (n < 3 || n > 16) continue;
    memset(adj, 0, sizeof adj); int bit = 0, deg[16] = {0};
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ adj[i] |= 1u << j; adj[j] |= 1u << i; deg[i]++; deg[j]++; } bit++; }
    ng++;
    int k = kappa(); if (k < 2) continue;
    int delta = 99; for (int i = 0; i < n; i++) if (deg[i] < delta) delta = deg[i];
    W N = 1u << n, all = N - 1;
    /* circumference: cycles through their smallest vertex x, using paths from x inside vertices >= x */
    int circ = 0;
    /* Zhan: for each x, longest x-y path vertex sets */
    int zviol = 0, zmin = 99;
    for (int x = 0; x < n; x++){
      paths_from(x);
      int best[16]; for (int y = 0; y < n; y++) best[y] = 0;
      for (W mask = 0; mask < N; mask++){ W e = ends[mask]; if (!e) continue; int s = __builtin_popcount(mask);
        for (W f = e & ~(1u << x); f; f &= f - 1){ int y = __builtin_ctz(f); if (s > best[y]) best[y] = s; }
        if (s >= 3 && !(mask & ((1u << x) - 1)) && (e & adj[x]) && s > circ) circ = s; }
      for (int y = x + 1; y < n; y++){
        int cntmin = 99;
        for (W mask = 0; mask < N; mask++) if ((ends[mask] >> y & 1) && __builtin_popcount(mask) == best[y]){
          int c = 0; for (W f = mask & ~(1u << x) & ~(1u << y); f; f &= f - 1){ int v = __builtin_ctz(f); if (!(adj[v] & ~mask)) c++; }
          if (c < cntmin) cntmin = c;
        }
        int slack = cntmin - (k - 1); if (slack < zmin) zmin = slack;
        if (slack < 0 && !zviol){ zviol = 1; printf("VIOL Zhan %s kappa=%d x=%d y=%d longest-path-vertices=%d bound-vertices=%d\n", line, k, x, y, best[y], cntmin); fflush(stdout); }
      }
    }
    zt++; if (zviol) vZ++;
    if (zmin < minzslack){ minzslack = zmin; strcpy(gz, line); }
    /* induced cycle of length circ? */
    int chordless = 0;
    for (W mask = 0; mask < N && !chordless; mask++) if (__builtin_popcount(mask) == circ){
      int ok = 1; for (W f = mask; f && ok; f &= f - 1){ if (__builtin_popcount(adj[__builtin_ctz(f)] & mask) != 2) ok = 0; }
      if (!ok) continue;
      W seen = mask & -mask, fr = seen; while (fr){ W nx = 0; for (W f = fr; f; f &= f - 1) nx |= adj[__builtin_ctz(f)]; nx &= mask & ~seen; seen |= nx; fr = nx; }
      if (seen == mask) chordless = 1;
    }
    (void)all; if (chordless) nchl++;
    if (k >= 3){ t3++; if (chordless){ vT++; printf("VIOL Thomassen %s kappa=%d circumference=%d\n", line, k, circ); fflush(stdout); } }
    if (delta >= 3){ h2++; if (chordless){ vH++; printf("VIOL Harvey %s kappa=%d delta=%d circumference=%d\n", line, k, delta, circ); fflush(stdout); } }
  }
  printf("graphs=%ld | 2-connected tested for Zhan=%ld viol=%ld min slack %d %s | 3-connected=%ld Thomassen viol=%ld | 2-connected delta>=3=%ld Harvey viol=%ld | chordless longest cycle (any 2-connected)=%ld\n",
         ng, zt, vZ, minzslack, gz, t3, vT, h2, vH, nchl);
}
