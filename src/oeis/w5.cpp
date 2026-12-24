// A402420: w with no solution of x^2 + y^3 + z^4 = w^5 in distinct positive x,y,z,w.   w5 LO HI PART PARTS
#include <cstdio>
#include <cstdlib>
#include <cmath>
typedef unsigned long long u;
static u isq(u n){u r=(u)sqrtl((long double)n);while(r*r>n)r--;while((r+1)*(r+1)<=n)r++;return r;}
int main(int c,char**v){u lo=atoll(v[1]),hi=atoll(v[2]),pt=atoi(v[3]),ps=atoi(v[4]);
 bool s64[64]={},s63[63]={},s65[65]={},s11[11]={};for(u i=0;i<4096;i++){s64[i*i%64]=1;s63[i*i%63]=1;s65[i*i%65]=1;s11[i*i%11]=1;}
 u hard=0,hw=0;
 for(u w=lo;w<=hi;w++){if(w%ps!=pt)continue;u W=w*w*w*w*w,tested=0;bool f=false;u X=0,Y=0,Z=0;
  for(u z=1;!f&&z*z*z*z<W;z++){if(z==w)continue;u R=W-z*z*z*z;
   for(u y=1;y*y*y<R;y++){u r=R-y*y*y;tested++;if(!s64[r&63]||!s63[r%63]||!s65[r%65]||!s11[r%11])continue;u x=isq(r);
    if(x*x==r&&y!=z&&y!=w&&x!=y&&x!=z&&x!=w){f=true;X=x;Y=y;Z=z;break;}}}
  if(!f)printf("NONE %llu\n",w);else{if(tested>hard){hard=tested;hw=w;}if(w<=12)printf("w=%llu: %llu^2+%llu^3+%llu^4\n",w,X,Y,Z);}fflush(stdout);}
 printf("part %llu done, hardest solved w=%llu after %llu tests\n",pt,hw,hard);}
