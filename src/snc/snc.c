/* Seymour's second neighbourhood conjecture: every oriented graph has a vertex v with |N++(v)| >= |N+(v)|
   (N++ = vertices at out-distance exactly 2). Holds for minimum out-degree <= 6 (Kaneko and Locke), so a counterexample
   has every out-degree >= 7 and at least 15 vertices; holds for tournaments (Fisher). Simulated annealing over oriented
   graphs on n <= 64 vertices: moves reverse, delete or add an arc; a vertex is "good" for the conjecture when
   d++ >= d+. Minimises  sum over good vertices of (d++ - d+ + 1)  (zero = counterexample, printed as CANDIDATE with its
   arcs; recheck independently). usage: snc n seconds seed  |  snc test */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <math.h>
typedef unsigned long long u64;
static int n; static u64 out[64];
static long cost(int *good){
  long c = 0; int g = 0;
  for (int v = 0; v < n; v++){
    u64 s = 0; for (u64 m = out[v]; m; m &= m - 1) s |= out[__builtin_ctzll(m)];
    s &= ~out[v] & ~(1ULL << v);
    int d1 = __builtin_popcountll(out[v]), d2 = __builtin_popcountll(s);
    if (d2 >= d1){ c += d2 - d1 + 1; g++; }
  }
  if (good) *good = g; return c;
}
static double urand(void){ return rand() / (RAND_MAX + 1.0); }
int main(int argc, char **argv){
  if (argc > 1 && !strcmp(argv[1], "test")){
    n = 7; memset(out, 0, sizeof out);                     /* Paley tournament QR(7): d+ = 3, d++ = 3 for every vertex */
    for (int v = 0; v < 7; v++) for (int q = 1; q <= 4; q *= 2) out[v] |= 1ULL << ((v + q) % 7);
    int g; long c = cost(&g); printf("QR7: good vertices %d (expect 7), cost %ld (expect 7)\n", g, c);
    n = 3; memset(out, 0, sizeof out); out[0] = 2; out[1] = 4; out[2] = 1;   /* directed triangle: d+ = 1, d++ = 1 */
    c = cost(&g); printf("C3: good %d (expect 3)\n", g);
    n = 4; memset(out, 0, sizeof out); out[0] = 2; out[1] = 4; out[2] = 8; /* path 0->1->2->3: 0, 1 good (d++ = 1); 2 not (d++ = 0); sink good (0 >= 0) */
    c = cost(&g); printf("P4: good %d (expect 3)\n", g);
    return 0; }
  n = atoi(argv[1]); double secs = atof(argv[2]); srand(atoi(argv[3]));
  time_t t0 = time(0); long best = 1L << 60; int bestgood = n; long runs = 0;
  while (difftime(time(0), t0) < secs){
    runs++; memset(out, 0, sizeof out);
    double p = 0.5 + 0.45 * urand();                       /* start: random orientation of G(n, p) */
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (urand() < p){ if (rand() & 1) out[i] |= 1ULL << j; else out[j] |= 1ULL << i; }
    long cur = cost(0); double T = 3.0;
    for (long it = 0; it < 400000 && cur > 0; it++){
      int a = rand() % n, b = rand() % n; if (a == b) continue;
      u64 A = 1ULL << a, B = 1ULL << b; u64 oa = out[a], ob = out[b];
      int r = rand() % 3;
      if (out[a] & B){ if (r == 0){ out[a] &= ~B; } else { out[a] &= ~B; out[b] |= A; } }        /* delete or reverse */
      else if (out[b] & A){ if (r == 0){ out[b] &= ~A; } else { out[b] &= ~A; out[a] |= B; } }
      else { if (r == 2) continue; if (rand() & 1) out[a] |= B; else out[b] |= A; }              /* add */
      long s = cost(0);
      if (s <= cur || urand() < exp((cur - s) / T)) cur = s; else { out[a] = oa; out[b] = ob; }
      T *= 0.99998; if (T < 0.15) T = 0.15;
      if (cur < best){ int g; cost(&g); best = cur; bestgood = g; }
    }
    if (cur == 0){ printf("CANDIDATE n=%d arcs:", n); for (int v = 0; v < n; v++) for (int w = 0; w < n; w++) if (out[v] >> w & 1) printf(" %d>%d", v, w); printf("\n"); fflush(stdout); }
  }
  printf("n=%d runs=%ld best cost %ld with %d vertices satisfying d++ >= d+\n", n, runs, best, bestgood);
}
