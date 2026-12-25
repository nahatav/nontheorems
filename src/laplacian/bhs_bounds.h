/* bhs_bounds.h: the 68 conjectured upper bounds on the Laplacian spectral radius of Brankov, Hansen and Stevanovic
   (Linear Algebra Appl. 414 (2006)), numbered as in arXiv 2403.18429, Appendix B. vb(k, d, m) is the term of vertex
   bound k (1-32) at a vertex of degree d and average neighbour degree m; eb(k, ...) the term of edge bound k (33-68)
   at an edge. A bound is the maximum of its terms. A radicand below zero is clamped to 0 and sets `clamped`. */
#include <math.h>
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
