#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n, *A, *dist, *onp, *path, *nxt; static char line[1<<26];
static int adjq(int u, int v){ return A[3*u]==v || A[3*u+1]==v || A[3*u+2]==v; }
static int parse(char *s){ /* returns 0 on success; fills A (degree 3 required) */
  unsigned char *p=(unsigned char*)s; size_t len=strcspn(s,"\r\n"); unsigned char *e=p+len;
  if (*p!=':') return -1; p++;
  if (p[0]!=126){ n=p[0]-63; p++; } else if (p[1]!=126){ n=((p[1]-63)<<12)|((p[2]-63)<<6)|(p[3]-63); p+=4; }
  else { n=0; for(int i=2;i<8;i++) n=(n<<6)|(p[i]-63); p+=8; }
  static int cap=0, *dg; if (n>cap){ cap=n; A=realloc(A,12*n); dist=realloc(dist,4*n); onp=realloc(onp,4*n); path=realloc(path,4*(n+1)); nxt=realloc(nxt,4*(n+1)); dg=realloc(dg,4*n); }
  for (int i=0;i<n;i++) dg[i]=0;
  int k=0; while ((1<<k) < n) k++;
  /* bit reader */
  long long tot=(long long)(e-p)*6, at=0; int v=0;
  while (1){
    if (at+1+k > tot) break;
    int b=((p[at/6]-63)>>(5-at%6))&1; at++;
    int x=0; for (int i=0;i<k;i++){ x=2*x+(((p[at/6]-63)>>(5-at%6))&1); at++; }
    if (b) v++;
    if (v>=n) break;
    if (x>v) { v=x; continue; }
    if (x>=n) break;
    if (dg[x]>=3 || dg[v]>=3 || x==v) return -2;
    A[3*x+dg[x]++]=v; A[3*v+dg[v]++]=x;
  }
  for (int i=0;i<n;i++) if (dg[i]!=3) return -3;
  return 0;
}
/* find an L-cycle through r; iterative DFS with distance pruning; returns 1 found (path[0..L-1]), 0 none, -1 budget */
static int cyc(int r, int L){
  long long budget=4000000000LL; for (int i=0;i<n;i++) onp[i]=0;
  int d=0; path[0]=r; onp[r]=1; nxt[0]=0;
  while (d>=0){
    if (--budget<0) return -1;
    if (d==L-1){ if (adjq(path[d],r)) return 1; onp[path[d]]=0; d--; continue; }
    if (nxt[d]>=3){ onp[path[d]]=0; d--; continue; }
    int w=A[3*path[d]+nxt[d]++];
    if (onp[w] || dist[w] > L-1-d) continue;   /* w at position d+1 must reach r within L-(d+1) steps */
    d++; path[d]=w; onp[w]=1; nxt[d]=0;
  }
  return 0;
}
int main(int argc, char **argv){
  const char *tag=argc>1?argv[1]:""; FILE *smp=fopen(argc>2?argv[2]:"/dev/null","a");
  long long idx=0, bad=0, cnt[70]={0}, cycbad=0, tmo=0;
  while (fgets(line,sizeof line,stdin)){
    char *s=line; if (s[0]=='>'){ char *q=strstr(s,"<<"); if(!q) continue; s=q+2; }
    if (s[0]!=':') continue;
    idx++;
    if (parse(s)){ bad++; printf("%s #%lld BAD\n",tag,idx); continue; }
    int r=(int)((idx*2654435761ULL)%n);
    for (int i=0;i<n;i++) dist[i]=1<<30; int *qq=malloc(4*n), h=0,t=0; dist[r]=0; qq[t++]=r;
    while (h<t){ int u=qq[h++]; for (int j=0;j<3;j++){ int w=A[3*u+j]; if (dist[w]>dist[u]+1){ dist[w]=dist[u]+1; qq[t++]=w; } } } free(qq);
    if (t!=n){ bad++; printf("%s #%lld DISC\n",tag,idx); continue; }
    int found=0;
    for (int L=4; L<=64 && L<=n; L*=2){ int z=cyc(r,L); if (z<0){ tmo++; printf("%s #%lld TIMEOUT L=%d\n",tag,idx,L); break; } if (z==1){ found=L; break; } }
    if (found){ /* check the cycle */
      int ok=1; for (int i=0;i<found;i++){ if (!adjq(path[i],path[(i+1)%found])) ok=0; }
      for (int i=0;i<found;i++) onp[i]=0; for (int i=0;i<found;i++) for (int j=i+1;j<found;j++) if (path[i]==path[j]) ok=0;
      if (!ok){ cycbad++; printf("%s #%lld CYCLEBAD\n",tag,idx); }
      if (idx%997==1){ fprintf(smp,"%s %lld %d %d", tag, idx, r, found); for (int i=0;i<found;i++) fprintf(smp," %d",path[i]); fprintf(smp," %s", s); }
    }
    cnt[found]++;
    if (found>=32 || !found) printf("%s #%lld n=%d L=%d\n",tag,idx,n,found);
  }
  fprintf(stderr,"%s graphs %lld bad %lld timeout %lld cyclebad %lld L4 %lld L8 %lld L16 %lld L32 %lld L64 %lld none %lld\n",tag,idx,bad,tmo,cycbad,cnt[4],cnt[8],cnt[16],cnt[32],cnt[64],cnt[0]);
  return 0;
}
