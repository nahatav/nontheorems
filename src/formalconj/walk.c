// OEIS A399658: walk on Z from 0; on the j-th visit to x jump to x-j if x>0, to x+j if x<=0.
// a(n) = number of jumps until the n-th return to 0. One run gives a(1..N).
// Reports (a(n)-n^2)/n at powers of two, its running minimum, and any n with a(n) < n^2 - 5n.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){ long N=atol(argv[1]); long off=N+2;
  uint32_t *vis=calloc(2*N+6,4); long x=0; uint64_t steps=0; long ret=0; double mn=1e9; long mnn=0;
  vis[off+0]=1;  // starting position counts as first visit
  while(ret<N){
    long j=vis[off+x];               // this is the j-th visit to x
    x = (x>0)? x-j : x+j; steps++;
    if(x < -N-1 || x > N+1){ fprintf(stderr,"escaped at step %llu x=%ld\n",(unsigned long long)steps,x); return 1; }
    vis[off+x]++;
    if(x==0){ ret++; long n=ret; double r=((double)steps-(double)n*n)/n;
      if(r<mn){mn=r;mnn=n;}
      if((double)steps < (double)n*n-5.0*n) printf("FAIL n=%ld a=%llu n^2-5n=%.0f\n",n,(unsigned long long)steps,(double)n*n-5.0*n);
      if((n&(n-1))==0) { printf("n=2^%d a=%llu (a-n^2)/n=%.6f  min so far %.6f at %ld\n",__builtin_ctzl(n),(unsigned long long)steps,r,mn,mnn); fflush(stdout);} } }
  printf("done N=%ld min (a-n^2)/n = %.6f at n=%ld\n",N,mn,mnn); }
