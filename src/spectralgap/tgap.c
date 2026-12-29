/* Jovovic-Koledin-Stanic (2017) Conjecture 2.1: among trees of order n the adjacency spectral gap lambda1 - lambda2
   is minimised by some double comet C(k, l) (k pendant vertices at each end of a path P_l, n = 2k + l).
   Input: nauty-gentreeg -p parent arrays (1-based, root 0, parents before children). Usage: ./tgap n
   The number of eigenvalues of A greater than x is the number of positive entries in the Jacobs-Trevisan
   elimination of A - xI on the rooted tree (O(n) per x). lambda1 by bisection; then one count decides whether
   lambda2 > lambda1 - dstar, where dstar is the best double comet gap. Candidates are refined exactly. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define MX 64
static int n, par[MX];
static int above(double x){ /* number of eigenvalues > x */
  double d[MX]; int cut[MX]; for (int i=0;i<n;i++){ d[i]=-x; cut[i]=0; }
  int zc[MX]; for (int i=0;i<n;i++) zc[i]=-1;  /* a child of i with d == 0 */
  int pos=0;
  for (int i=n-1;i>=0;i--){
    if (zc[i]>=0){ d[zc[i]]=2.0; d[i]=-0.5; if (i>0) cut[i]=1; }
    if (i>0 && !cut[i]){ int p=par[i]; if (d[i]==0.0){ if (zc[p]<0) zc[p]=i; } else d[p]-=1.0/d[i]; }
  }
  for (int i=0;i<n;i++) if (d[i]>0) pos++;
  return pos;
}
static double LO=-64, HI=64; static int IT=60;
static double kth(int k){ /* k-th largest eigenvalue by bisection on [LO, HI] */
  double lo=LO, hi=HI; for (int it=0; it<IT; it++){ double mid=0.5*(lo+hi); if (above(mid)>=k) lo=mid; else hi=mid; } return 0.5*(lo+hi);
}
static double gapof(void){ return kth(1)-kth(2); }
int main(int argc, char **argv){
  n=atoi(argv[1]);
  /* best double comet: vertices 0..l-1 path, k leaves on 0 and on l-1 */
  double dstar=1e9; int bk=-1;
  for (int k=0; 2*k+2<=n; k++){ int l=n-2*k; if (l<2) continue; if (k==1) continue; /* C(1,l) = path P_{l+2} = C(0, n) */
    for (int i=1;i<l;i++) par[i]=i-1; int t=l; for (int j=0;j<k;j++) par[t++]=0; for (int j=0;j<k;j++) par[t++]=l-1;
    double g=gapof(); if (g<dstar){ dstar=g; bk=k; } }
  long long cnt=0, cand=0, ties=0; double best=1e9; int bestpar[MX];
  while (1){ int ok=1; for (int i=0;i<n;i++){ if (scanf("%d",&par[i])!=1){ ok=0; break; } } if (!ok) break;
    for (int i=0;i<n;i++) par[i]-=1; for (int i=1;i<n;i++) if (par[i]>=i || par[i]<0){ fprintf(stderr,"order!\n"); return 1; }
    cnt++;
    { int dg[MX]={0}; for (int i=1;i<n;i++){ dg[i]++; dg[par[i]]++; } int D=0; for (int i=0;i<n;i++) if (dg[i]>D) D=dg[i];
      LO=sqrt((double)D)-1e-9; HI=(D>=2 ? 2*sqrt((double)(D-1)) : 1.0)+1e-9; IT=42; }
    double l1=kth(1); LO=-64; HI=64; IT=60;
    if (above(l1-dstar-1e-9) < 2) continue;      /* lambda2 <= lambda1 - dstar - 1e-9: gap is larger than dstar */
    cand++; double g=gapof();
    if (g < best - 1e-11){ best=g; for (int i=0;i<n;i++) bestpar[i]=par[i]; ties=1; } else if (fabs(g-best) <= 1e-11) ties++;
  }
  printf("n=%d trees=%lld comet_best=C(%d,%d) dstar=%.12f near_candidates=%lld tree_min=%.12f ties=%lld %s best_parents", n, cnt, bk, n-2*bk, dstar, cand, best, ties,
    best < dstar - 1e-10 ? "COUNTEREXAMPLE" : (ties==1 ? "COMET-UNIQUE" : "TIES"));
  for (int i=0;i<n;i++) printf(" %d", bestpar[i]); printf("\n"); return 0;
}
