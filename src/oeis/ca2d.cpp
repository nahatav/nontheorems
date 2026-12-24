// ca2d.cpp : two-dimensional 5-neighbour outer totalistic cellular automata ("Rule c", von Neumann neighbourhood), one ON cell at stage 0, bit-parallel.
// New state = bit (2*(number of ON neighbours)+own state) of c, as in the Mathematica programs of the OEIS entries.  The infinite background is uniform and is tracked separately.
// usage: ca2d RULE STAGES    prints for each stage n: n, ON cells in the (2n+1)x(2n+1) square, x-axis from left edge to origin, diagonal from corner to origin (bit strings, only for n <= AX)
//        ca2d RULE STAGES AX
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long u;
int main(int c,char**v){int code=atoi(v[1]),S=atoi(v[2]),AX=c>3?atoi(v[3]):S;int G=2*S+5,W=(G+63)/64+2,o=S+2+64;vector<u> A((size_t)G*W,0),B((size_t)G*W,0);bool bg=false;auto at=[&](vector<u>&M,int r)->u*{return &M[(size_t)r*W];};
  int R0=S+2;at(A,R0)[o/64]|=1ull<<(o%64);
  auto get=[&](int r,int x){return at(A,r)[x/64]>>(x%64)&1;};string s;
  for(int n=0;n<=S;n++){// output
    long long cnt=0;int lo=o-n,hi=o+n;for(int r=R0-n;r<=R0+n;r++){u*p=at(A,r);for(int w=lo/64;w<=hi/64;w++){u m=~0ull;if(w==lo/64)m&=~0ull<<(lo%64);if(w==hi/64)m&=~0ull>>(63-hi%64);cnt+=__builtin_popcountll(p[w]&m);}}
    printf("%d %lld",n,cnt);if(n<=AX){s.clear();s+=' ';for(int x=o-n;x<=o;x++)s+=char('0'+get(R0,x));s+=' ';for(int k=n;k>=0;k--)s+=char('0'+get(R0-k,o-k));fputs(s.c_str(),stdout);}puts("");if(n==S)break;
    // step on rows R0-n-1..R0+n+1, columns o-n-1..o+n+1; everything else is background
    int L=max(1,(o-n-1)/64-1),H=min(W-2,(o+n+1)/64+1);u b=bg?~0ull:0;bool nb=code>>((bg?8:0)+(bg?1:0))&1;u nbw=nb?~0ull:0;
    for(int r=R0-n-1;r<=R0+n+1;r++){u*p=at(A,r),*q=at(A,r-1),*t=at(A,r+1),*z=at(B,r);for(int w=L;w<=H;w++){u l=p[w]<<1|(w>L?p[w-1]>>63:b>>63),h=p[w]>>1|(w<H?p[w+1]<<63:b<<63),U=q[w],D=t[w];
        u s1=l^h,c1=l&h,s2=U^D,c2=U&D,a0=s1^s2,k=s1&s2,a1=c1^c2^k,a2=(c1&c2)|(k&(c1^c2));u me=p[w],N=0;for(int g=0;g<=4;g++){u e=(g&1?a0:~a0)&(g&2?a1:~a1)&(g&4?a2:~a2);if(code>>(2*g)&1)N|=e&~me;if(code>>(2*g+1)&1)N|=e&me;}z[w]=N;}}
    // background everywhere outside the active square
    for(int r=R0-n-3;r<=R0+n+3;r++){if(r<0||r>=G)continue;u*z=at(B,r);if(r<R0-n-1||r>R0+n+1){for(int w=0;w<W;w++)z[w]=nbw;continue;}for(int w=0;w<L;w++)z[w]=nbw;for(int w=H+1;w<W;w++)z[w]=nbw;}
    bg=nb;swap(A,B);
    // rows never touched must also hold the background: refresh the next ring lazily
    for(int r=R0-n-4;r<=R0+n+4;r++)if((r<R0-n-1||r>R0+n+1)&&r>=0&&r<G)for(int w=0;w<W;w++)at(A,r)[w]=nbw;}
}
