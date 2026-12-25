/* Distance Laplacian analog of Brouwer's conjecture (Y. Zhou, L. Wang, Y. Chai, Comput. Appl. Math. 44 (2025) 138):
   for a connected graph G and 1 <= r <= n - 1, U_r = (sum of the r largest eigenvalues of D^L = Tr - D) <= W(G) + C(r+2,3),
   W the Wiener index. Reads connected graphs (graph6). For each graph: the largest excess max_r (U_r - W - C(r+2,3)).
   Prints VIOL lines (excess > 1e-7) unless -q, and a summary: violating graphs, by diameter and by tree/non-tree.
   With -s: the distance signless Laplacian Tr + D instead, the Brouwer-type problem of A. Alhevaz, M. Baghipur,
   H. A. Ganie, S. Pirzada (Linear Multilinear Algebra 69, 2021) for connected graphs other than paths, r = 1..n.
   Eigenvalues: Householder + QL as in src/sqenergy/sqen.c.   usage: geng -c n | dlb [-q] [-s] */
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
  int quiet = 0, sgn = -1; for (int a = 1; a < argc; a++){ if (!strcmp(argv[a], "-q")) quiet = 1; if (!strcmp(argv[a], "-s")) sgn = 1; }
  char line[512]; long ng = 0, viol = 0, vtree = 0, bydiam[MX] = {0}, alldiam[MX] = {0}; double best = -1e18; char bg[512] = ""; int bestr = 0;
  static double L[MX][MX]; static int A[MX][MX];
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    int n = line[0] - 63, bit = 0, m = 0; memset(A, 0, sizeof A);
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ A[i][j] = A[j][i] = 1; m++; } bit++; }
    if (n < 2) continue; ng++;
    int dist[MX][MX], diam = 0; long W2 = 0;
    for (int s = 0; s < n; s++){ for (int i = 0; i < n; i++) dist[s][i] = -1; dist[s][s] = 0; int q[MX], h = 0, t = 0; q[t++] = s;
      while (h < t){ int x = q[h++]; for (int y = 0; y < n; y++) if (A[x][y] && dist[s][y] < 0){ dist[s][y] = dist[s][x] + 1; q[t++] = y; } } }
    for (int i = 0; i < n; i++){ long tr = 0; for (int j = 0; j < n; j++){ tr += dist[i][j]; if (dist[i][j] > diam) diam = dist[i][j]; L[i][j] = sgn*dist[i][j]; } L[i][i] = tr; W2 += tr; }
    double W = W2 / 2.0, ev[MX]; eig(L, n, ev);
    for (int i = 1; i < n; i++){ double x = ev[i]; int k = i - 1; while (k >= 0 && ev[k] < x){ ev[k+1] = ev[k]; k--; } ev[k+1] = x; }
    double c = 0, ex = -1e18; int er = 0;
    int rmax = sgn > 0 ? n : n - 1; if (sgn > 0 && m == n - 1){ int p = 1; for (int i = 0; i < n; i++){ int d = 0; for (int j = 0; j < n; j++) d += A[i][j]; if (d > 2) p = 0; } if (p){ ng--; continue; } }
    for (int r = 1; r <= rmax; r++){ c += ev[r-1]; double e = c - W - (double)(r+2)*(r+1)*r/6; if (e > ex){ ex = e; er = r; } }
    alldiam[diam]++;
    if (ex > 1e-7){ viol++; bydiam[diam]++; if (m == n - 1) vtree++; if (!quiet){ printf("VIOL %s diam=%d tree=%d excess %.6f at r=%d\n", line, diam, m == n - 1, ex, er); fflush(stdout); } }
    if (ex > best){ best = ex; strcpy(bg, line); bestr = er; }
  }
  printf("graphs=%ld violating=%ld (trees %ld); by diameter:", ng, viol, vtree);
  for (int d = 1; d < MX; d++) if (alldiam[d]) printf(" d%d:%ld/%ld", d, bydiam[d], alldiam[d]);
  printf(" | largest excess %.6f at r=%d %s\n", best, bestr, bg);
}
