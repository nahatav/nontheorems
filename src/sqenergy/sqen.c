/* Square-energy refinements of Akbari, Kumar, Mohar, Pragada, Zhang (arXiv 2506.07264). s+ (s-) = sum of squares of
   positive (negative) adjacency eigenvalues. Reads connected graphs (graph6) on stdin and tests:
     C1.2  m >= n+1  =>  s+ >= n          (proved for 2-connected and for min degree >= 2; open with a leaf)
     C9.1  unicyclic, odd cycle length k: k = 3 mod 4 => s+ > n > s- ; k = 1 mod 4 => s+ < n < s-
     C9.3  s+ = n  =>  G bipartite unicyclic
     C9.4  clique number >= 3  =>  s+ >= n
   Prints VIOL lines (candidates, recheck exactly) and the smallest margin seen for each.   usage: geng -c n | sqen */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MX 48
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

static int n, adj[MX][MX];
static void report(const char *tag, double v, const char *g){ printf("VIOL %s %.12f %s\n", tag, v, g); fflush(stdout); }
int main(void){
  char line[256]; long ng = 0, cnt[5] = {0}; double mg[5]; const char *nm[5] = {"C1.2 s+-n (m>=n+1, leaf)", "C9.1 k=3mod4 min(s+-n, n-s-)", "C9.1 k=1mod4 min(n-s+, s- -n)", "C9.3 |s+-n| (not bip. unicyclic)", "C9.4 s+-n (triangle)"};
  char ex[5][64]; for (int i = 0; i < 5; i++){ mg[i] = 1e9; ex[i][0] = 0; }
  static double M[MX][MX]; double d[MX];
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; memset(adj, 0, sizeof adj); int bit = 0, m = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ adj[i][j] = adj[j][i] = 1; m++; } bit++; }
    ng++;
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) M[i][j] = adj[i][j];
    eig(M, n, d); double sp = 0, sm = 0; for (int i = 0; i < n; i++){ if (d[i] > 1e-9) sp += d[i]*d[i]; else if (d[i] < -1e-9) sm += d[i]*d[i]; }
    int deg[MX], leaf = 0, tri = 0; for (int i = 0; i < n; i++){ deg[i] = 0; for (int j = 0; j < n; j++) deg[i] += adj[i][j]; if (deg[i] == 1) leaf = 1; }
    for (int i = 0; i < n && !tri; i++) for (int j = i+1; j < n && !tri; j++) if (adj[i][j]) for (int k = j+1; k < n; k++) if (adj[i][k] && adj[j][k]){ tri = 1; break; }
    /* bipartite? */
    int col[MX], bip = 1, st[MX], sp_ = 0; for (int i = 0; i < n; i++) col[i] = -1; col[0] = 0; st[sp_++] = 0;
    while (sp_){ int v = st[--sp_]; for (int u = 0; u < n; u++) if (adj[v][u]){ if (col[u] < 0){ col[u] = !col[v]; st[sp_++] = u; } else if (col[u] == col[v]) bip = 0; } }
    double v;
    if (m >= n + 1 && leaf){ v = sp - n; cnt[0]++; if (v < mg[0]){ mg[0] = v; strcpy(ex[0], line); } if (v < -1e-9) report("C1.2", v, line); }
    if (m == n){   /* unicyclic: strip leaves to find the cycle length */
      int dg[MX], alive = n; memcpy(dg, deg, sizeof dg); int rem[MX] = {0}, ch = 1;
      while (ch){ ch = 0; for (int i = 0; i < n; i++) if (!rem[i] && dg[i] == 1){ rem[i] = 1; alive--; ch = 1; for (int u = 0; u < n; u++) if (adj[i][u] && !rem[u]) dg[u]--; } }
      int k = alive;
      if (k % 4 == 3){ v = fmin(sp - n, n - sm); cnt[1]++; if (v < mg[1]){ mg[1] = v; strcpy(ex[1], line); } if (v <= 1e-9) report("C9.1a", v, line); }
      if (k % 4 == 1){ v = fmin(n - sp, sm - n); cnt[2]++; if (v < mg[2]){ mg[2] = v; strcpy(ex[2], line); } if (v <= 1e-9) report("C9.1b", v, line); }
    }
    if (!(m == n && bip)){ v = fabs(sp - n); cnt[3]++; if (v < mg[3]){ mg[3] = v; strcpy(ex[3], line); } if (v < 1e-9) report("C9.3", v, line); }
    if (tri){ v = sp - n; cnt[4]++; if (v < mg[4]){ mg[4] = v; strcpy(ex[4], line); } if (v < -1e-9) report("C9.4", v, line); }
  }
  printf("graphs=%ld\n", ng);
  for (int i = 0; i < 5; i++) printf("%s: tested %ld, min margin %.12f %s\n", nm[i], cnt[i], mg[i], ex[i]);
}
