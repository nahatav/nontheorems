/* homcol: 2-homogeneous colourings of cubic graphs. A k-homogeneous colouring is a proper vertex colouring in which
   exactly k colours appear in the open neighbourhood of every vertex. Lužar and Soták ask (Problems 5.1 and 5.2 of the
   33rd Workshop on Cycles and Colourings, arXiv 2511.02892; open in google-deepmind/formal-conjectures):
     5.1  if a cubic graph has a 2-homogeneous colouring, does it have one with at most 4 colours?
     5.2  are there only finitely many connected bridgeless cubic graphs without a 2-homogeneous colouring?
   For each cubic graph (graph6 on stdin, n <= 32) this finds the least number of colours of a 2-homogeneous colouring,
   or proves there is none, by backtracking with colours introduced in order. A graph needing 5 or more colours is a
   counterexample to 5.1 (printed as NEEDS5). Bridgeless graphs with no such colouring are printed as NONE. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned int W;
static int n, nb[32][3], order[32], pos[32], col[32], K;

static int ok_at(int v){              /* neighbourhood of v: at most 2 colours, exactly 2 once all are coloured */
  int a = col[nb[v][0]], b = col[nb[v][1]], c = col[nb[v][2]];
  int set[3], k = 0, unset = 0, xs[3] = {a, b, c};
  for (int i = 0; i < 3; i++){ if (xs[i] < 0){ unset++; continue; } int seen = 0; for (int j = 0; j < k; j++) if (set[j] == xs[i]) seen = 1; if (!seen) set[k++] = xs[i]; }
  if (k > 2) return 0;
  if (!unset && k != 2) return 0;
  return 1;
}
static int rec(int i, int used){
  if (i == n) return 1;
  int v = order[i];
  int lim = used < K ? used + 1 : K;
  for (int c = 0; c < lim; c++){
    int bad = 0; for (int j = 0; j < 3; j++) if (col[nb[v][j]] == c){ bad = 1; break; }
    if (bad) continue;
    col[v] = c;
    int good = ok_at(v); for (int j = 0; j < 3 && good; j++) good = ok_at(nb[v][j]);
    if (good && rec(i + 1, c == used ? used + 1 : used)) return 1;
    col[v] = -1;
  }
  return 0;
}
static int colourable(int k){ K = k; for (int i = 0; i < n; i++) col[i] = -1; return rec(0, 0); }
static int bridgeless(W adj[]){
  W all = (1u << n) - 1;
  for (int u = 0; u < n; u++) for (int j = 0; j < 3; j++){ int v = nb[u][j]; if (v < u) continue;
    W g[32]; memcpy(g, adj, sizeof(W) * n); g[u] &= ~(1u << v); g[v] &= ~(1u << u);
    W seen = 1, fr = 1; while (fr){ W nx = 0; for (W f = fr; f; f &= f - 1) nx |= g[__builtin_ctz(f)]; nx &= ~seen; seen |= nx; fr = nx; }
    if (seen != all) return 0; }
  return 1;
}

int main(void){
  char line[256]; long ng = 0, cnt[34] = {0}, none = 0, none_bl = 0, need5 = 0;
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; if (n < 4 || n > 32) continue;
    W adj[32]; memset(adj, 0, sizeof adj); int bit = 0, deg[32] = {0}, bad = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ adj[i] |= 1u << j; adj[j] |= 1u << i;
        if (deg[i] < 3) nb[i][deg[i]] = j;
        if (deg[j] < 3) nb[j][deg[j]] = i;
        deg[i]++; deg[j]++; } bit++; }
    for (int i = 0; i < n; i++) if (deg[i] != 3) bad = 1;
    if (bad) continue;
    ng++;
    /* BFS order, so each vertex has coloured neighbours early */
    int seen[32] = {0}, h = 0, t = 0; order[t++] = 0; seen[0] = 1;
    while (h < t){ int v = order[h++]; for (int j = 0; j < 3; j++){ int u = nb[v][j]; if (!seen[u]){ seen[u] = 1; order[t++] = u; } } }
    if (t < n) continue;                         /* disconnected */
    for (int i = 0; i < n; i++) pos[order[i]] = i;
    int k;
    if (colourable(3)) k = 3; else if (colourable(4)) k = 4; else if (colourable(n)) {
      k = 5; while (!colourable(k)) k++;
    } else k = 0;
    cnt[k]++;
    if (k == 0){ none++; if (bridgeless(adj)){ none_bl++; printf("NONE %s bridgeless\n", line); fflush(stdout); } }
    if (k >= 5){ need5++; printf("NEEDS5 %s colours=%d\n", line, k); fflush(stdout); }
  }
  printf("cubic connected=%ld | least colours 3: %ld, 4: %ld, >=5: %ld | none: %ld (bridgeless %ld)\n", ng, cnt[3], cnt[4], need5, none, none_bl);
}
