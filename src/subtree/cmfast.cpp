// Cameron-Mol Conjecture 1.2 (arXiv 1911.05794): every connected non-complete graph has a non-edge uv with
// mu(G+uv) > mu(G), mu the mean subtree order. One pass over vertex sets X gives N, S and, for every non-edge uv,
// the subtrees of G+uv through uv: if G[X] is connected they number tau(G[X]) * R_X(u,v) (effective resistance),
// and if G[X] has exactly two components C1 ∋ u, C2 ∋ v they number tau(C1) tau(C2). long double throughout.
// modes:  eval            graph6 lines on stdin -> "g6 n m N S mu best raisers"
//         brute           same, but each N', S' recomputed from scratch on G+uv (control)
//         filter          graph6 on stdin, print only graphs with best < thr (argv[2], default 0)
//         anneal n seed seconds p0 [maxdeg mindeg]   simulated annealing on n vertices minimising the best gain
#include <bits/stdc++.h>
using namespace std;
typedef long double LD;
static int n; static unsigned A[32];
static vector<LD> tv;
static LD dN[32][32], dS[32][32];

static bool connectedSet(unsigned X){ if(!X) return false; unsigned s=X&(~X+1), seen=s, fr=s;
  while(fr){unsigned nx=0; for(unsigned T=fr;T;T&=T-1) nx|=A[__builtin_ctz(T)]&X; nx&=~seen; seen|=nx; fr=nx;} return seen==X; }

// N, S of G; if withGain, also dN, dS for non-edges
static void countAll(LD&N, LD&S, bool withGain){
  unsigned full=(n==32)?~0u:((1u<<n)-1); tv.assign((size_t)full+1,0); N=S=0;
  if(withGain) for(int i=0;i<n;i++) for(int j=0;j<n;j++) dN[i][j]=dS[i][j]=0;
  static LD M[32][64];
  for(unsigned X=1;X<=full;X++){
    int v[32],k=0; for(unsigned T=X;T;T&=T-1) v[k++]=__builtin_ctz(T);
    if(k==1){tv[X]=1;N+=1;S+=1;continue;}
    unsigned s=1u<<v[0], seen=s, fr=s;
    while(fr){unsigned nx=0; for(unsigned T=fr;T;T&=T-1) nx|=A[__builtin_ctz(T)]&X; nx&=~seen; seen|=nx; fr=nx;}
    if(seen!=X){
      if(!withGain) continue;
      unsigned C1=seen, C2=X&~C1; if(!connectedSet(C2)) continue;
      LD w=tv[C1]*tv[C2], wk=w*k;
      for(unsigned T=C1;T;T&=T-1){int a=__builtin_ctz(T); for(unsigned U=C2;U;U&=U-1){int b=__builtin_ctz(U); int x=a<b?a:b, y=a<b?b:a; dN[x][y]+=w; dS[x][y]+=wk;}}
      continue;
    }
    int m=k-1; int W=withGain?2*m:m;
    for(int i=0;i<m;i++){ for(int j=0;j<m;j++) M[i][j]= i==j ? (LD)__builtin_popcount(A[v[i+1]]&X) : -(LD)(A[v[i+1]]>>v[j+1]&1);
      if(withGain) for(int j=0;j<m;j++) M[i][m+j]= i==j; }
    LD det=1;
    for(int c=0;c<m;c++){ int p=c; for(int r=c+1;r<m;r++) if(fabsl(M[r][c])>fabsl(M[p][c])) p=r;
      if(p!=c){ for(int j=0;j<W;j++) swap(M[c][j],M[p][j]); det=-det; }
      LD piv=M[c][c]; det*=piv;
      if(withGain){ for(int j=0;j<W;j++) M[c][j]/=piv;
        for(int r=0;r<m;r++) if(r!=c && M[r][c]!=0){ LD f=M[r][c]; for(int j=c;j<W;j++) M[r][j]-=f*M[c][j]; } }
      else { for(int r=c+1;r<m;r++) if(M[r][c]!=0){ LD f=M[r][c]/piv; for(int j=c+1;j<m;j++) M[r][j]-=f*M[c][j]; } }
    }
    det=llroundl(det); tv[X]=det; N+=det; S+=det*k;
    if(withGain){
      // inverse of the reduced Laplacian is M[i][m+j]; vertex v[0] is grounded
      for(int a=0;a<k;a++) for(int b=a+1;b<k;b++){ int x=v[a], y=v[b]; if(A[x]>>y&1) continue;
        LD Raa= a? M[a-1][m+a-1]:0, Rbb=M[b-1][m+b-1], Rab= a? M[a-1][m+b-1]:0;
        LD R=Raa+Rbb-2*Rab, t=det*R; dN[x][y]+=t; dS[x][y]+=t*k; }
    }
  }
}

struct Res{ LD N,S,best; int raisers,bu,bv; };
static Res evaluate(){
  Res r; countAll(r.N,r.S,true); LD mu=r.S/r.N; r.best=-1e9; r.raisers=0; r.bu=r.bv=-1;
  for(int x=0;x<n;x++) for(int y=x+1;y<n;y++) if(!(A[x]>>y&1)){
    LD g=(r.S+dS[x][y])/(r.N+dN[x][y])-mu; if(g>1e-15L) r.raisers++; if(g>r.best){r.best=g;r.bu=x;r.bv=y;} }
  return r;
}
static Res brute(){
  Res r; countAll(r.N,r.S,false); LD mu=r.S/r.N; r.best=-1e9; r.raisers=0;
  for(int x=0;x<n;x++) for(int y=x+1;y<n;y++) if(!(A[x]>>y&1)){
    A[x]|=1u<<y; A[y]|=1u<<x; LD N2,S2; countAll(N2,S2,false); A[x]&=~(1u<<y); A[y]&=~(1u<<x);
    LD g=S2/N2-mu; if(g>1e-15L) r.raisers++; if(g>r.best){r.best=g;r.bu=x;r.bv=y;} }
  return r;
}
static void readG6(const string&s){ n=s[0]-63; memset(A,0,sizeof A); int k=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++,k++) if((s[1+k/6]-63)>>(5-k%6)&1){A[i]|=1u<<j;A[j]|=1u<<i;} }
static string toG6(){ string s(1,(char)(n+63)); int k=0,acc=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ acc=acc<<1|(A[i]>>j&1); if(++k%6==0){s+=(char)(acc+63);acc=0;} }
  if(k%6){acc<<=6-k%6; s+=(char)(acc+63);} return s; }
static int edges(){int m=0;for(int i=0;i<n;i++)m+=__builtin_popcount(A[i]);return m/2;}
static bool complete(){return edges()==n*(n-1)/2;}

int main(int argc,char**argv){
  string mode=argc>1?argv[1]:"eval";
  if(mode=="eval"||mode=="brute"||mode=="filter"){
    double thr=argc>2?atof(argv[2]):0; string s; long cnt=0,hits=0;
    while(getline(cin,s)){ if(s.empty()) continue; readG6(s); if(!connectedSet((1u<<n)-1)||complete()) continue; cnt++;
      Res r= mode=="brute"?brute():evaluate();
      if(mode=="filter"){ if(r.best<thr){hits++; printf("%s n=%d m=%d best=%.6Le raisers=%d%s\n",s.c_str(),n,edges(),r.best,r.raisers,r.raisers==0?" COUNTEREXAMPLE":""); fflush(stdout);} }
      else printf("%s n=%d m=%d N=%.0Lf S=%.0Lf mu=%.9Lf best=%.6Le raisers=%d\n",s.c_str(),n,edges(),r.N,r.S,r.S/r.N,r.best,r.raisers);
    }
    if(mode=="filter") printf("# graphs %ld below %g: %ld\n",cnt,thr,hits);
    return 0;
  }
  if(mode=="anneal"){
    n=atoi(argv[2]); unsigned seed=atoi(argv[3]); double secs=atof(argv[4]); double p0=argc>5?atof(argv[5]):0.5; int maxd=argc>6?atoi(argv[6]):99; int mind=argc>7?atoi(argv[7]):1;
    auto degok=[&](int v){int d=__builtin_popcount(A[v]); return d<=maxd && d>=mind;};
    auto allok=[&]{for(int v=0;v<n;v++) if(!degok(v)) return false; return true;};
    mt19937 rng(seed); uniform_real_distribution<double> U(0,1);
    auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
    LD gbest=1e9; string gb; long evals=0;
    while(el()<secs){
      do{ memset(A,0,sizeof A); for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(U(rng)<p0){A[i]|=1u<<j;A[j]|=1u<<i;} }
      while(!connectedSet((1u<<n)-1)||complete()||!allok());
      LD cur=evaluate().best; evals++; LD rb=cur; int stale=0; double T=0.004;
      while(stale<4000 && el()<secs){
        int i=rng()%n, j=rng()%n; if(i==j) continue;
        A[i]^=1u<<j; A[j]^=1u<<i;
        if(!connectedSet((1u<<n)-1)||complete()||!degok(i)||!degok(j)){A[i]^=1u<<j;A[j]^=1u<<i;continue;}
        LD f=evaluate().best; evals++;
        if(f<=cur || U(rng)<exp(-(double)(f-cur)/T)){ cur=f;
          if(f<rb-1e-12L){rb=f;stale=0;} else stale++;
          if(f<gbest-1e-12L){gbest=f; gb=toG6(); printf("t=%.0f evals=%ld best=%.6Le m=%d %s%s\n",el(),evals,gbest,edges(),gb.c_str(),gbest<0?" COUNTEREXAMPLE":""); fflush(stdout);}
        } else { A[i]^=1u<<j; A[j]^=1u<<i; stale++; }
        T*=0.9995; if(T<2e-5) T=2e-5;
      }
    }
    printf("# done n=%d evals=%ld best=%.6Le %s\n",n,evals,gbest,gb.c_str()); return 0;
  }
  return 1;
}
