/* fcut: the forest cut conjecture of arXiv 2409.17724 (Chernyshev, Rauch, Rautenbach, "Forest cuts in sparse graphs"),
   as stated in google-deepmind/formal-conjectures (Arxiv/2409.17724, marked open): every graph on n vertices with
   fewer than 3n - 6 edges has a forest cut, a vertex set S that induces a forest and whose removal leaves a
   disconnected graph.

   Reads graph6 (n <= 20) on stdin. For each graph with m + 6 < 3n, searches all vertex sets S (smallest first) for one
   with G[S] acyclic and G - S disconnected (at least two components). Prints NOCUT lines for graphs without one, and a
   summary. A disconnected graph has S = {} and is counted as trivially fine. Usage: fcut [max NOCUT lines] [all], where
   'all' drops the edge bound (a control: complete graphs and the octahedron have no forest cut). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned int W;
static int n; static W adj[20];

static int components(W set){            /* number of components of G[set] */
  int c = 0; W left = set;
  while (left){ W seen = left & -left, fr = seen; while (fr){ W nx = 0; for (W f = fr; f; f &= f - 1) nx |= adj[__builtin_ctz(f)]; nx &= left & ~seen; seen |= nx; fr = nx; } left &= ~seen; c++; }
  return c;
}
static int edges_in(W set){ int e = 0; for (W f = set; f; f &= f - 1) e += __builtin_popcount(adj[__builtin_ctz(f)] & set); return e / 2; }

int main(int argc, char **argv){
  int stop_after = argc > 1 ? atoi(argv[1]) : 50, ignore_bound = argc > 2 && !strcmp(argv[2], "all");
  char line[256]; long ng = 0, tested = 0, bad = 0; int maxsz = 0; char gmax[256] = "";
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; if (n < 1 || n > 20) continue;
    memset(adj, 0, sizeof adj); int m = 0, bit = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ adj[i] |= 1u << j; adj[j] |= 1u << i; m++; } bit++; }
    ng++;
    if (!ignore_bound && !(m + 6 < 3*n)) continue;
    tested++;
    W all = (1u << n) - 1;
    if (components(all) >= 2) continue;
    int found = 0, size = 0;
    for (int k = 1; k <= n - 2 && !found; k++){
      for (W s = (1u << k) - 1; s <= all && !found; ){
        if (edges_in(s) == k - components(s) && components(all & ~s) >= 2){ found = 1; size = k; }
        W c = s & -s, r = s + c; s = (((r ^ s) >> 2) / c) | r;
      }
    }
    if (!found){ bad++; if (bad <= stop_after){ printf("NOCUT %s n=%d m=%d\n", line, n, m); fflush(stdout); } }
    else if (size > maxsz){ maxsz = size; strcpy(gmax, line); }
  }
  printf("graphs=%ld tested(m+6<3n)=%ld without forest cut=%ld | largest smallest forest cut %d at %s\n", ng, tested, bad, maxsz, gmax);
}
