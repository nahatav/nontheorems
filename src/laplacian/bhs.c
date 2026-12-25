/* bhs: the 68 conjectured upper bounds on the Laplacian spectral radius mu from Brankov, Hansen and Stevanovic,
   "Automated conjectures on upper bounds for the largest Laplacian eigenvalue of graphs", Linear Algebra Appl. 414 (2006),
   numbered as in Appendix B of arXiv 2403.18429 (which marks 38 of them still open). Bounds 1-32: mu <= max over vertices
   of f(d_v, m_v); bounds 33-68: mu <= max over edges of f(d_i, m_i, d_j, m_j); d = degree, m = average neighbour degree.
   Reads connected graphs (graph6) on stdin. Skips the eigenvalue when every bound is at least max_{uv}(d_u + d_v), an
   upper bound for mu (Anderson and Morley). A radicand below zero is clamped to 0 and the bound flagged as "clamped".
   Prints VIOL lines (first 3 per bound) and a summary per bound: violations, clamped violations, smallest slack. */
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

#include "bhs_bounds.h"
int main(void){
  char line[256]; long ng = 0, neig = 0, v[69] = {0}, vc[69] = {0}; double slack[69]; char sg[69][64];
  for (int k = 0; k < 69; k++){ slack[k] = 1e9; sg[k][0] = 0; }
  static double L[MX][MX]; int A[MX][MX];
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    int n = line[0] - 63, bit = 0, deg[MX] = {0}; memset(A, 0, sizeof A);
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ A[i][j] = A[j][i] = 1; deg[i]++; deg[j]++; } bit++; }
    ng++; if (n < 2) continue;
    double m[MX], am = 0;
    for (int i = 0; i < n; i++){ int s = 0; for (int j = 0; j < n; j++) if (A[i][j]) s += deg[j]; m[i] = (double)s/deg[i]; }
    for (int i = 0; i < n; i++) for (int j = i+1; j < n; j++) if (A[i][j] && deg[i] + deg[j] > am) am = deg[i] + deg[j];
    double rhs[69]; int cl[69], need = 0;
    for (int k = 1; k <= 68; k++){
      double b = -1e18; clamped = 0;
      if (k <= 32){ for (int i = 0; i < n; i++){ double t = vb(k, deg[i], m[i]); if (t > b) b = t; } }
      else { for (int i = 0; i < n; i++) for (int j = i+1; j < n; j++) if (A[i][j]){ double t = eb(k, deg[i], m[i], deg[j], m[j]); if (t > b) b = t; } }
      rhs[k] = b; cl[k] = clamped; if (b < am - 1e-9) need = 1;
    }
    if (!need) continue;
    neig++;
    for (int i = 0; i < n; i++){ for (int j = 0; j < n; j++) L[i][j] = A[i][j] ? -1 : 0; L[i][i] = deg[i]; }
    double ev[MX]; eig(L, n, ev); double mu = ev[0]; for (int i = 1; i < n; i++) if (ev[i] > mu) mu = ev[i];
    for (int k = 1; k <= 68; k++){
      double s = rhs[k] - mu;
      if (s < -1e-9){ if (cl[k]) vc[k]++; else { v[k]++; if (v[k] <= 3) printf("VIOL %d %s mu=%.9f bound=%.9f\n", k, line, mu, rhs[k]); } }
      else if (s < slack[k]){ slack[k] = s; strcpy(sg[k], line); }
    }
    fflush(stdout);
  }
  printf("graphs=%ld eigen=%ld\n", ng, neig);
  for (int k = 1; k <= 68; k++) printf("bound %2d: viol=%ld clamped-viol=%ld min slack %.9f %s\n", k, v[k], vc[k], slack[k] > 1e8 ? -1.0 : slack[k], sg[k]);
}
