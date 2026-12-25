/* eqp: search equitable partitions for counterexamples to the 68 Brankov-Hansen-Stevanovic bounds (bhs_bounds.h).

   A graph with an equitable partition into classes 1..k, where each vertex of class i has B[i][j] neighbours in class j,
   has every eigenvalue of the quotient matrix diag(d) - B among its Laplacian eigenvalues, so mu(G) >= the largest of
   them. Every vertex of class i has degree d_i = sum_j B[i][j] and average neighbour degree m_i = sum_j B[i][j] d_j / d_i,
   so each bound is a maximum over classes (vertex bounds) or over class pairs i, j with B[i][j] > 0 (edge bounds). If
   the largest quotient eigenvalue exceeds a bound, every graph with that partition is a counterexample.

   Realisability: class sizes must satisfy n_i B[i][j] = n_j B[j][i]. When the pattern of nonzero off-diagonal entries is
   a tree, sizes always exist, and scaling them up meets B[i][i] < n_i, B[i][j] <= n_j and n_i B[i][i] even. The triangle
   shape also needs B01 B12 B20 = B10 B21 B02. A reported hit still has to be built as a connected graph and checked
   directly (verify/).

   Usage: eqp SHAPE K, SHAPE one of 2, p3, t3, p4, s4 (2 classes; path or triangle on 3; path or star on 4), with
   diagonal entries 0..K and off-diagonal entries 1..K, all tried. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "bhs_bounds.h"

#define KM 4
static double lmax(double a[KM][KM], int k){            /* cyclic Jacobi, k <= 4 */
  double s[KM][KM]; memcpy(s, a, sizeof s);
  for (int sweep = 0; sweep < 60; sweep++){
    double off = 0; for (int p = 0; p < k; p++) for (int q = p+1; q < k; q++) off += s[p][q]*s[p][q];
    if (off < 1e-26) break;
    for (int p = 0; p < k; p++) for (int q = p+1; q < k; q++){
      if (fabs(s[p][q]) < 1e-300) continue;
      double th = (s[q][q] - s[p][p])/(2*s[p][q]), t = (th >= 0 ? 1 : -1)/(fabs(th) + sqrt(th*th + 1)), c = 1/sqrt(t*t + 1), sn = t*c;
      for (int r = 0; r < k; r++){ double x = s[r][p], y = s[r][q]; s[r][p] = c*x - sn*y; s[r][q] = sn*x + c*y; }
      for (int r = 0; r < k; r++){ double x = s[p][r], y = s[q][r]; s[p][r] = c*x - sn*y; s[q][r] = sn*x + c*y; }
    }
  }
  double m = s[0][0]; for (int i = 1; i < k; i++) if (s[i][i] > m) m = s[i][i];
  return m;
}

int main(int argc, char **argv){
  if (argc < 3){ fprintf(stderr, "usage: eqp 2|p3|t3|p4|s4 K\n"); return 1; }
  const char *sh = argv[1]; int K = atoi(argv[2]), k, np = 0, pr[6][2];
  if (!strcmp(sh, "2")){ k = 2; pr[np][0] = 0; pr[np++][1] = 1; }
  else if (!strcmp(sh, "p3")){ k = 3; int e[2][2] = {{0,1},{1,2}}; for (int i = 0; i < 2; i++){ pr[np][0] = e[i][0]; pr[np++][1] = e[i][1]; } }
  else if (!strcmp(sh, "t3")){ k = 3; int e[3][2] = {{0,1},{1,2},{0,2}}; for (int i = 0; i < 3; i++){ pr[np][0] = e[i][0]; pr[np++][1] = e[i][1]; } }
  else if (!strcmp(sh, "p4")){ k = 4; int e[3][2] = {{0,1},{1,2},{2,3}}; for (int i = 0; i < 3; i++){ pr[np][0] = e[i][0]; pr[np++][1] = e[i][1]; } }
  else if (!strcmp(sh, "s4")){ k = 4; int e[3][2] = {{0,1},{0,2},{0,3}}; for (int i = 0; i < 3; i++){ pr[np][0] = e[i][0]; pr[np++][1] = e[i][1]; } }
  else { fprintf(stderr, "unknown shape\n"); return 1; }
  int nv = k + 2*np, x[16];                      /* variables: k diagonal entries, then B[i][j], B[j][i] per pair */
  for (int i = 0; i < nv; i++) x[i] = i < k ? 0 : 1;
  long tried = 0, v[69] = {0}; double best[69]; char bb[69][96];
  for (int b = 0; b < 69; b++){ best[b] = 1e9; bb[b][0] = 0; }
  for (;;){
    int B[KM][KM] = {{0}};
    for (int i = 0; i < k; i++) B[i][i] = x[i];
    for (int p = 0; p < np; p++){ B[pr[p][0]][pr[p][1]] = x[k + 2*p]; B[pr[p][1]][pr[p][0]] = x[k + 2*p + 1]; }
    int ok = 1;
    if (!strcmp(sh, "t3") && B[0][1]*B[1][2]*B[2][0] != B[1][0]*B[2][1]*B[0][2]) ok = 0;
    if (ok){
      tried++;
      double d[KM], m[KM], S[KM][KM];
      for (int i = 0; i < k; i++){ d[i] = 0; for (int j = 0; j < k; j++) d[i] += B[i][j]; }
      for (int i = 0; i < k; i++){ double s = 0; for (int j = 0; j < k; j++) s += B[i][j]*d[j]; m[i] = s/d[i]; }
      for (int i = 0; i < k; i++) for (int j = 0; j < k; j++) S[i][j] = i == j ? d[i] - B[i][i] : -sqrt((double)B[i][j]*B[j][i]);
      double mu = lmax(S, k);
      for (int b = 1; b <= 68; b++){
        double r = -1e18; clamped = 0;
        if (b <= 32){ for (int i = 0; i < k; i++){ double t = vb(b, d[i], m[i]); if (t > r) r = t; } }
        else { for (int i = 0; i < k; i++) for (int j = 0; j < k; j++) if (B[i][j]){ double t = eb(b, d[i], m[i], d[j], m[j]); if (t > r) r = t; } }
        double gap = (r - mu)/mu;
        if (gap < best[b] && !clamped){
          best[b] = gap; char *q = bb[b]; q += sprintf(q, "B=");
          for (int i = 0; i < k; i++){ q += sprintf(q, "%s", i ? "|" : ""); for (int j = 0; j < k; j++) q += sprintf(q, "%s%d", j ? "," : "", B[i][j]); }
        }
        if (r < mu - 1e-9 && !clamped){ v[b]++; if (v[b] == 1){ printf("VIOL %d %s mu>=%.9f bound=%.9f\n", b, bb[b], mu, r); fflush(stdout); } }
      }
    }
    int i = 0;                                   /* odometer */
    while (i < nv){ int lo = i < k ? 0 : 1; if (++x[i] <= K) break; x[i] = lo; i++; }
    if (i == nv) break;
  }
  printf("shape %s K=%d partitions=%ld\n", sh, K, tried);
  for (int b = 1; b <= 68; b++) printf("bound %2d: viol=%ld best relative gap %.6f %s\n", b, v[b], best[b], bb[b]);
}
