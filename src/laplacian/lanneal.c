/* lanneal: simulated annealing for one of the 68 Brankov-Hansen-Stevanovic bounds (bhs_bounds.h), aimed at the open
   Bounds 44 and 46. Maximises (mu - bound)/mu over connected graphs on n vertices by toggling edges (a toggle that
   disconnects the graph is rejected), restarting from random trees with extra edges. Prints the best margin per
   restart batch, and CANDIDATE with the graph6 string whenever mu exceeds the bound by more than 1e-9.
   Usage: lanneal BOUND n seconds seed */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MX 48
static void eig(double a[MX][MX], int N, double *d){
  double e[MX];
  for (int i = N-1; i > 0; i--){
    int l = i-1; double h = 0, scale = 0;
    if (l > 0){
      for (int k = 0; k <= l; k++) scale += fabs(a[i][k]);
      if (scale == 0) e[i] = a[i][l];
      else {
        for (int k = 0; k <= l; k++){ a[i][k] /= scale; h += a[i][k]*a[i][k]; }
        double f = a[i][l], g = f >= 0 ? -sqrt(h) : sqrt(h);
        e[i] = scale*g; h -= f*g; a[i][l] = f-g; f = 0;
        for (int j = 0; j <= l; j++){
          g = 0; for (int k = 0; k <= j; k++) g += a[j][k]*a[i][k];
          for (int k = j+1; k <= l; k++) g += a[k][j]*a[i][k];
          e[j] = g/h; f += e[j]*a[i][j];
        }
        double hh = f/(h+h);
        for (int j = 0; j <= l; j++){ f = a[i][j]; e[j] = g = e[j]-hh*f; for (int k = 0; k <= j; k++) a[j][k] -= f*e[k] + g*a[i][k]; }
      }
    } else e[i] = a[i][l];
    d[i] = h;
  }
  for (int i = 0; i < N; i++) d[i] = a[i][i];
  for (int i = 1; i < N; i++) e[i-1] = e[i]; e[N-1] = 0;
  for (int l = 0; l < N; l++){
    int iter = 0, m;
    do {
      for (m = l; m < N-1; m++){ double dd = fabs(d[m]) + fabs(d[m+1]); if (fabs(e[m]) <= 1e-15*dd) break; }
      if (m != l){
        if (iter++ == 60) break;
        double g = (d[l+1]-d[l])/(2*e[l]), r = hypot(g, 1.0);
        g = d[m]-d[l] + e[l]/(g + (g >= 0 ? fabs(r) : -fabs(r)));
        double s = 1, c = 1, p = 0; int i;
        for (i = m-1; i >= l; i--){
          double f = s*e[i], b = c*e[i];
          e[i+1] = (r = hypot(f, g));
          if (r == 0){ d[i+1] -= p; e[m] = 0; break; }
          s = f/r; c = g/r; g = d[i+1]-p; r = (d[i]-g)*s + 2*c*b; d[i+1] = g + (p = s*r); g = c*r - b;
        }
        if (r == 0 && i >= l) continue;
        d[l] -= p; e[l] = g; e[m] = 0;
      }
    } while (m != l);
  }
}

#include <time.h>
#include "bhs_bounds.h"
static int n, K, A[MX][MX], deg[MX];
static unsigned long long rs;
static unsigned rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }
static double urand(void){ return (rnd() & 0xffffff)/16777216.0; }
static int connected(void){ int seen[MX] = {0}, st[MX], t = 0, c = 1; seen[0] = 1; st[t++] = 0;
  while (t){ int x = st[--t]; for (int y = 0; y < n; y++) if (A[x][y] && !seen[y]){ seen[y] = 1; c++; st[t++] = y; } } return c == n; }
static double score(double *mu_out, double *b_out){
  static double L[MX][MX]; double m[MX], ev[MX];
  for (int i = 0; i < n; i++){ int s = 0; for (int j = 0; j < n; j++) if (A[i][j]) s += deg[j]; m[i] = (double)s/deg[i]; }
  double b = -1e18; clamped = 0;
  if (K <= 32){ for (int i = 0; i < n; i++){ double t = vb(K, deg[i], m[i]); if (t > b) b = t; } }
  else for (int i = 0; i < n; i++) for (int j = i+1; j < n; j++) if (A[i][j]){ double t = eb(K, deg[i], m[i], deg[j], m[j]); if (t > b) b = t; }
  for (int i = 0; i < n; i++){ for (int j = 0; j < n; j++) L[i][j] = A[i][j] ? -1 : 0; L[i][i] = deg[i]; }
  eig(L, n, ev); double mu = ev[0]; for (int i = 1; i < n; i++) if (ev[i] > mu) mu = ev[i];
  *mu_out = mu; *b_out = b; return clamped ? -1 : (mu - b)/mu;
}
static void g6(char *out){ int k = 0, bit = 0, v = 0; out[k++] = (char)(n + 63);
  for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ v = (v << 1) | A[i][j]; if (++bit == 6){ out[k++] = (char)(v + 63); bit = 0; v = 0; } }
  if (bit){ v <<= (6 - bit); out[k++] = (char)(v + 63); } out[k] = 0; }
static void toggle(int i, int j){ int e = A[i][j]; A[i][j] = A[j][i] = !e; deg[i] += e ? -1 : 1; deg[j] += e ? -1 : 1; }
int main(int argc, char **argv){
  if (argc < 5){ fprintf(stderr, "usage: lanneal BOUND n seconds seed\n"); return 1; }
  K = atoi(argv[1]); n = atoi(argv[2]); double secs = atof(argv[3]); rs = 88172645463325252ULL ^ (unsigned long long)atoll(argv[4]) * 2654435761ULL;
  time_t t0 = time(0); double best = -1e9; char bg[64]; long restarts = 0, evals = 0;
  while (difftime(time(0), t0) < secs){
    memset(A, 0, sizeof A); memset(deg, 0, sizeof deg); restarts++;
    for (int v = 1; v < n; v++) toggle(v, rnd() % v);
    int extra = rnd() % (2*n); for (int e = 0; e < extra; e++){ int i = rnd() % n, j = rnd() % n; if (i != j && !A[i][j]) toggle(i, j); }
    double mu, b, cur = score(&mu, &b), T = 0.02;
    for (int it = 0; it < 20000; it++, T *= 0.9997){
      int i = rnd() % n, j = rnd() % n; if (i == j) continue;
      toggle(i, j); if (!connected()){ toggle(i, j); continue; }
      double s = score(&mu, &b); evals++;
      if (s >= cur || urand() < exp((s - cur)/T)){ cur = s;
        if (s > best){ best = s; g6(bg); }
        if (s > 1e-9){ char g[64]; g6(g); printf("CANDIDATE bound %d n=%d %s mu=%.9f bound=%.9f\n", K, n, g, mu, b); fflush(stdout); }
      } else toggle(i, j);
    }
  }
  printf("bound %d n=%d restarts=%ld evals=%ld best (mu-bound)/mu = %.6f %s\n", K, n, restarts, evals, best, bg);
}
