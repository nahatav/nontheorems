/* VNS 19 Conjecture 4: the minimum of R * a (Randic index times algebraic connectivity) over trees of order n,
   against the best of the path and all double comets DC(p, q). Input: nauty-gentreeg -p parent arrays (1-based).
   below(x) = number of Laplacian eigenvalues < x, by elimination of L - xI from the leaves (Jacobs-Trevisan with
   diagonal deg - x and off-diagonal -1). One count per tree decides whether a < best / R. Usage: ./tra n */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define MX 64
static int n, par[MX], dg[MX];
static int below(double x){
  double d[MX]; int cut[MX], zc[MX]; for (int i=0;i<n;i++){ d[i]=dg[i]-x; cut[i]=0; zc[i]=-1; }
  for (int i=n-1;i>=0;i--){
    if (zc[i]>=0){ d[zc[i]]=2.0; d[i]=-0.5; if (i>0) cut[i]=1; }
    if (i>0 && !cut[i]){ int p=par[i]; if (d[i]==0.0){ if (zc[p]<0) zc[p]=i; } else d[p]-=1.0/d[i]; }
  }
  int neg=0; for (int i=0;i<n;i++) if (d[i]<0) neg++; return neg;
}
static void degs(void){ for (int i=0;i<n;i++) dg[i]=0; for (int i=1;i<n;i++){ dg[i]++; dg[par[i]]++; } }
static double alg(void){ double lo=0, hi=1.0+1e-9; for (int it=0; it<55; it++){ double m=0.5*(lo+hi); if (below(m)>=2) hi=m; else lo=m; } return 0.5*(lo+hi); }
static double randic(void){ double R=0; for (int i=1;i<n;i++) R+=1.0/sqrt((double)dg[i]*dg[par[i]]); return R; }
int main(int argc, char **argv){
  n=atoi(argv[1]);
  double best=1e9; int bp=0, bq=0;
  for (int p=1;p<n;p++) for (int q=1;q<=p;q++){ int l=n-p-q; if (l<2) continue;
    for (int i=1;i<l;i++) par[i]=i-1; int t=l; for (int j=0;j<p;j++) par[t++]=0; for (int j=0;j<q;j++) par[t++]=l-1;
    degs(); double v=randic()*alg(); if (v<best){ best=v; bp=p; bq=q; } }
  long long cnt=0, cand=0; double tmin=1e9; int tpar[MX]; long long ties=0;
  while (1){ int ok=1; for (int i=0;i<n;i++){ if (scanf("%d",&par[i])!=1){ ok=0; break; } } if (!ok) break;
    for (int i=0;i<n;i++) par[i]-=1; cnt++; degs();
    double R=randic(); if (below(best/R*(1+1e-9)) < 2) continue;  /* a >= best/R (up to rounding): not below best */
    cand++; double v=R*alg();
    if (v < tmin - 1e-12){ tmin=v; ties=1; for (int i=0;i<n;i++) tpar[i]=par[i]; } else if (fabs(v-tmin)<=1e-12) ties++;
  }
  printf("n=%d trees=%lld best_family=%s(%d,%d) %.12f candidates=%lld tree_min=%.12f ties=%lld %s parents", n, cnt,
    bq==1 ? "path/comet" : "DC", bp, bq, best, cand, tmin, ties, tmin < best - 1e-10 ? "BELOW-FAMILY" : "FAMILY-MIN");
  for (int i=0;i<n;i++) printf(" %d", tpar[i]); printf("\n"); return 0;
}
