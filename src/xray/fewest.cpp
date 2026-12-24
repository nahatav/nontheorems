// fewest.cpp : for a shape, the irreducible sequence realised by the FEWEST permutations (exact count, symmetric pairs phi, phi^-1 both counted)
// usage: fewest part part ...
#include <cstdio>
#define main xray_main
#include "xray.cpp"
#undef main
static u64 cap;static u64 count(u64 R,u64 C,u64 S,u64 lim){
  if(!R)return 1;int best=99,line=-1;bool col=false;u64 opt=0;
  for(u64 r=R;r;r&=r-1){int x=__builtin_ctzll(r);u64 o=(S>>x)&C;int k=__builtin_popcountll(o);if(k<best){best=k;line=x;opt=o;col=false;if(!k)return 0;}}
  for(u64 c=C;c;c&=c-1){int y=__builtin_ctzll(c);u64 o=(S>>y)&R;int k=__builtin_popcountll(o);if(k<best){best=k;line=y;opt=o;col=true;if(!k)return 0;}}
  u64 t=0;for(;opt&&t<lim;opt&=opt-1){int z=__builtin_ctzll(opt),x=col?z:line,y=col?line:z,s=x+y;u64 S2=S;if(--mult_[s]==0)S2&=~(1ull<<s);
    t+=count(R&~(1ull<<x),C&~(1ull<<y),S2,lim-t);mult_[s]++;}return t;}
#ifndef FEW_MAIN
#define FEW_MAIN main
#endif
int FEW_MAIN(int c,char**a){irr=true;for(int i=1;i<c;i++){int k=atoi(a[i]);parts[k]++;n+=k;}
  u64 best=1000000,N=0;Seq arg;leaf=[&](const Seq&q){N++;memset(mult_,0,sizeof mult_);u64 S=0;for(auto&p:q){mult_[p.first]=p.second;S|=1ull<<p.first;}u64 F=(1ull<<n)-1,k=count(F,F,S,best);if(k<best){best=k;arg=q;}};
  gen(-1,0,0);printf("n=%d shape",n);for(auto&p:parts)printf(" %d^%d",p.first,p.second);printf(" sequences %llu fewest %llu at ",N,best);for(auto&z:arg)printf("(%d:%d)",z.first,z.second);puts("");}
