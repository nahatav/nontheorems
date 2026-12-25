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

static int clamped;
static double sq(double x){ if (x < 0){ if (x < -1e-9) clamped = 1; return 0; } return sqrt(x); }
static double vb(int k, double d, double m){
  switch (k){
  case 1: return sq(4*d*d*d/m); case 2: return 2*m*m/d; case 3: return m*m/d + m; case 4: return 2*d*d/m;
  case 5: return d*d/m + m; case 6: return sq(m*m + 3*d*d); case 7: return d*d/m + d; case 8: return sq(d*(m + 3*d));
  case 9: return (m + 3*d)/2; case 10: return sq(d*(d + 3*m)); case 11: return 2*m*m*m/(d*d); case 12: return sq(2*m*m + 2*d*d);
  case 13: return 2*pow(m,4)/pow(d,3); case 14: return 2*d*d*d/(m*m); case 15: return sq(4*m*m*m/d); case 16: return 2*pow(d,4)/pow(m,3);
  case 17: return pow(5*pow(d,4) + 11*pow(m,4), .25); case 18: return sq(2*m*m*m/d + 2*d*d);
  case 19: return pow(4*pow(d,4) + 12*d*m*m*m, .25); case 20: return sq(7*d*d + 9*m*m)/2; case 21: return sq(d*d*d/m + 3*m*m);
  case 22: return pow(2*pow(d,4) + 14*d*d*m*m, .25); case 23: return sq(d*d + 3*d*m); case 24: return pow(6*pow(d,4) + 10*pow(m,4), .25);
  case 25: return pow(3*pow(d,4) + 13*d*d*m*m, .25); case 26: return sq(5*d*d + 11*d*m)/2; case 27: return sq((3*d*d + 5*d*m)/2);
  case 28: return sq(2*pow(m,4)/(d*d) + 2*d*m); case 29: return sq(m*m + 3*m*m*m/d); case 30: return m*m*m/(d*d) + d*d/m;
  case 31: return 4*m*m/(m + d); case 32: return sq(m*m*m*(m + 3*d))/d; }
  return 0;
}
static double eb(int k, double di, double mi, double dj, double mj){
  double S2 = di*di + dj*dj, M2 = mi*mi + mj*mj, Ms = mi + mj, Ds = di + dj, DM = di*mi + dj*mj;
  switch (k){
  case 33: return 2*Ds - Ms; case 34: return 2*S2/Ds; case 35: return 2*S2/Ms; case 36: return 2*M2/Ds; case 37: return sq(2*S2);
  case 38: return 2 + sq(2*(di-1)*(di-1) + 2*(dj-1)*(dj-1)); case 39: return 2 + sq(2*S2 - 4*Ms + 4);
  case 40: return 2 + sq(2*((mi-1)*(mi-1) + (mj-1)*(mj-1)) + S2 - DM); case 41: return 2 + Ms - Ds + sq(2*S2 - 4*Ms + 4);
  case 42: return sq(S2 + 2*mi*mj); case 43: return 2 + sq(3*M2 - 2*mi*mj - 4*Ds + 4);
  case 44: return 2 + sq(2*((di-1)*(di-1) + (dj-1)*(dj-1) + mi*mj - di*dj)); case 45: return 2 + sq((di-dj)*(di-dj) + 2*DM - 4*Ms + 4);
  case 46: return 2 + sq(2*S2 - 16*di*dj/Ms + 4); case 47: return (2*S2 - (mi-mj)*(mi-mj))/Ds; case 48: return 2*S2/(2 + sq(2*S2 - 4*Ms + 4));
  case 49: return 2 + sq(2*M2 + (di-dj)*(di-dj) - 4*Ds + 4); case 50: return 2*(S2 + mi*mj - di*dj)/Ds; case 51: return 2*Ms - 4*mi*mj/Ds;
  case 52: return 2 + sq(sq(8*(pow(mi,4) + pow(mj,4)) - 8*S2 + 4) - 4*Ds + 6); case 53: return 2 + sq(sq(8*(pow(mi,4) + pow(mj,4)) - 8*DM + 4) - 4*Ds + 6);
  case 54: return 2 + sq(2*M2 + DM - S2 - 4*Ds + 4); case 55: return 2 + sq(3*M2 - S2 - 4*Ms + 4); case 56: return S2*Ms/(2*di*dj);
  case 57: return 2 + sq(2*M2 - 8*S2/Ms + 4); case 58: return 2 + sq(2*(M2 + mi*mj) - DM - 4*Ds + 4); case 59: return (2*(M2 + mi*mj) - S2)/Ms;
  case 60: return 2 + sq(2*(M2 + mi*mj) - S2 - 4*Ds + 4); case 61: return 2*M2/(2 + sq(2*((di-1)*(di-1) + (dj-1)*(dj-1))));
  case 62: return 2 + sq(mi*mi + 4*mi*mj + mj*mj - 2*di*dj - 4*Ds + 4); case 63: return Ds + Ms - 4*di*dj/Ms; case 64: return mi*mj*Ds/(di*dj);
  case 65: return Ms*DM/(2*mi*mj); case 66: return (mi*mi + 4*mi*mj + mj*mj - DM)/Ds; case 67: return Ms*DM/(2*di*dj);
  case 68: return 2 + sq((mi-mj)*(mi-mj) + 4*di*dj - 4*Ms + 4); }
  return 0;
}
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
