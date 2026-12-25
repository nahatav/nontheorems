/* Jia and Song conjecture (J. Inequal. Appl. 2018; stated as Conjecture 1 in the survey arXiv 2310.12777): a connected
   graph G on n >= 4 vertices other than K_n and K_n - e has remoteness rho plus second largest distance eigenvalue
   d2 at least n/(n-1) + (n - 1 - sqrt((n-1)^2 + 8))/2, with equality only for K_n minus two disjoint edges.
   rho = max over v of (sum of distances from v)/(n - 1). Reads connected graphs (graph6); prints VIOL for any graph
   below the bound by more than 1e-9 and EQUAL for equality cases other than K_n - 2e; reports the smallest margin.
   Eigenvalues: Householder + QL, as in src/sqenergy/sqen.c.   usage: geng -c n | js */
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

int main(void){
  char line[256]; long ng = 0, viol = 0, eq = 0; double best = 1e9; char bg[256] = "";
  static double D[MX][MX]; static int A[MX][MX];
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    int n = line[0] - 63, bit = 0, m = 0; memset(A, 0, sizeof A);
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ A[i][j] = A[j][i] = 1; m++; } bit++; }
    int full = n*(n-1)/2; if (n < 4 || m >= full - 1) continue;            /* exclude K_n and K_n - e */
    ng++; int dist[MX][MX];
    for (int s = 0; s < n; s++){ for (int i = 0; i < n; i++) dist[s][i] = -1; dist[s][s] = 0; int q[MX], h = 0, t = 0; q[t++] = s;
      while (h < t){ int x = q[h++]; for (int y = 0; y < n; y++) if (A[x][y] && dist[s][y] < 0){ dist[s][y] = dist[s][x] + 1; q[t++] = y; } } }
    double rho = 0; for (int v = 0; v < n; v++){ int s = 0; for (int u = 0; u < n; u++) s += dist[v][u]; if (s > rho) rho = s; } rho /= (n - 1);
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) D[i][j] = dist[i][j];
    double ev[MX]; eig(D, n, ev);
    double e1 = -1e18, e2 = -1e18; for (int i = 0; i < n; i++){ if (ev[i] > e1){ e2 = e1; e1 = ev[i]; } else if (ev[i] > e2) e2 = ev[i]; }
    double bound = (double)n / (n - 1) + (n - 1 - sqrt((double)(n-1)*(n-1) + 8)) / 2, mg = rho + e2 - bound;
    int k2e = (m == full - 2); if (k2e){ for (int i = 0; i < n; i++){ int d = 0; for (int j = 0; j < n; j++) d += A[i][j]; if (d < n - 2) k2e = 0; } }
    if (mg < -1e-9){ viol++; printf("VIOL %s margin %.12f\n", line, mg); fflush(stdout); }
    else if (mg < 1e-9 && !k2e){ eq++; printf("EQUAL %s (not K_n - 2e)\n", line); fflush(stdout); }
    if (!k2e && mg < best){ best = mg; strcpy(bg, line); }
  }
  printf("graphs=%ld violations=%ld other-equality=%ld smallest margin (excluding K_n-2e)=%.12f %s\n", ng, viol, eq, best, bg);
}
