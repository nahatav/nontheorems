/* Extremes of the two largest distance Laplacian eigenvalues, for Conjectures 5.1-5.3 of M. Aouchiche and P. Hansen,
   "Two Laplacians for the distance matrix of a graph" (GERAD G-2011-77; Linear Algebra Appl. 439, 2013).
   Reads connected graphs on one order n (graph6). For all graphs, trees, and unicyclic graphs separately it reports
   the maximum and minimum of dL1 and dL2 with up to 3 attaining graphs, and the largest multiplicity of dL1 over
   graphs other than K_n.   usage: geng -c n | dlc */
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

#define TOL 1e-7
typedef struct { double v; int cnt; char g[3][64]; } Ext;
static void upd(Ext *e, double v, const char *g, int mx){
  if (e->cnt == 0 || (mx ? v > e->v + TOL : v < e->v - TOL)){ e->v = v; e->cnt = 0; }
  if (fabs(v - e->v) <= TOL){ if (e->cnt < 3) strcpy(e->g[e->cnt], g); e->cnt++; } }
static void pr(const char *name, Ext *e){ printf("  %-22s %14.8f  attained by %d:", name, e->v, e->cnt); for (int i = 0; i < e->cnt && i < 3; i++) printf(" %s", e->g[i]); printf("\n"); }
int main(void){
  char line[512]; long ng = 0; int N = 0; int multmax = 0; long multcnt = 0; char multg[3][64];
  Ext E[3][4]; memset(E, 0, sizeof E);   /* [all/tree/unicyclic][max1,min1,max2,min2] */
  static double L[MX][MX]; static int A[MX][MX];
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    int n = line[0] - 63, bit = 0, m = 0; N = n; memset(A, 0, sizeof A);
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ A[i][j] = A[j][i] = 1; m++; } bit++; }
    ng++; int dist[MX][MX];
    for (int s = 0; s < n; s++){ for (int i = 0; i < n; i++) dist[s][i] = -1; dist[s][s] = 0; int q[MX], h = 0, t = 0; q[t++] = s;
      while (h < t){ int x = q[h++]; for (int y = 0; y < n; y++) if (A[x][y] && dist[s][y] < 0){ dist[s][y] = dist[s][x] + 1; q[t++] = y; } } }
    for (int i = 0; i < n; i++){ double tr = 0; for (int j = 0; j < n; j++){ tr += dist[i][j]; L[i][j] = -dist[i][j]; } L[i][i] = tr; }
    double ev[MX]; eig(L, n, ev);
    for (int i = 1; i < n; i++){ double x = ev[i]; int k = i - 1; while (k >= 0 && ev[k] < x){ ev[k+1] = ev[k]; k--; } ev[k+1] = x; }
    double d1 = ev[0], d2 = ev[1];
    int cls[2] = {0, -1}; int nc = 1; if (m == n - 1) cls[nc++] = 1; else if (m == n) cls[nc++] = 2;
    for (int c = 0; c < nc; c++){ Ext *e = E[cls[c]]; upd(&e[0], d1, line, 1); upd(&e[1], d1, line, 0); upd(&e[2], d2, line, 1); upd(&e[3], d2, line, 0); }
    if (m < n*(n-1)/2){ int mu = 0; for (int i = 0; i < n; i++) if (fabs(ev[i] - d1) < 1e-6 * (1 + d1)) mu++;
      if (mu > multmax){ multmax = mu; multcnt = 0; } if (mu == multmax){ if (multcnt < 3) strcpy(multg[multcnt], line); multcnt++; } }
  }
  const char *cn[3] = {"all", "trees", "unicyclic"};
  printf("n=%d graphs=%ld\n", N, ng);
  for (int c = 0; c < 3; c++){ if (!E[c][0].cnt) continue; printf(" %s:\n", cn[c]); pr("max dL1", &E[c][0]); pr("min dL1", &E[c][1]); pr("max dL2", &E[c][2]); pr("min dL2", &E[c][3]); }
  printf(" max multiplicity of dL1 (G != K_n): %d, attained by %ld:", multmax, multcnt); for (int i = 0; i < multcnt && i < 3; i++) printf(" %s", multg[i]); printf("\n");
}
