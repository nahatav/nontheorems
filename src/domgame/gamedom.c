/* gamedom: the two 1/2-conjectures on the domination game (Bujtás, Iršič, Klavžar, arXiv 2010.14273; both open in
   google-deepmind/formal-conjectures). In the domination game Dominator and Staller alternately pick a vertex that
   dominates at least one new vertex; Dominator wants the game short, Staller long; gamma_g is the number of moves
   when Dominator starts and both play optimally.
     Rall's 1/2-conjecture: gamma_g(G) <= ceil(n/2) for every traceable graph G.
     Conjecture 1.2:        gamma_g(G) <= ceil(n/2) for every graph with minimum degree >= 2.
   The paper checks Conjecture 1.2 for all graphs on at most 10 vertices. Since gamma_g <= 2 gamma - 1 (gamma the
   domination number), a violation needs 2 gamma - 1 > ceil(n/2), and by default only such graphs are played out.
   Mode "all" plays every graph and counts equality cases with diameter >= 3 and minimum degree >= 2 (a control: the
   paper reports 5, 23 and 5 on 6, 8 and 9 vertices). Reads graph6 (connected, n <= 16) on stdin. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned int W;
static int n; static W adj[16], cl[16], ALL;
static signed char memo[2][1 << 16]; static unsigned stamp[2][1 << 16], cur;

static int game(W D, int dom){                 /* moves left from dominated set D, dom = Dominator to move */
  if (D == ALL) return 0;
  if (stamp[dom][D] == cur) return memo[dom][D];
  int best = dom ? 99 : -1;
  for (int v = 0; v < n; v++){ if (!(cl[v] & ~D)) continue;
    int r = 1 + game(D | cl[v], !dom);
    if (dom ? r < best : r > best) best = r; }
  stamp[dom][D] = cur; memo[dom][D] = best; return best;
}
static int domnum(void){
  for (int k = 1; k <= n; k++){
    /* subsets of size k */
    int idx[16]; for (int i = 0; i < k; i++) idx[i] = i;
    while (1){ W d = 0; for (int i = 0; i < k; i++) d |= cl[idx[i]]; if (d == ALL) return k;
      int i = k - 1; while (i >= 0 && idx[i] == n - k + i) i--; if (i < 0) break; idx[i]++; for (int j = i + 1; j < k; j++) idx[j] = idx[j-1] + 1; }
  }
  return n;
}
static int traceable(void){
  static W ends[1 << 16]; W N = 1u << n;
  for (W m = 0; m < N; m++) ends[m] = 0;
  for (int v = 0; v < n; v++) ends[1u << v] = 1u << v;
  for (W m = 1; m < N; m++){ W e = ends[m]; if (!e) continue;
    for (W f = e; f; f &= f - 1){ int v = __builtin_ctz(f); for (W g = adj[v] & ~m; g; g &= g - 1){ int u = __builtin_ctz(g); ends[m | 1u << u] |= 1u << u; } } }
  return ends[N - 1] != 0;
}
static int diameter(void){ int d = 0; for (int v = 0; v < n; v++){ W s = 1u << v, fr = s; int e = 0; while (s != ALL){ W nx = 0; for (W f = fr; f; f &= f - 1) nx |= adj[__builtin_ctz(f)]; nx &= ~s; if (!nx) return 99; s |= nx; fr = nx; e++; } if (e > d) d = e; } return d; }

int main(int argc, char **argv){
  int all = argc > 1 && !strcmp(argv[1], "all");
  char line[256]; long ng = 0, played = 0, vR = 0, v2 = 0, eq = 0, trc = 0, d2 = 0;
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; if (n < 1 || n > 16) continue;
    memset(adj, 0, sizeof adj); int bit = 0, deg[16] = {0};
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ adj[i] |= 1u << j; adj[j] |= 1u << i; deg[i]++; deg[j]++; } bit++; }
    ng++; ALL = (1u << n) - 1;
    for (int v = 0; v < n; v++) cl[v] = adj[v] | 1u << v;
    int delta = 99; for (int v = 0; v < n; v++) if (deg[v] < delta) delta = deg[v];
    int half = (n + 1) / 2;
    if (!all){ int g = domnum(); if (2*g - 1 <= half) continue; }
    cur++; int gg = game(0, 1); played++;
    int tr = -1;
    if (delta >= 2){ d2++; if (gg > half){ v2++; printf("VIOL conj1.2 %s n=%d gamma_g=%d\n", line, n, gg); fflush(stdout); }
      if (all && gg == half && diameter() >= 3) eq++; }
    if (gg > half){ tr = traceable(); if (tr){ vR++; printf("VIOL Rall %s n=%d gamma_g=%d\n", line, n, gg); fflush(stdout); } }
    else if (all && traceable()) trc++;
  }
  printf("graphs=%ld played=%ld (min degree >= 2: %ld) | Conjecture 1.2 viol=%ld | Rall viol=%ld", ng, played, d2, v2, vR);
  if (all) printf(" | equality, diameter >= 3, min degree >= 2: %ld", eq);
  printf("\n");
}
