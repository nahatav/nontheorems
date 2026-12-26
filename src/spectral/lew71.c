/* Lew's Conjecture 7.1 (arXiv 2508.04209): for every graph and 1 <= k <= n,
     S_k(L) <= m + k/2 + (1/2) sum_{i<=k} min(d_i, k),   d_1 >= d_2 >= ... the degrees,
   S_k the sum of the k largest Laplacian eigenvalues. With argument "s" the signless Laplacian Q = D + A is used.
   Reads graph6 on stdin. Prints CANDIDATE lines (slack < -1e-7, to be rechecked exactly) and a summary
   (graphs, failures, equality cases with |slack| <= 1e-9, the tightest strict case).  Same rule as src/spectral/lew71.py. */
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
static int cmpd(const void *x, const void *y){ double a = *(double*)x, b = *(double*)y; return a < b ? 1 : a > b ? -1 : 0; }

int main(int argc, char **argv){
  int signless = argc > 1 && argv[1][0] == 's';
  char line[256]; long long graphs = 0, fails = 0, tight = 0; double best = 1e9; char bestg[256] = ""; int bestk = 0;
  static double a[MX][MX]; double ev[MX];
  while (fgets(line, sizeof line, stdin)){
    int n = line[0] - 63; int deg[MX] = {0}; unsigned char A[MX][MX]; memset(A, 0, sizeof A);
    int bit = 0, pos = 1, x = 0, m = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){
      if (bit == 0){ x = line[pos++] - 63; bit = 6; }
      bit--; if (x >> bit & 1){ A[i][j] = A[j][i] = 1; deg[i]++; deg[j]++; m++; } }
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) a[i][j] = i == j ? deg[i] : (A[i][j] ? (signless ? 1 : -1) : 0);
    eig(a, n, ev); qsort(ev, n, sizeof(double), cmpd);
    int ds[MX]; memcpy(ds, deg, sizeof ds);
    for (int i = 1; i < n; i++){ int v = ds[i], j = i; while (j > 0 && ds[j-1] < v){ ds[j] = ds[j-1]; j--; } ds[j] = v; }
    double S = 0, worst = 1e9; int wk = 0;
    for (int k = 1; k <= n; k++){
      S += ev[k-1]; int ms = 0; for (int i = 0; i < k; i++) ms += ds[i] < k ? ds[i] : k;
      double sl = m + k/2.0 + ms/2.0 - S; if (sl < worst){ worst = sl; wk = k; } }
    graphs++;
    if (fabs(worst) <= 1e-9) tight++;
    if (worst < -1e-7){ fails++; if (fails <= 50){ line[strcspn(line, "\n")] = 0; printf("CANDIDATE n=%d k=%d slack=%.12f %s\n", n, wk, worst, line); fflush(stdout);} }
    else if (worst > 1e-9 && worst < best){ best = worst; bestk = wk; strcpy(bestg, line); bestg[strcspn(bestg, "\n")] = 0; }
  }
  printf("%s: graphs=%lld failures=%lld with equality=%lld closest strict slack=%.9f at k=%d graph %s\n",
         signless ? "signless" : "laplacian", graphs, fails, tight, best, bestk, bestg);
}
