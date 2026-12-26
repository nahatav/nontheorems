/* extchordal: one-vertex extensions of chordal graphs. Every connected chordal graph on n vertices arises from one on
   n - 1 vertices by adding a vertex whose neighbourhood is a nonempty clique (a simplicial vertex). Reads graph6 on
   stdin and writes every such extension; pipe through `nauty-labelg -q | sort -u` to remove isomorphic copies. */
#include <stdio.h>
#include <string.h>
typedef unsigned long long U;
static int n; static U adj[64];
static void put(U cl){
  int N = n + 1; char out[400]; int p = 0; out[p++] = 63 + N;
  int bit = 0, acc = 0;
  for (int j = 1; j < N; j++) for (int i = 0; i < j; i++){
    int e = (j == n) ? (int)(cl >> i & 1) : (int)(adj[i] >> j & 1);
    acc = acc << 1 | e; if (++bit % 6 == 0){ out[p++] = 63 + acc; acc = 0; } }
  if (bit % 6){ acc <<= 6 - bit % 6; out[p++] = 63 + acc; }
  out[p] = 0; puts(out);
}
static void cliques(U cl, U cand){            /* every clique containing cl, extended by vertices of cand */
  if (cl) put(cl);
  while (cand){ int v = __builtin_ctzll(cand); cand &= cand - 1; cliques(cl | 1ULL << v, cand & adj[v]); }
}
int main(void){
  char line[400];
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; memset(adj, 0, sizeof adj); int bit = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ adj[i] |= 1ULL << j; adj[j] |= 1ULL << i; } bit++; }
    cliques(0, (n == 64) ? ~0ULL : (1ULL << n) - 1);
  }
}
