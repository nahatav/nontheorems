/* bekh: two conjectures of Barrett, Evans, Hall and Kempton, "New conjectures on algebraic connectivity and the
   Laplacian spread of graphs" (arXiv 2201.04225; Conjecture 1 is open in google-deepmind/formal-conjectures).
     Conjecture 1. With D(G) the vertices of eccentricity >= 3 and k = |D(G)|/2,
                   lambda_2(G) >= f_n(k) = (n - k + 1 - sqrt((n - k + 1)^2 - 4(n - 2k))) / 2.
                   It is proved for diameter <= 2 and >= 5, so only diameters 3 and 4 are tested.
     Conjecture 2. Over graphs G with diameter 3 whose complement also has diameter 3, lambda_2(G) + lambda_2(G^c) is
                   minimised by the dandelion G(0,1,n-3) (a path c-a-b with n-3 leaves on b) and its complement.
   lambda_2(G^c) = n - lambda_max(G). Reads graph6 (n <= 16) on stdin; prints VIOL lines and a summary. */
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

typedef unsigned int W;
static int n; static W adj[16];
static int ecc_of(int v, W g[]){ W seen = 1u << v, fr = seen; int d = 0; W all = (1u << n) - 1;
  while (seen != all){ W nx = 0; for (W f = fr; f; f &= f - 1) nx |= g[__builtin_ctz(f)]; nx &= ~seen; if (!nx) return 99; seen |= nx; fr = nx; d++; } return d; }
static void spectrum(W g[], double *lo2, double *hi){
  static double L[MX][MX]; double ev[MX];
  for (int i = 0; i < n; i++){ for (int j = 0; j < n; j++) L[i][j] = (g[i] >> j & 1) ? -1 : 0; L[i][i] = __builtin_popcount(g[i]); }
  eig(L, n, ev);
  for (int i = 1; i < n; i++){ double x = ev[i]; int j = i - 1; while (j >= 0 && ev[j] > x){ ev[j+1] = ev[j]; j--; } ev[j+1] = x; }
  *lo2 = ev[1]; *hi = ev[n-1];
}
static double fbound(int nn, double k){ double a = nn - k + 1; double r = a*a - 4*(nn - 2*k); if (r < 0) r = 0; return (a - sqrt(r)) / 2; }

int main(void){
  char line[256]; long ng = 0, t1 = 0, v1 = 0, eq1 = 0, t2 = 0, v2 = 0, eq2 = 0; double min1 = 1e9, min2 = 1e9; char g1[256] = "", g2[256] = "";
  double dand = -1; int dn = -1;
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; if (n < 4 || n > 16) continue;
    memset(adj, 0, sizeof adj); int bit = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ adj[i] |= 1u << j; adj[j] |= 1u << i; } bit++; }
    ng++;
    if (n != dn){ /* dandelion value for this n */
      W d[16]; memset(d, 0, sizeof d); d[0] |= 2; d[1] |= 1; d[1] |= 4; d[2] |= 2;   /* c=0, a=1, b=2 */
      for (int v = 3; v < n; v++){ d[2] |= 1u << v; d[v] |= 4; }
      double l2, mx; int save = n; spectrum(d, &l2, &mx); n = save; dand = l2 + n - mx; dn = n;
    }
    int D = 0, diam = 0; for (int v = 0; v < n; v++){ int e = ecc_of(v, adj); if (e >= 3) D++; if (e > diam) diam = e; }
    if (diam > 90) continue;                       /* disconnected: bound is 0 = lambda_2 */
    if (diam != 3 && diam != 4) continue;
    double l2, mx; spectrum(adj, &l2, &mx);
    double s = l2 - fbound(n, D / 2.0); t1++;
    if (s < min1){ min1 = s; strcpy(g1, line); }
    if (fabs(s) < 1e-9) eq1++;
    else if (s < 0){ v1++; if (v1 <= 20) printf("VIOL conj1 %s n=%d |D|=%d lambda2=%.12f bound=%.12f\n", line, n, D, l2, fbound(n, D / 2.0)); fflush(stdout); }
    if (diam == 3){
      W c[16]; W all = (1u << n) - 1; for (int i = 0; i < n; i++) c[i] = all & ~adj[i] & ~(1u << i);
      int cd = 0; for (int v = 0; v < n; v++){ int e = ecc_of(v, c); if (e > cd) cd = e; }
      if (cd == 3){ t2++; double sum = l2 + n - mx, gap = sum - dand;
        if (gap < min2){ min2 = gap; strcpy(g2, line); }
        if (fabs(gap) < 1e-9) eq2++;
        else if (gap < 0){ v2++; if (v2 <= 20) printf("VIOL conj2 %s n=%d sum=%.12f dandelion=%.12f\n", line, n, sum, dand); fflush(stdout); } }
    }
  }
  printf("graphs=%ld | conj1: diameter 3-4 tested=%ld viol=%ld equality=%ld min slack %.3e %s | conj2: diam 3 with diam-3 complement=%ld viol=%ld ties=%ld min gap %.3e %s\n",
         ng, t1, v1, eq1, min1, g1, t2, v2, eq2, min2, g2);
}
