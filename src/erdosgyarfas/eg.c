/* Erdős–Gyárfás conjecture (Erdős Problem 64): every graph with minimum degree >= 3 has a cycle of length 2^k.
   Cubic graphs are the sparsest case; reported
   checked for cubic graphs to 29 vertices (Markström 2004). Simulated annealing over cubic graphs on n vertices with
   double-edge switches, minimising  1000*#C4 + 30*#C8 + #C16  (cycle counts by bounded DFS). When all three are zero,
   searches for C32 (and C64 if n >= 64); none found in the time limit prints CANDIDATE (then recheck independently).
   usage: eg n seconds seed          eg test   (controls) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <math.h>
#define MAXN 256
static int n, adj[MAXN][3];
static int onpath[MAXN];
static long cnt; static int L, root; static long budget;
static void dfs(int v, int len){
  if (budget-- <= 0) return;
  for (int i = 0; i < 3; i++){ int w = adj[v][i];
    if (w == root && len + 1 == L){ cnt++; continue; }
    if (w <= root || onpath[w] || len + 1 >= L) continue;
    onpath[w] = 1; dfs(w, len + 1); onpath[w] = 0; }
}
static long cycles(int len, long bud, int stop_at_one){       /* number of cycles of length len (each counted once) */
  long total = 0; L = len; budget = bud;
  for (root = 0; root < n; root++){ cnt = 0; onpath[root] = 1; dfs(root, 0); onpath[root] = 0; total += cnt;
    if (stop_at_one && total) return total; if (budget <= 0) return -1; }
  return total / 2;
}
static int has(int a, int b){ for (int i = 0; i < 3; i++) if (adj[a][i] == b) return 1; return 0; }
static void repl(int a, int old, int nw){ for (int i = 0; i < 3; i++) if (adj[a][i] == old){ adj[a][i] = nw; return; } }
static int connected(void){ int seen[MAXN] = {0}, st[MAXN], sp = 0, c = 1; seen[0] = 1; st[sp++] = 0;
  while (sp){ int v = st[--sp]; for (int i = 0; i < 3; i++){ int w = adj[v][i]; if (!seen[w]){ seen[w] = 1; c++; st[sp++] = w; } } } return c == n; }
static double score(long *c4, long *c8, long *c16){ *c4 = cycles(4, 1L<<40, 0); *c8 = cycles(8, 1L<<40, 0); *c16 = cycles(16, 1L<<40, 0); return 1000.0 * *c4 + 30.0 * *c8 + *c16; }
static void random_cubic(void){                               /* pairing model, retry until simple and connected */
  for (;;){ int pts[3*MAXN], m = 3*n; for (int i = 0; i < m; i++) pts[i] = i / 3;
    for (int i = m - 1; i > 0; i--){ int j = rand() % (i + 1), t = pts[i]; pts[i] = pts[j]; pts[j] = t; }
    int deg[MAXN] = {0}, ok = 1;
    for (int i = 0; i < m && ok; i += 2){ int a = pts[i], b = pts[i+1]; if (a == b) { ok = 0; break; }
      for (int k = 0; k < deg[a]; k++) if (adj[a][k] == b) ok = 0;
      if (ok){ adj[a][deg[a]++] = b; adj[b][deg[b]++] = a; } }
    if (ok && connected()) return; }
}
int main(int argc, char **argv){
  if (argc > 1 && !strcmp(argv[1], "test")){
    int K4[4][3] = {{1,2,3},{0,2,3},{0,1,3},{0,1,2}}; n = 4; memcpy(adj, K4, sizeof K4);
    printf("K4: C4=%ld (expect 3)\n", cycles(4, 1L<<40, 0));
    n = 8; for (int v = 0; v < 8; v++) for (int i = 0; i < 3; i++) adj[v][i] = v ^ (1 << i);
    printf("Q3: C4=%ld (expect 6) C8=%ld (expect 6)\n", cycles(4, 1L<<40, 0), cycles(8, 1L<<40, 0));
    n = 10; int P[10][3] = {{1,4,5},{0,2,6},{1,3,7},{2,4,8},{3,0,9},{0,7,8},{1,8,9},{2,9,5},{3,5,6},{4,6,7}}; memcpy(adj, P, sizeof P);
    printf("Petersen: C4=%ld (0) C5=%ld (12) C6=%ld (10) C8=%ld (15) C9=%ld (20)\n", cycles(4,1L<<40,0), cycles(5,1L<<40,0), cycles(6,1L<<40,0), cycles(8,1L<<40,0), cycles(9,1L<<40,0));
    return 0; }
  n = atoi(argv[1]); double secs = atof(argv[2]); srand(atoi(argv[3]));
  time_t t0 = time(0); long c4, c8, c16, bc4 = 0, bc8 = 0, bc16 = 0; double best = 1e18; long runs = 0;
  while (difftime(time(0), t0) < secs){
    random_cubic(); runs++; double cur = score(&c4, &c8, &c16), T = 50;
    for (int it = 0; it < 20000 && difftime(time(0), t0) < secs; it++){
      int a = rand() % n, b = adj[a][rand() % 3], c = rand() % n, d = adj[c][rand() % 3];
      if (a == c || a == d || b == c || b == d || has(a, c) || has(b, d)) continue;
      repl(a, b, c); repl(b, a, d); repl(c, d, a); repl(d, c, b);              /* ab, cd -> ac, bd */
      long n4, n8, n16; double s = connected() ? score(&n4, &n8, &n16) : 1e18;
      if (s <= cur || (s < 1e17 && rand() / (double)RAND_MAX < exp((cur - s) / T))){ cur = s; c4 = n4; c8 = n8; c16 = n16; }
      else { repl(a, c, b); repl(b, d, a); repl(c, a, d); repl(d, b, c); }
      T *= 0.9996; if (T < 0.05) T = 0.05;
      if (cur < best){ best = cur; bc4 = c4; bc8 = c8; bc16 = c16; }
      if (cur == 0){
        long c32 = cycles(32, 4000000000L, 1), c64 = n >= 64 ? cycles(64, 4000000000L, 1) : 0;
        if (c32 == 0 && c64 == 0){ printf("CANDIDATE n=%d no C4 C8 C16 C32%s; adjacency:", n, n >= 64 ? " C64" : "");
          for (int v = 0; v < n; v++) printf(" %d:%d,%d,%d", v, adj[v][0], adj[v][1], adj[v][2]); printf("\n"); fflush(stdout); }
        else printf("n=%d no C4, C8, C16 (C32 %s)\n", n, c32 < 0 ? "search budget exhausted" : "present"), fflush(stdout);
        break; }
    }
  }
  printf("n=%d runs=%ld best: C4=%ld C8=%ld C16=%ld\n", n, runs, bc4, bc8, bc16);
}
