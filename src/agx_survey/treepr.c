/* trees from gentreeg: max of pi - Ra and r - Ra; report vs AGX formulas */
#include "inv.h"
int main(void){ char line[256]; double b1=-1e9,b2=-1e9; char g1[64]="",g2[64]=""; int n=0; long cnt=0;
 while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\r\n")]=0; strcpy(G6,line); n=parse_g6(line); distances(); cnt++;
  int trmin=1<<30, r=1<<30; for(int i=0;i<n;i++){int t=0,e=0; for(int j=0;j<n;j++){t+=DIST[i][j]; if(DIST[i][j]>e)e=DIST[i][j];} if(t<trmin)trmin=t; if(e<r)r=e;}
  double Ra=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(ADJ[i]>>j&1) Ra+=1.0/sqrt((double)DEG[i]*DEG[j]);
  double v1=(double)trmin/(n-1)-Ra, v2=r-Ra;
  if(v1>b1+1e-12){b1=v1;strcpy(g1,G6);} if(v2>b2+1e-12){b2=v2;strcpy(g2,G6);} }
 printf("n=%d trees=%ld  max(pi-Ra)=%.6f %s  formula 1-sqrt(n-1)=%.6f %s | max(r-Ra)=%.6f %s formula=%.6f %s\n", n,cnt,b1,g1,1-sqrt(n-1.0), b1>1-sqrt(n-1.0)+1e-9?"VIOL":"ok", b2,g2,(double)(n/2)-(n-3+2*sqrt(2.0))/2, b2>(n/2)-(n-3+2*sqrt(2.0))/2+1e-9?"VIOL":"ok");
 return 0; }
