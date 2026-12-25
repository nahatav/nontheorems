/* Simulated annealing for arXiv 1805.09661, Problem 4: maximise lambda_2(D) - (n/2 - 2) over connected graphs on n
   vertices by single edge flips (disconnecting moves rejected). Restarts alternate between random graphs of random
   density and perturbed complete bipartite graphs K_{a,n-a}. A positive value would be a counterexample: it is printed
   as CANDIDATE with graph6 at once. usage: d2anneal n seconds seed */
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
static int n, A[MX][MX];
static unsigned long long rs; static unsigned long long rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static double score(void){
  static double D[MX][MX]; int dist[MX][MX];
  for (int s = 0; s < n; s++){ for (int i = 0; i < n; i++) dist[s][i] = -1; dist[s][s] = 0; int q[MX], h = 0, t = 0; q[t++] = s;
    while (h < t){ int x = q[h++]; for (int y = 0; y < n; y++) if (A[x][y] && dist[s][y] < 0){ dist[s][y] = dist[s][x] + 1; q[t++] = y; } }
    if (t < n) return -1e18; }
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) D[i][j] = dist[i][j];
  double ev[MX]; eig(D, n, ev); double e1 = -1e18, e2 = -1e18;
  for (int i = 0; i < n; i++){ if (ev[i] > e1){ e2 = e1; e1 = ev[i]; } else if (ev[i] > e2) e2 = ev[i]; }
  return e2 - (n/2.0 - 2);
}
static void g6(char *out){ int k = 0, bit = 0, c = 0; out[k++] = 63 + n;
  for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ c = (c << 1) | A[i][j]; if (++bit == 6){ out[k++] = 63 + c; bit = 0; c = 0; } }
  if (bit){ c <<= (6 - bit); out[k++] = 63 + c; } out[k] = 0; }
int main(int argc, char **argv){
  n = atoi(argv[1]); double secs = atof(argv[2]); rs = 0x9E3779B97F4A7C15ULL ^ (unsigned long long)atoll(argv[3]) * 2654435761ULL;
  time_t t0 = time(0); double best = -1e18; char bg[256] = ""; long runs = 0, evals = 0;
  while (difftime(time(0), t0) < secs){
    runs++; memset(A, 0, sizeof A);
    if (runs % 2){ double p = 0.15 + 0.7 * (rnd() % 1000) / 1000.0; for (int i = 0; i < n; i++) for (int j = i+1; j < n; j++) if (rnd() % 1000 < p * 1000) A[i][j] = A[j][i] = 1; }
    else { int a = n/2 - (int)(rnd() % 3); for (int i = 0; i < n; i++) for (int j = i+1; j < n; j++) if ((i < a) != (j < a)) A[i][j] = A[j][i] = 1;
      for (int f = 0; f < 1 + (int)(rnd() % 4); f++){ int i = rnd() % n, j = rnd() % n; if (i != j){ A[i][j] ^= 1; A[j][i] = A[i][j]; } } }
    double cur = score(); if (cur < -1e17){ for (int i = 0; i < n; i++) for (int j = i+1; j < n; j++) A[i][j] = A[j][i] = 1; cur = score(); }
    double T = 0.3;
    for (int it = 0; it < 4000; it++, T *= 0.9985){
      int i = rnd() % n, j = rnd() % n; if (i == j) continue;
      A[i][j] ^= 1; A[j][i] = A[i][j]; double s = score(); evals++;
      if (s >= cur || (s > -1e17 && exp((s - cur) / T) * 4294967296.0 > (rnd() & 0xffffffffULL))) cur = s; else { A[i][j] ^= 1; A[j][i] = A[i][j]; }
      if (cur > best){ best = cur; g6(bg); if (best > 1e-9){ printf("CANDIDATE %s excess %.12f\n", bg, best); fflush(stdout); } }
    }
  }
  printf("n=%d runs=%ld evals=%ld best excess %.12f %s\n", n, runs, evals, best, bg); printf("done\n");
}
