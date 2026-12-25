/* Brouwer-type bound for the signless Laplacian (Ashraf, Omidi, Tayfeh-Rezaie 2013; claimed proved, with equality only
   for k = 1 and G a star K_{1,a} or a triangle plus isolated vertices, in arXiv 2609.31355): for every graph with m
   edges and 1 <= k <= n, the sum of the k largest eigenvalues of Q = D + A is at most m + C(k+1, 2).
   With -l: the Laplacian D - A instead (Brouwer's conjecture itself, a control). Reads graphs (graph6, any).
   Prints VIOL for excess > 1e-8 and EQUAL for |excess| <= 1e-8 outside the stated equality cases.
   Eigenvalues: Householder + QL as in src/sqenergy/sqen.c.   usage: geng n | qb [-l] */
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

int main(int argc, char **argv){
  int sg = (argc > 1 && !strcmp(argv[1], "-l")) ? -1 : 1;
  char line[512]; long ng = 0, viol = 0, eq = 0; double best = -1e18; char bg[512] = ""; int bk = 0;
  static double Q[MX][MX]; static int A[MX][MX];
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    int n = line[0] - 63, bit = 0, m = 0; memset(A, 0, sizeof A);
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ A[i][j] = A[j][i] = 1; m++; } bit++; }
    ng++; int deg[MX];
    for (int i = 0; i < n; i++){ deg[i] = 0; for (int j = 0; j < n; j++){ deg[i] += A[i][j]; Q[i][j] = sg*A[i][j]; } }
    for (int i = 0; i < n; i++) Q[i][i] = deg[i];
    double ev[MX]; eig(Q, n, ev);
    for (int i = 1; i < n; i++){ double x = ev[i]; int k = i - 1; while (k >= 0 && ev[k] < x){ ev[k+1] = ev[k]; k--; } ev[k+1] = x; }
    /* stated equality graphs: one nontrivial component that is a star K_{1,a} or K_3 */
    int nz = 0, mx = 0; for (int i = 0; i < n; i++){ if (deg[i]) nz++; if (deg[i] > mx) mx = deg[i]; }
    int stark3 = m > 0 && ((m == nz - 1 && mx == m) || (m == 3 && nz == 3));
    double c = 0;
    for (int k = 1; k <= n; k++){ c += ev[k-1]; double e = c - m - (double)k*(k+1)/2;
      if (e > 1e-8){ viol++; printf("VIOL %s k=%d excess %.10f\n", line, k, e); fflush(stdout); }
      else if (e > -1e-8 && !(sg > 0 && k == 1 && stark3)){ eq++; if (eq <= 40) printf("EQUAL %s k=%d excess %.2e\n", line, k, e); fflush(stdout); }
      if (e > best){ best = e; strcpy(bg, line); bk = k; } }
  }
  printf("graphs=%ld violations=%ld unexpected-equalities=%ld largest excess %.3e (k=%d, %s)\n", ng, viol, eq, best, bk, bg);
}
