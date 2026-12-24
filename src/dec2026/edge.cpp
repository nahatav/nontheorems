// edge.cpp : cost of a straight side for total acquisition on the triangular grid (arXiv 2612.32412, Conj. 5.21).
// Deficit of a footprint = 4 - (number of up cells) >= 0, and 4 k - n(n+1)/2 = total deficit, so the conjecture says total deficit about n/2, i.e. 1/6 per unit of side.
// m(h,L) = least total deficit of disjoint footprints inside the half plane covering every cell with 0 <= height < h, 0 <= s < L exactly once
// (parts outside the window are unconstrained): a relaxation, so its growth rate bounds the true cost from below. One unit of side = 2 steps of s.
// usage: edge TILES h Lmax [statecap]
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long u;
struct C{int s,j,p;};struct T{int d;vector<C> c;};
int main(int n,char**a){ifstream f(a[1]);int N;f>>N;vector<T> t(N);for(auto&x:t){int k;f>>x.d>>k;x.c.resize(k);for(auto&c:x.c)f>>c.s>>c.j>>c.p;}
  int h=atoi(a[2]),L=atoi(a[3]);size_t cap=n>4?atoll(a[4]):40000000;unordered_map<u,int> cur{{0,0}},nx;int last=-1;
  for(int s=0;s<L;s++){for(int j=0;j<h;j++){int par=((s-j)%2+2)%2;map<u,int> opt; // window bit = (s'-s)*h + j'
      for(auto&x:t)for(auto&c:x.c)if(c.p==par){bool ok=true;u m=0;for(auto&e:x.c){int S=s+e.s-c.s,J=j+e.j-c.j;if(J<0){ok=false;break;}if(J>=h||S<0)continue;if(S<s||(S==s&&J<j)){ok=false;break;}int b=(S-s)*h+J;if(b>63){puts("window too wide");return 1;}m|=1ull<<b;}
          if(ok){auto it=opt.find(m);if(it==opt.end()||it->second>x.d)opt[m]=x.d;}}
      nx.clear();for(auto&z:cur){if(z.first>>j&1){auto r=nx.emplace(z);if(!r.second)r.first->second=min(r.first->second,z.second);continue;}
        for(auto&o:opt)if(!(o.first&z.first)){auto r=nx.emplace(z.first|o.first,z.second+o.second);if(!r.second)r.first->second=min(r.first->second,z.second+o.second);}}
      cur.swap(nx);if(cur.size()>cap){printf("h=%d stopped at s=%d, %zu states\n",h,s,cur.size());return 0;}}
    nx.clear();for(auto&z:cur)nx.emplace(z.first>>h,z.second);cur.swap(nx);
    int b=1e9;for(auto&z:cur)b=min(b,z.second);if(b!=last){printf("h=%d s=%d (side length %.1f) least deficit %d, states %zu\n",h,s+1,(s+1)/2.0,b,cur.size());fflush(stdout);last=b;}}
  printf("h=%d end L=%d deficit %d = %.4f per unit of side (conjecture 0.1667)\n",h,L,last,2.0*last/L);}
