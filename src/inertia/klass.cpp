// klass.cpp : one step of generating the hereditary class C(a,b) = { G : n>=0(G) <= a and n>=0(co-G) <= b }  (n>=0 = number of non-negative adjacency eigenvalues).
// Conjecture 4.3 of Tang-Zhang-Elphick (arXiv 2505.07305): n>=0(G) * n>=0(co-G) >= n, i.e. C(a,b) has no graph of order > ab.
// By interlacing the class is closed under deleting vertices, so order n+1 = all one-vertex extensions of order n that stay in the class.
// usage: klass a b < graphs6 of order n   > graphs6 of order n+1 (with repeats; pipe through nauty-labelg | sort -u)
#include <bits/stdc++.h>
using namespace std;typedef double D;static int n;static D gapE=1e9,gapZ=1e9,gapF=1e9,noise=0;
// Jacobi with eigenvectors: N = projector on the null space, P = pseudo-inverse, returns the number of eigenvalues >= 0
static int split(vector<D> A,vector<D>&N,vector<D>&P){vector<D> V(n*n,0);for(int i=0;i<n;i++)V[i*n+i]=1;for(int s=0;s<80;s++){D o=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++)o+=A[i*n+j]*A[i*n+j];if(o<1e-28)break;for(int p=0;p<n;p++)for(int q=p+1;q<n;q++)if(fabs(A[p*n+q])>1e-300){D t=(A[q*n+q]-A[p*n+p])/(2*A[p*n+q]);t=(t>=0?1:-1)/(fabs(t)+sqrt(t*t+1));D c=1/sqrt(t*t+1),z=t*c;
      for(int k=0;k<n;k++){D x=A[k*n+p],y=A[k*n+q];A[k*n+p]=c*x-z*y;A[k*n+q]=z*x+c*y;x=V[k*n+p];y=V[k*n+q];V[k*n+p]=c*x-z*y;V[k*n+q]=z*x+c*y;}for(int k=0;k<n;k++){D x=A[p*n+k],y=A[q*n+k];A[p*n+k]=c*x-z*y;A[q*n+k]=z*x+c*y;}}}
  N.assign(n*n,0);P.assign(n*n,0);int r=0;for(int k=0;k<n;k++){D l=A[k*n+k];gapE=min(gapE,fabs(l)<1e-9?1e9:fabs(l));r+=l>-1e-9;bool z=fabs(l)<1e-9;for(int i=0;i<n;i++)for(int j=0;j<n;j++)(z?N:P)[i*n+j]+=V[i*n+k]*V[j*n+k]/(z?1:l);}return r;}
// Adding a vertex x to A: if x is not orthogonal to the null space, a zero eigenvalue is replaced by one positive and one negative one (count unchanged);
// otherwise the count goes up by one iff -x'Px >= 0.  Values are rational; the smallest non-zero ones seen are reported to show that the 1e-8 cut is safe.
static inline int up(D z,D f){D az=fabs(z),af=fabs(f);if(az>1e-8){gapZ=min(gapZ,az);return 0;}noise=max(noise,az);if(af>1e-8)gapF=min(gapF,af);else noise=max(noise,af);return -f>=-1e-8;}
struct Q{vector<D> M,u;D f;void init(bool full){u.assign(n,0);f=0;if(full)for(int i=0;i<n;i++){for(int j=0;j<n;j++)u[i]+=M[i*n+j];f+=u[i];}}void flip(int i,D s){f+=2*s*u[i]+M[i*n+i];for(int j=0;j<n;j++)u[j]+=s*M[i*n+j];}};
int main(int c,char**v){int a=atoi(v[1]),b=atoi(v[2]);string g;while(cin>>g){n=g[0]-63;vector<D> A(n*n,0),C(n*n,0);int k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++){int e=(g[1+k/6]-63)>>(5-k%6)&1;A[i*n+j]=A[j*n+i]=e;C[i*n+j]=C[j*n+i]=1-e;}
  Q q[4];int na=split(A,q[0].M,q[1].M),nb=split(C,q[2].M,q[3].M);if(na>a||nb>b){fprintf(stderr,"BAD INPUT %s %d %d\n",g.c_str(),na,nb);continue;}for(int i=0;i<4;i++)q[i].init(i>=2);unsigned x=0;
  for(unsigned t=0;t<(1u<<n);t++){if(t){int i=__builtin_ctz(t);D s=(x>>i&1)?-1:1;x^=1u<<i;q[0].flip(i,s);q[1].flip(i,s);q[2].flip(i,-s);q[3].flip(i,-s);}
    if(na+up(q[0].f,q[1].f)<=a&&nb+up(q[2].f,q[3].f)<=b){string o(1,char(63+n+1));int bits=0,cnt=0;auto put=[&](int e){bits=bits*2+e;if(++cnt==6){o+=char(63+bits);bits=cnt=0;}};int m=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,m++)put((g[1+m/6]-63)>>(5-m%6)&1);for(int i=0;i<n;i++)put(x>>i&1);while(cnt)put(0);puts(o.c_str());}}}
  fprintf(stderr,"GAP eig %.2e null %.2e form %.2e noise %.2e\n",gapE,gapZ,gapF,noise);}
