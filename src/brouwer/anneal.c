/* Brouwer's conjecture: S_k(G) <= m + C(k+1,2) for every k, where S_k is the sum of the k largest Laplacian eigenvalues.
   Checked for all graphs with n <= 11 (literature). This searches larger n by simulated annealing on edge flips,
   maximising slack(G) = max_k (S_k - m - k(k+1)/2). Equality (slack 0) holds for threshold graphs with clique number k+1.
   Starts alternate between random graphs and random threshold graphs. Prints the best slack found and, if positive
   beyond 1e-7, the graph in graph6 as a candidate (to be rechecked exactly).  usage: anneal n seconds seed */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define MX 48
static int n; static unsigned char A[MX][MX];
static double rnd(void){ return rand() / (RAND_MAX + 1.0); }
/* eigenvalues of symmetric matrix: Householder tridiagonalisation then implicit QL (eigenvalues only) */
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
static double slack(int *kbest){
  static double L[MX][MX]; double d[MX]; int m = 0;
  for (int i = 0; i < n; i++){ int deg = 0; for (int j = 0; j < n; j++){ L[i][j] = A[i][j] ? -1 : 0; deg += A[i][j]; } L[i][i] = deg; m += deg; }
  m /= 2; eig(L, n, d); qsort(d, n, sizeof(double), cmpd);
  double S = 0, best = -1e9; int kb = 0;
  for (int k = 1; k <= n; k++){ S += d[k-1]; double v = S - m - k*(k+1)/2.0; if (v > best){ best = v; kb = k; } }
  if (kbest) *kbest = kb; return best;
}
static void g6(char *out){
  int bit = 0, byte = 0, p = 1; out[0] = 63 + n;
  for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ byte = byte << 1 | A[i][j]; if (++bit == 6){ out[p++] = 63 + byte; bit = byte = 0; } }
  if (bit){ byte <<= 6 - bit; out[p++] = 63 + byte; } out[p] = 0;
}
static void random_start(void){
  memset(A, 0, sizeof A);
  if (rnd() < 0.5){ double pr = 0.2 + 0.6*rnd(); for (int i = 0; i < n; i++) for (int j = i+1; j < n; j++) if (rnd() < pr) A[i][j] = A[j][i] = 1; }
  else { for (int v = 1; v < n; v++) if (rnd() < 0.5) for (int u = 0; u < v; u++) A[u][v] = A[v][u] = 1;   /* threshold: add dominating or isolated */
         for (int t = 0; t < 3; t++){ int i = rand()%n, j = rand()%n; if (i != j) A[i][j] = A[j][i] = !A[i][j]; } }
}
int main(int c, char **v){
  n = atoi(v[1]); double secs = atof(v[2]); srand(atoi(v[3]));
  time_t t0 = time(0); double gbest = -1e9; char gb[512] = "", buf[512]; long evals = 0; int kb = 0, gk = 0, runs = 0;
  while (difftime(time(0), t0) < secs){
    random_start(); runs++; double cur = slack(&kb), T = 0.5;
    for (int it = 0; it < 20000; it++, T *= 0.9996){
      int i = rand()%n, j = rand()%n; if (i == j) continue;
      A[i][j] = A[j][i] = !A[i][j];
      double s = slack(&kb); evals++;
      if (s >= cur || rnd() < exp((s - cur)/T)){ cur = s; if (s > gbest + 1e-12){ gbest = s; gk = kb; g6(gb); if (s > 1e-7){ printf("CANDIDATE n=%d k=%d slack=%.12f %s\n", n, kb, s, gb); fflush(stdout); } } }
      else A[i][j] = A[j][i] = !A[i][j];
    }
  }
  printf("n=%d runs=%d evals=%ld best slack=%.12f at k=%d %s\n", n, runs, evals, gbest, gk, gb);
}
