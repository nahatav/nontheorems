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

/* lek: Mojallal, arXiv 2609.06442 (2026). For connected G of order n and size m, and n/2 < k <= n-2,
   S_k(G) <= (2k/n) m + (2(n-k)/n) M_{n,k} - (n-k-1), M_{n,k} = C(k+1,2) + n-k-1, equality for the pineapple PA_{n,k+1}.
   Also: the pineapple PA_{n, 1+floor(2n/3)} uniquely maximises Laplacian energy LE = sum |mu_i - 2m/n| for n > 4.
   Reads connected graphs in graph6 on stdin. */
static double lapl_le(int n, int A[MX][MX], double *mu, int *mm){
  static double L[MX][MX]; int m = 0;
  for (int i = 0; i < n; i++){ int d = 0; for (int j = 0; j < n; j++){ L[i][j] = -A[i][j]; d += A[i][j]; } L[i][i] = d; m += d; }
  m /= 2; *mm = m; eig(L, n, mu);
  for (int i = 0; i < n; i++) for (int j = i+1; j < n; j++) if (mu[j] > mu[i]){ double t = mu[i]; mu[i] = mu[j]; mu[j] = t; }
  double le = 0, av = 2.0*m/n; for (int i = 0; i < n; i++) le += fabs(mu[i] - av); return le;
}
int main(void){
  char line[256]; long ng = 0, viol = 0, oeq = 0; double best = 1e18, lemax = -1; char bg[256] = "", lebest[4][256]; int nle = 0, bk = 0;
  static int A[MX][MX]; double mu[MX]; int n = 0;
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; int bit = 0, m; memset(A, 0, sizeof A);
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1) A[i][j] = A[j][i] = 1; bit++; }
    ng++; double le = lapl_le(n, A, mu, &m);
    double S = 0;
    for (int k = 1; k <= n - 2; k++){
      S += mu[k-1]; if (2*k <= n) continue;
      double M = k*(k+1)/2.0 + n - k - 1, b = 2.0*k/n*m + 2.0*(n-k)/n*M - (n-k-1), g = b - S;
      if (g < -1e-9){ viol++; if (viol <= 20) printf("VIOL %s k=%d m=%d S_k=%.10f bound=%.10f\n", line, k, m, S, b); }
      else if (g < 1e-9){ /* equality: is G the pineapple PA_{n,k+1}? degrees: k+1-1 clique vertices of degree k, one of degree n-1, n-k-1 leaves */
        int c1 = 0, ck = 0, cn = 0; for (int i = 0; i < n; i++){ int d = 0; for (int j = 0; j < n; j++) d += A[i][j]; if (d == 1) c1++; else if (d == k) ck++; else if (d == n-1) cn++; }
        if (!(c1 == n-k-1 && ck == k && cn == 1 && m == (int)M)){ oeq++; if (oeq <= 20) printf("EQUAL-OTHER %s k=%d m=%d\n", line, k, m); } }
      if (g < best){ best = g; strcpy(bg, line); bk = k; }
    }
    if (le > lemax + 1e-9){ lemax = le; nle = 0; }
    if (le > lemax - 1e-9 && nle < 4) strcpy(lebest[nle++], line);
    fflush(stdout);
  }
  /* pineapple PA_{n,w}, w = 1 + floor(2n/3) */
  int w = 1 + (2*n)/3, mp; memset(A, 0, sizeof A);
  for (int i = 0; i < w; i++) for (int j = 0; j < w; j++) if (i != j) A[i][j] = 1;
  for (int i = w; i < n; i++) A[0][i] = A[i][0] = 1;
  double lep = lapl_le(n, A, mu, &mp);
  printf("n=%d graphs=%ld bound-violations=%ld other-equality=%ld smallest gap %.12f at k=%d %s\n", n, ng, viol, oeq, best, bk, bg);
  printf("max LE %.10f attained by %d graph(s):", lemax, nle); for (int i = 0; i < nle; i++) printf(" %s", lebest[i]);
  printf("\npineapple PA_{%d,%d} LE %.10f  -> %s\n", n, w, lep, fabs(lep - lemax) < 1e-9 ? (nle == 1 ? "unique max" : "tied max") : (lep < lemax ? "NOT MAX" : "above all?"));
}
