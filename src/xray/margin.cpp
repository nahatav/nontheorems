// margin.cpp : for a shape, the fewest realising permutations among irreducible sequences, split by the LARGEST excess the sequence reaches
#include <cstdio>
#define FEW_MAIN fewest_main
#include "fewest.cpp"

int main(int c,char**a){irr=true;for(int i=1;i<c;i++){int k=atoi(a[i]);parts[k]++;n+=k;}
  struct B{u64 N=0,best=5000;Seq arg;};map<int,B> by;
  leaf=[&](const Seq&q){int t=0,s=0,e=0;for(auto&z:q){t+=z.second;s+=z.first*z.second;e=max(e,s-t*(t-1));}B&b=by[e];b.N++;
    memset(mult_,0,sizeof mult_);u64 S=0;for(auto&p:q){mult_[p.first]=p.second;S|=1ull<<p.first;}u64 F=(1ull<<n)-1,k=count(F,F,S,b.best);if(k<b.best){b.best=k;b.arg=q;}};
  gen(-1,0,0);printf("n=%d shape",n);for(auto&p:parts)printf(" %d^%d",p.first,p.second);printf(" | excess:fewest");for(auto&z:by)printf(" %d:%llu",z.first,z.second.best);puts("");
  for(auto&z:by)if(z.first>=12&&z.second.best<=2){printf("    excess %d, %llu solutions:",z.first,z.second.best);for(auto&y:z.second.arg)printf("(%d:%d)",y.first,y.second);puts("");}}
