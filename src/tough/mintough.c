/* mintough: Dallard, Fernandez, Katona, Milanic, Varga, Conjecture 1.2 of arXiv 2210.00383: no non-complete chordal graph
   is minimally t-tough for t > 1/2. Katona and Varga proved 1/2 < t <= 1; t > 1 is open (google-deepmind/
   formal-conjectures, Arxiv/2603.05100). G is minimally t-tough if its toughness is t and deleting any edge lowers it.
   Toughness t(G) = min |S| / c(G - S) over vertex sets S with c(G - S) >= 2 (G non-complete), computed exactly as a
   fraction over all 2^n sets. Reads graph6 (n <= 16) on stdin. Default: chordal graphs only; "all" also tests the
   non-chordal ones and checks minimality for every t (a control: minimally t-tough graphs with t > 1 exist in
   general, and chordal ones with t <= 1/2). By default minimality is tested only when t > 1/2. Prints MINTOUGH lines for
   chordal graphs with t > 1/2 (counterexamples) and a summary. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned int W;
static int n; static W adj[16];

static int comps(W set, W g[]){ int c = 0; W left = set;
  while (left){ W seen = left & -left, fr = seen; while (fr){ W nx = 0; for (W f = fr; f; f &= f - 1) nx |= g[__builtin_ctz(f)]; nx &= left & ~seen; seen |= nx; fr = nx; } left &= ~seen; c++; }
  return c; }
static void tough(W g[], int *a, int *b){            /* t = a/b; complete: a = -1 */
  W all = (1u << n) - 1; int ba = -1, bb = 1;
  for (W s = 0; s < all; s++){ int c = comps(all & ~s, g); if (c < 2) continue; int k = __builtin_popcount(s);
    if (ba < 0 || (long)k * bb < (long)ba * c){ ba = k; bb = c; } }
  *a = ba; *b = bb; }
static int chordal(void){ W left = (1u << n) - 1;
  while (left){ int found = -1;
    for (W f = left; f; f &= f - 1){ int v = __builtin_ctz(f); W nb = adj[v] & left; int ok = 1;
      for (W h = nb; h && ok; h &= h - 1){ int u = __builtin_ctz(h); if ((nb & ~(1u << u)) & ~adj[u]) ok = 0; }
      if (ok){ found = v; break; } }
    if (found < 0) return 0;
    left &= ~(1u << found); }
  return 1; }

int main(int argc, char **argv){
  int all_graphs = argc > 1 && !strcmp(argv[1], "all");
  char line[256]; long ng = 0, nch = 0, nmin = 0, nminhalf = 0, nmin_nonch1 = 0, cex = 0, tgt1 = 0;
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; if (n < 2 || n > 16) continue;
    memset(adj, 0, sizeof adj); int bit = 0, m = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ adj[i] |= 1u << j; adj[j] |= 1u << i; m++; } bit++; }
    ng++;
    if (m == n*(n-1)/2) continue;
    int ch = chordal(); if (!ch && !all_graphs) continue;
    if (ch) nch++;
    int a, b; tough(adj, &a, &b);
    if (ch && 2*a > b) tgt1++;
    if (ch && !all_graphs && 2*a <= b) continue;     /* Katona and Varga settle t <= 1; t <= 1/2 needs no check */
    int minimal = 1;
    for (int i = 0; i < n && minimal; i++) for (W f = adj[i] & ~((2u << i) - 1); f && minimal; f &= f - 1){ int j = __builtin_ctz(f);
      adj[i] &= ~(1u << j); adj[j] &= ~(1u << i);
      int a2, b2; tough(adj, &a2, &b2);
      adj[i] |= 1u << j; adj[j] |= 1u << i;
      if (!((long)a2 * b < (long)a * b2)) minimal = 0; }
    if (!minimal) continue;
    nmin++;
    if (ch){ if (2*a > b){ cex++; printf("MINTOUGH chordal %s t=%d/%d\n", line, a, b); fflush(stdout); } else nminhalf++; }
    else if (a > b){ nmin_nonch1++; if (nmin_nonch1 <= 3) printf("control non-chordal minimally tough %s t=%d/%d\n", line, a, b); }
  }
  printf("graphs=%ld chordal non-complete=%ld (toughness > 1/2: %ld) | minimally tough=%ld: chordal with t <= 1/2 %ld, chordal with t > 1/2 %ld, non-chordal with t > 1 %ld\n",
         ng, nch, tgt1, nmin, nminhalf, cex, nmin_nonch1);
}
