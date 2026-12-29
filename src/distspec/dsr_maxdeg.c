/* Stevanovic-Ilic (2010): among trees on n vertices with maximum degree exactly D, is the minimum distance spectral
   radius attained by the complete D-ary tree (vertices in breadth-first order, root with D children, every other
   vertex with D-1 children until n is reached)? Input: nauty-gentreeg -p (parent arrays, 1-based, root parent 0).
   Usage: nauty-gentreeg -q -p -DD n | ./dsr n D. Prints the minimum, the number of trees within 1e-9 of it, the best
   tree, the runner-up value, and the value of the complete D-ary tree. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MX 40
static int n, D, par[MX], adj[MX][MX], dg[MX]; static double Dm[MX][MX]; static long long iters;
static double rho(void){
  for (int s=0;s<n;s++){ int d[MX], q[MX], h=0, t=0; for (int i=0;i<n;i++) d[i]=-1; d[s]=0; q[t++]=s;
    while (h<t){ int u=q[h++]; for (int k=0;k<dg[u];k++){ int w=adj[u][k]; if (d[w]<0){ d[w]=d[u]+1; q[t++]=w; } } }
    for (int i=0;i<n;i++) Dm[s][i]=d[i]; }
  double x[MX], y[MX], lam=0, prev=-1; int it; for (int i=0;i<n;i++) x[i]=1;
  for (it=0; it<3000; it++){
    double nr=0; for (int i=0;i<n;i++){ double s=0; for (int j=0;j<n;j++) s+=Dm[i][j]*x[j]; y[i]=s; nr+=s*s; }
    nr=sqrt(nr); double num=0, den=0; for (int i=0;i<n;i++){ num+=x[i]*y[i]; den+=x[i]*x[i]; }
    lam=num/den; for (int i=0;i<n;i++) x[i]=y[i]/nr;
    if (fabs(lam-prev) < 4e-15*lam*n) break; prev=lam; }
  iters += it; return lam;
}
static void build(void){ memset(dg,0,sizeof dg); for (int i=1;i<n;i++){ int p=par[i]; adj[i][dg[i]++]=p; adj[p][dg[p]++]=i; } }
int main(int argc, char **argv){
  n=atoi(argv[1]); D=atoi(argv[2]);
  double best=1e300, second=1e300; int bestpar[MX], ties=0; long long cnt=0;
  while (1){ int ok=1; for (int i=0;i<n;i++){ if (scanf("%d",&par[i])!=1){ ok=0; break; } } if (!ok) break;
    for (int i=0;i<n;i++) par[i] = par[i]-1;   /* 0-based; root gets -1 */
    build(); int md=0; for (int i=0;i<n;i++) if (dg[i]>md) md=dg[i];
    if (md != D) continue; cnt++;
    double r=rho();
    if (r < best - 1e-9){ second=best; best=r; ties=1; memcpy(bestpar,par,sizeof par); }
    else if (r < best + 1e-9) ties++;
    else if (r < second) second=r;
  }
  for (int i=0;i<n;i++) par[i] = i==0 ? -1 : (i<=D ? 0 : 1 + (i-D-1)/(D-1));
  build(); double rc=rho();
  printf("n=%d D=%d trees=%lld min=%.12f ties=%d runnerup=%.12f complete=%.12f %s best_parents", n, D, cnt, best, ties, second, rc,
         fabs(rc-best) < 1e-9 ? (ties==1 ? "COMPLETE-IS-UNIQUE-MIN" : "COMPLETE-TIES") : "COMPLETE-NOT-MIN");
  for (int i=0;i<n;i++) printf(" %d", bestpar[i]); printf(" avg_iters=%.1f\n", (double)iters/(cnt+1));
  return 0;
}
