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

/* ldw: theorems of Lin, Das and Wu, arXiv 1507.07083 (rho = remoteness, d = diameter, D-eigenvalues p1 >= ... >= pn).
   T1.1(i): d = 2  =>  rho + p3 >= (ceil(n/2) - 2)/(n-1) - 1, equality iff complete bipartite.
   T3.2:    rho + pn <= -(d^2 - d)/(2(n-1)), equality iff K_n.
   T3.6:    G != K_n  =>  p1 - rho >= (n-1 + sqrt((n-1)^2 + 8))/2 - n/(n-1), equality iff K_n - e.
   Reads connected graphs (graph6) on stdin; prints violations and equality cases outside the stated ones. */
int main(void){
  char line[256]; long ng = 0, v[3] = {0}, e[3] = {0}; double gap[3] = {1e9, 1e9, 1e9}; char gg[3][256] = {"", "", ""};
  static int A[MX][MX]; static double D[MX][MX];
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    int n = line[0] - 63, bit = 0, m = 0, deg[MX] = {0}; memset(A, 0, sizeof A);
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ A[i][j] = A[j][i] = 1; m++; deg[i]++; deg[j]++; } bit++; }
    ng++; int dist[MX][MX], dm = 0;
    for (int s = 0; s < n; s++){ for (int i = 0; i < n; i++) dist[s][i] = -1; dist[s][s] = 0; int q[MX], h = 0, t = 0; q[t++] = s;
      while (h < t){ int x = q[h++]; for (int y = 0; y < n; y++) if (A[x][y] && dist[s][y] < 0){ dist[s][y] = dist[s][x] + 1; q[t++] = y; } } }
    double rho = 0; for (int a = 0; a < n; a++){ int s = 0; for (int b = 0; b < n; b++){ s += dist[a][b]; if (dist[a][b] > dm) dm = dist[a][b]; } if (s > rho) rho = s; } rho /= (n - 1);
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) D[i][j] = dist[i][j];
    double ev[MX]; eig(D, n, ev);
    for (int i = 0; i < n; i++) for (int j = i+1; j < n; j++) if (ev[j] > ev[i]){ double t = ev[i]; ev[i] = ev[j]; ev[j] = t; }
    int full = n*(n-1)/2, isK = (m == full), isKe = (m == full - 1);
    /* complete bipartite test: diameter 2, bipartite with all cross edges */
    int col[MX]; for (int i = 0; i < n; i++) col[i] = (dist[0][i] % 2); int a1 = 0; for (int i = 0; i < n; i++) a1 += col[i];
    int isKab = (m == a1*(n - a1)); if (isKab) for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) if (col[i] != col[j] && !A[i][j]) isKab = 0;
    double g[3]; int app[3] = {dm == 2, 1, !isK}, okeq[3] = {isKab, isK, isKe};
    g[0] = rho + ev[2] - ((double)((n + 1)/2 - 2)/(n - 1) - 1);
    g[1] = -(double)(dm*dm - dm)/(2.0*(n - 1)) - (rho + ev[n-1]);
    g[2] = ev[0] - rho - ((n - 1 + sqrt((double)(n-1)*(n-1) + 8))/2 - (double)n/(n - 1));
    const char *nm[3] = {"T1.1(i)", "T3.2", "T3.6"};
    for (int k = 0; k < 3; k++){ if (!app[k]) continue;
      if (g[k] < -1e-9){ v[k]++; if (v[k] <= 10) printf("VIOL %s %s gap=%.12f\n", nm[k], line, g[k]); }
      else if (g[k] < 1e-9 && !okeq[k]){ e[k]++; if (e[k] <= 10) printf("EQUAL-OTHER %s %s\n", nm[k], line); }
      if (!okeq[k] && g[k] < gap[k]){ gap[k] = g[k]; strcpy(gg[k], line); } }
    fflush(stdout);
  }
  printf("graphs=%ld | T1.1(i) viol=%ld other-eq=%ld min gap %.6f %s | T3.2 viol=%ld other-eq=%ld min gap %.6f %s | T3.6 viol=%ld other-eq=%ld min gap %.6f %s\n",
         ng, v[0], e[0], gap[0], gg[0], v[1], e[1], gap[1], gg[1], v[2], e[2], gap[2], gg[2]);
}
