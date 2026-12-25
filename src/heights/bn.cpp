// B(n): largest height of a divisor of x^n - 1 in Z[x], i.e. max over subsets T of divisors of n of H(prod_{d in T} Phi_d).
// Each Phi_d = prod_{e|d} (x^e - 1)^{mu(d/e)}, so walking the subsets in Gray-code order only multiplies or divides by x^e - 1.
// Prints B(n), which subsets attain it, and the two products of Conj. 4.1 (arXiv 1009.5970).
// usage: bn list   (reads lines "n" from stdin)
#include <bits/stdc++.h>
typedef long long ll;
std::vector<ll> P; int deg;
void mul(int e){P.resize(deg+e+1,0);for(int i=deg+e;i>=0;i--){ll v=-P[i];if(i>=e)v+=P[i-e];P[i]=v;}deg+=e;}         // P *= x^e - 1
void dvd(int e){std::vector<ll>Q(deg-e+1);for(int i=0;i<=deg-e;i++){Q[i]=(i>=e?Q[i-e]:0)-P[i];}P=Q;deg-=e;}        // P /= x^e - 1 (exact)
int mu(int x){int r=1;for(int p=2;p*p<=x;p++)if(x%p==0){x/=p;if(x%p==0)return 0;r=-r;}if(x>1)r=-r;return r;}
int omega(int x){int r=0;for(int p=2;p*p<=x;p++)if(x%p==0){r++;while(x%p==0)x/=p;}return r+(x>1);}
ll H(){ll h=0;for(int i=0;i<=deg;i++)h=std::max(h,std::llabs(P[i]));return h;}
void tog(int d,int sgn){for(int e=1;e<=d;e++)if(d%e==0&&mu(d/e)*sgn>0)mul(e);for(int e=1;e<=d;e++)if(d%e==0&&mu(d/e)*sgn<0)dvd(e);} // multiply first, so every division is exact
int main(){ll n;while(std::cin>>n){std::vector<int>D;for(int d=1;d<=n;d++)if(n%d==0)D.push_back(d);int t=D.size();
  P.assign(1,1);deg=0;ll best=0;std::vector<int> arg;unsigned cur=0;ll hodd=0,heven=0;unsigned modd=0,meven=0;
  for(int i=0;i<t;i++){if(omega(D[i])%2)modd|=1u<<i;else meven|=1u<<i;}
  for(unsigned k=1;k<(1u<<t);k++){unsigned g=k^(k>>1);int b=__builtin_ctz(g^cur);bool add=(g>>b)&1;tog(D[b],add?1:-1);cur=g;ll h=H();
    if(h>best){best=h;arg.clear();} if(h==best)arg.push_back(g); if(g==modd)hodd=h; if(g==meven)heven=h;}
  printf("n=%lld B=%lld odd=%lld even=%lld attained_by=%zu",n,best,hodd,heven,arg.size());
  for(size_t i=0;i<arg.size()&&i<3;i++){printf(" {");for(int j=0;j<t;j++)if(arg[i]>>j&1)printf("%d,",D[j]);printf("}");}printf("\n");fflush(stdout);}}
