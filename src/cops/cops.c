/* Cops and Robbers, classic and attacking-robber versions (Bonato et al. 2013), exact solver by retrograde analysis.
   Cops may pass. Cops place first, then the robber (not on a cop). Then cops move, robber moves, and so on.
   Classic: robber moves to a neighbour or stays, never onto a cop. Attacking: in addition, if adjacent to a cop at the
   start of his turn, the robber may move onto that cop's vertex and remove one cop there.
   Cops win when, after a cop move, some cop shares the robber's vertex.
   Reads graph6 lines; for each prints  c  cc  gamma  (c and cc computed up to KMAX, "KMAX+" if larger).
   usage: cops [kmax] [mingamma]  : only graphs with domination number >= mingamma are solved */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 20
static int n; static unsigned adjm[MAXN]; static int nb[MAXN][MAXN+1], nd[MAXN];
static int parse(const char*s){ n=s[0]-63; if(n<1||n>MAXN) return 0; memset(adjm,0,sizeof adjm); const char*p=s+1; int bit=0,val=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(!bit){ val=*p++-63; bit=6; } bit--; if((val>>bit)&1){ adjm[i]|=1u<<j; adjm[j]|=1u<<i; } }
  for(int v=0;v<n;v++){ nd[v]=0; nb[v][nd[v]++]=v; for(int w=0;w<n;w++) if(adjm[v]>>w&1) nb[v][nd[v]++]=w; } return 1; }
static int gamma_(int cap){ unsigned all=(n==32)?~0u:((1u<<n)-1); unsigned cl[MAXN]; for(int v=0;v<n;v++) cl[v]=adjm[v]|1u<<v;
  /* smallest dominating set size, up to cap (returns cap+1 if larger) */
  for(int k=1;k<=cap;k++){ int idx[8]; for(int i=0;i<k;i++) idx[i]=i;
    while(1){ unsigned d=0; for(int i=0;i<k;i++) d|=cl[idx[i]]; if(d==all) return k;
      int i=k-1; while(i>=0 && idx[i]==n-k+i) i--; if(i<0) break; idx[i]++; for(int j=i+1;j<k;j++) idx[j]=idx[j-1]+1; } }
  return cap+1; }
/* cop configurations: sorted tuples of length m (0..K) with entries 0..n-1; encode as index */
#define KM 4
static int K; static int ncfg; static int cfg[40000][KM]; static int cm[40000]; static int *lut; static int base;
static int enc(int m,const int*c){ int code=m; for(int i=0;i<m;i++) code=code*base+c[i]; return code; }
static void gen(int m,int pos,int start,int*c){ if(pos==m){ memcpy(cfg[ncfg],c,sizeof(int)*KM); cm[ncfg]=m; lut[enc(m,c)]=ncfg; ncfg++; return; }
  for(int v=start;v<n;v++){ c[pos]=v; gen(m,pos+1,v,c); } }
static int lookup(int m,int*c){ /* sort then lut */ for(int i=1;i<m;i++){ int x=c[i],j=i; while(j>0&&c[j-1]>x){ c[j]=c[j-1]; j--; } c[j]=x; } return lut[enc(m,c)]; }
static unsigned char *cw, *rw; /* cw[s*n+r]: cops to move wins; rw[s*n+r]: robber to move, cops win */
static int incfg(int s,int r){ for(int i=0;i<cm[s];i++) if(cfg[s][i]==r) return 1; return 0; }
static int solve(int k,int attack){
  K=k; base=n+1; long sz=k+1; for(int i=0;i<k;i++) sz*=base; lut=malloc(sizeof(int)*sz); ncfg=0; int c[KM]={0};
  for(int m=0;m<=k;m++) gen(m,0,0,c);
  cw=calloc((size_t)ncfg*n,1); rw=calloc((size_t)ncfg*n,1);
  for(int s=0;s<ncfg;s++) for(int r=0;r<n;r++) if(incfg(s,r)){ cw[s*n+r]=1; rw[s*n+r]=1; }
  int changed=1;
  while(changed){ changed=0;
    /* robber to move */
    for(int s=0;s<ncfg;s++){ if(cm[s]==0) continue; for(int r=0;r<n;r++){ if(rw[s*n+r]) continue;
      int lose=1;
      for(int a=0;a<nd[r]&&lose;a++){ int w=nb[r][a];
        if(incfg(s,w)){ if(!attack || w==r) continue;
          /* attack: remove one cop at w */
          int c2[KM],m=0,rem=0; for(int i=0;i<cm[s];i++){ if(!rem && cfg[s][i]==w){ rem=1; continue; } c2[m++]=cfg[s][i]; }
          int s2=lookup(m,c2); if(!cw[s2*n+w]) lose=0; }
        else if(!cw[s*n+w]) lose=0; }
      if(lose){ rw[s*n+r]=1; changed=1; } } }
    /* cops to move */
    for(int s=0;s<ncfg;s++){ int m=cm[s]; if(m==0) continue; for(int r=0;r<n;r++){ if(cw[s*n+r]) continue;
      int win=0, id[KM]={0};
      while(!win){ int c2[KM]; for(int i=0;i<m;i++) c2[i]=nb[cfg[s][i]][id[i]];
        int cap=0; for(int i=0;i<m;i++) if(c2[i]==r) cap=1;
        if(cap) win=1; else { int s2=lookup(m,c2); if(rw[s2*n+r]) win=1; }
        int i=0; while(i<m){ id[i]++; if(id[i]<nd[cfg[s][i]]) break; id[i]=0; i++; } if(i==m) break; }
      if(win){ cw[s*n+r]=1; changed=1; } } }
  }
  int res=0;
  for(int s=0;s<ncfg&&!res;s++){ if(cm[s]!=k) continue; int ok=1; for(int r=0;r<n&&ok;r++) if(!incfg(s,r) && !cw[s*n+r]) ok=0; if(ok) res=1; }
  free(cw); free(rw); free(lut); return res;
}
int main(int argc,char**argv){ int kmax=argc>1?atoi(argv[1]):3, ming=argc>2?atoi(argv[2]):0; static char line[512]; long tot=0, solved=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\r\n")]=0; if(!line[0]||line[0]=='>') continue; if(!parse(line)) continue; tot++;
    int g=gamma_(6); if(g<ming) continue; solved++;
    int c=0; for(int k=1;k<=kmax;k++) if(solve(k,0)){ c=k; break; }
    int cc=0; for(int k=(c?c:kmax+1);k<=kmax;k++) if(solve(k,1)){ cc=k; break; }
    printf("%s c=%s%d cc=%s%d gamma=%d\n", line, c?"":">", c?c:kmax, cc?"":">", cc?cc:kmax, g); }
  fprintf(stderr,"graphs %ld solved %ld\n",tot,solved); return 0; }
