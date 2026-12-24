// A182510: a(0)=0, a(1)=1, a(n) = (a(n-1) XOR n) - a(n-2).  Claims: exactly 8 zeros; more positive than negative terms.
#include <cstdio>
#include <cstdlib>
int main(int c,char**v){long long N=atoll(v[1]),a=0,b=1,z=1,pos=1,neg=0,big=1,next=10;printf("zero 0\n");
 for(long long n=2;n<=N;n++){long long t=(b^n)-a;a=b;b=t;
  if(!t){z++;if(z<=40)printf("zero %lld\n",n);}else if(t>0)pos++;else neg++;
  long long m=t<0?-t:t;if(m>big)big=m;
  if(n==next){printf("n=%lld zeros %lld pos %lld neg %lld max|a| %lld\n",n,z,pos,neg,big);fflush(stdout);next*=10;}}}
