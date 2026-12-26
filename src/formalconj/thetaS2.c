// S(k) via floor sums: S'(h,k) = -[(k-1) - 2F(h+k,k) + 4F(h+k,2k)], F(a,m) = sum_{j=0}^{k-1} floor(a j / m).
#include <stdio.h>
#include <stdlib.h>
typedef __int128 L; typedef long long ll;
static L fs(ll n, ll m, ll a, ll b){ L ans=0; // sum_{i=0}^{n-1} floor((a i + b)/m), a,b>=0
  while(1){ if(a>=m){ans+=(L)(n-1)*n/2*(a/m); a%=m;} if(b>=m){ans+=(L)n*(b/m); b%=m;}
    L y=(L)a*n+b; if(y<m) break; n=(ll)(y/m); b=(ll)(y%m); ll t=m; m=a; a=t; }
  return ans; }
static ll Sk(ll k){ L S=0; for(ll h=1;h<k;h++){ ll a=h+k; L v=(k-1) - 2*fs(k,k,a,0) + 4*fs(k,2*k,a,0); S-=v; } return (ll)S; }
static ll Sbrute(ll k){ ll S=0; for(ll h=1;h<k;h++) for(ll j=1;j<k;j++){ ll e=j+1+(h*j)/k; S+= (e&1)?-1:1;} return S; }
int main(int argc,char**argv){
  if(argc>1 && argv[1][0]=='t'){ for(ll k=0;k<10;k++) printf("%lld ",k<2?0:Sk(k)); printf("\n"); for(ll k=2;k<300;k++) if(Sk(k)!=Sbrute(k)) printf("MISMATCH %lld\n",k); printf("test done\n"); return 0;}
  ll K0=atoll(argv[1]), K=atoll(argv[2]);
  char*c=calloc(K+1,1); for(ll i=2;i*i<=K;i++) if(!c[i]) for(ll j=i*i;j<=K;j+=i) c[j]=1;
  double minr=1e9; ll argk=0; ll cnt=0;
  for(ll k=K0;k<=K;k++){ if(k<3||c[k]||k%2==0) continue; ll S=Sk(k); cnt++;
    double r=(double)S/k; if(k>3119 && r<minr){minr=r;argk=k;}
    if(S<=0 || (k>5&&S<=k) || (k>233&&S<=2*k) || (k>3119&&S<=3*k)) printf("FAIL k=%lld S=%lld S/k=%.4f\n",k,S,r); }
  printf("primes %lld..%lld (%lld): min S/k for k>3119 = %.4f at %lld\n",K0,K,cnt,minr,argk); }
