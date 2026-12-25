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

/* indsub: arXiv 2610.29048 (2026), Theorem 1.3 and Theorem 1.5. For alpha in [-1,1], rho_alpha = largest eigenvalue of
   D + alpha A. For every graph G and induced subgraph H = G[S] (S nonempty), with t = e(G) - e(H):
     rho_alpha(G) <= max_{v in S} rho_alpha(H_v^t),  H_v^t = H plus t pendant edges at v.
   Theorem 1.5: if e(H) >= 1 and t >= 1, equality iff (i) the t outside edges are pendant edges at one maximising v in S
   (other vertices outside S isolated), or (ii) alpha = 1, t = 2, Delta(H) = 1, and the outside edges join one new vertex to
   both ends of a K2 component of H.
   rho_alpha(H_v^t): the leaves form one cell of an equitable partition, so it is max(1, top eigenvalue of the symmetrised
   quotient of size |S|+1). Usage: indsub a1 a2 ... < graph6 (all graphs, isolated vertices allowed). */
static double top(double M[MX][MX], int N){ static double W[MX][MX]; double ev[MX];
  for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) W[i][j] = M[i][j];
  eig(W, N, ev); double b = -1e300; for (int i = 0; i < N; i++) if (ev[i] > b) b = ev[i]; return b; }
int main(int argc, char **argv){
  int na = argc - 1; double al[16]; for (int i = 0; i < na; i++) al[i] = atof(argv[i+1]);
  char line[256]; long ng = 0, viol = 0, eqi = 0, eqii = 0, eqo = 0; double best = 1e18; char bg[300] = "";
  static int A[MX][MX]; static double M[MX][MX];
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    int n = line[0] - 63, bit = 0, m = 0, deg[MX] = {0}; memset(A, 0, sizeof A);
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ A[i][j] = A[j][i] = 1; m++; deg[i]++; deg[j]++; } bit++; }
    ng++;
    for (int a = 0; a < na; a++){
      double alpha = al[a];
      for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) M[i][j] = (i == j) ? deg[i] : alpha * A[i][j];
      double rG = top(M, n);
      for (int S = 1; S < (1 << n); S++){
        int idx[MX], s = 0, eh = 0, dh[MX];
        for (int i = 0; i < n; i++) if (S >> i & 1) idx[s++] = i;
        for (int x = 0; x < s; x++){ dh[x] = 0; for (int y = 0; y < s; y++) dh[x] += A[idx[x]][idx[y]]; eh += dh[x]; }
        eh /= 2; int t = m - eh; double rhs = -1, rv[MX];
        for (int v = 0; v < s; v++){
          int N = s + (t > 0);
          for (int x = 0; x < N; x++) for (int y = 0; y < N; y++) M[x][y] = 0;
          for (int x = 0; x < s; x++){ M[x][x] = dh[x] + (x == v ? t : 0); for (int y = 0; y < s; y++) if (x != y) M[x][y] = alpha * A[idx[x]][idx[y]]; }
          if (t > 0){ M[s][s] = 1; M[v][s] = M[s][v] = alpha * sqrt((double)t); }
          double r = top(M, N); if (t > 1 && r < 1) r = 1; rv[v] = r; if (r > rhs) rhs = r;
        }
        double g = rhs - rG;
        if (g < best){ best = g; snprintf(bg, sizeof bg, "%s S=%d alpha=%g", line, S, alpha); }
        if (g < -1e-9){ viol++; if (viol <= 30) printf("VIOL %s S=%d alpha=%g rhoG=%.12f rhs=%.12f\n", line, S, alpha, rG, rhs); continue; }
        if (g > 1e-9 || eh < 1 || t < 1) continue;
        /* equality with e(H) >= 1, t >= 1: classify */
        int ok = 0;
        for (int v = 0; v < s && !ok; v++){ if (rv[v] < rhs - 1e-9) continue; int c = 1, u = idx[v];
          for (int x = 0; x < n && c; x++) for (int y = x+1; y < n; y++) if (A[x][y] && !((S >> x & 1) && (S >> y & 1))){
            int w = (x == u) ? y : (y == u) ? x : -1; if (w < 0 || (S >> w & 1) || deg[w] != 1){ c = 0; break; } }
          ok = c; }
        if (ok){ eqi++; continue; }
        if (fabs(alpha - 1) < 1e-12 && t == 2){ int dmax = 0; for (int x = 0; x < s; x++) if (dh[x] > dmax) dmax = dh[x];
          if (dmax == 1){ int c = -1, e[4], k = 0, bad = 0;
            for (int x = 0; x < n; x++) for (int y = x+1; y < n; y++) if (A[x][y] && !((S >> x & 1) && (S >> y & 1))){ if (k < 4){ e[2*k] = x; e[2*k+1] = y; } k++; }
            if (k == 2){ for (int q = 0; q < 2; q++){ int x = e[2*q], y = e[2*q+1], w = (S >> x & 1) ? y : x; if ((S >> w & 1)) bad = 1; if (c < 0) c = w; else if (c != w) bad = 1; }
              int a1 = (e[0] == c) ? e[1] : e[0], b1 = (e[2] == c) ? e[3] : e[2];
              if (!bad && deg[c] == 2 && (S >> a1 & 1) && (S >> b1 & 1) && A[a1][b1]){ eqii++; continue; } } } }
        eqo++; if (eqo <= 30) printf("EQUAL-OTHER %s S=%d alpha=%g t=%d e(H)=%d rho=%.12f\n", line, S, alpha, t, eh, rG);
      }
    }
    fflush(stdout);
  }
  printf("graphs=%ld violations=%ld equality (i)=%ld (ii)=%ld other=%ld smallest gap %.3e at %s\n", ng, viol, eqi, eqii, eqo, best, bg);
}
