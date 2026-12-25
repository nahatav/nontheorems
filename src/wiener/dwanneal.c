/* dwanneal n seconds seed: simulated annealing for the DeLaVina-Waller conjecture. Over connected graphs on n = 2d + 1
   vertices with diameter exactly d, maximise W(G) - W(C_n) by toggling edges (moves that break connectivity or change the
   diameter are rejected). Restarts from random trees of diameter d. Prints CANDIDATE with graph6 if the gap is positive,
   and the best gap and its cut-vertex count at the end. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define MX 128
static int n, d, A[MX][MX];
static unsigned long long rs; static unsigned long long rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static long evaln(int nn){ /* W of the graph on vertices 0..nn-1 if connected with diameter <= d (= d when nn = n), else -1 */
  long W = 0; int D = 0;
  for (int s = 0; s < nn; s++){ int dist[MX], q[MX], h = 0, t = 0; for (int i = 0; i < nn; i++) dist[i] = -1; dist[s] = 0; q[t++] = s;
    while (h < t){ int x = q[h++]; for (int y = 0; y < nn; y++) if (A[x][y] && dist[y] < 0){ dist[y] = dist[x] + 1; q[t++] = y; } }
    if (t < nn) return -1; for (int i = 0; i < nn; i++){ if (dist[i] > D) D = dist[i]; if (i > s) W += dist[i]; } if (D > d) return -1; }
  return (D == d || nn < n) ? W : -1; }
static long eval(void){ return evaln(n); }
static void g6(char *out){ int k = 0, b = 0, c = 0; out[k++] = 63 + n;
  for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ c = c << 1 | A[i][j]; if (++b == 6){ out[k++] = 63 + c; b = c = 0; } }
  if (b){ out[k++] = 63 + (c << (6 - b)); } out[k] = 0; }
static int cutv(void){ int cnt = 0; for (int v = 0; v < n; v++){ int seen[MX] = {0}, q[MX], h = 0, t = 0, s = (v == 0); seen[v] = 1; seen[s] = 1; q[t++] = s;
    while (h < t){ int x = q[h++]; for (int y = 0; y < n; y++) if (A[x][y] && !seen[y]){ seen[y] = 1; q[t++] = y; } } if (t < n - 1) cnt++; } return cnt; }
static void randtree(void){ /* path of length d, then attach each remaining vertex to a random vertex keeping diameter d */
  memset(A, 0, sizeof A); for (int i = 0; i < d; i++) A[i][i+1] = A[i+1][i] = 1;
  for (int v = d + 1; v < n; v++){ for (int tries = 0; tries < 1000; tries++){ int u = rnd() % v; A[u][v] = A[v][u] = 1; if (evaln(v + 1) >= 0) break; A[u][v] = A[v][u] = 0; } } }
int main(int argc, char **argv){
  n = atoi(argv[1]); double secs = atof(argv[2]); rs = 88172645463325252ULL ^ (unsigned long long)atoll(argv[3]) * 2654435761ULL; d = (n - 1)/2;
  long Wc = (long)n*(n*n - 1)/8, best = -1000000000; char bg[2048] = ""; int bcut = 0; long runs = 0, evals = 0; time_t t0 = time(0);
  while (difftime(time(0), t0) < secs){
    randtree(); long W = eval(); runs++; double T = 2.0;
    for (int it = 0; it < 20000; it++, T *= 0.9997){
      int i = rnd() % n, j = rnd() % n; if (i == j) continue;
      A[i][j] ^= 1; A[j][i] ^= 1; long W2 = eval(); evals++;
      if (W2 < 0 || (W2 < W && exp((W2 - W)/T) * 4294967296.0 < (double)(rnd() & 0xffffffffULL))){ A[i][j] ^= 1; A[j][i] ^= 1; continue; }
      W = W2;
      if (W - Wc > best || (W - Wc == best && best >= 0 && 0)){
        best = W - Wc; g6(bg); bcut = cutv();
        if (best > 0){ printf("CANDIDATE %s W=%ld W(C_n)=%ld\n", bg, W, Wc); fflush(stdout); }
      }
    }
  }
  printf("n=%d d=%d runs=%ld evals=%ld best W - W(C_n) = %ld (cut vertices %d) %s\n", n, d, runs, evals, best, bcut, bg);
}
