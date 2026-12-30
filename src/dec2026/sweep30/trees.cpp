// arXiv 2612.35997 Conj 2: T a tree with t edges, H an n-vertex graph with average degree d >= t-1  =>  N_H(T) >= n (d)_t,
// N_H(T) = number of injective homomorphisms (labelled copies). Trees: all trees with 1..6 edges (BFS parent arrays).
// Prints violations and the smallest ratio N/(n (d)_t) per t.
#include "g6.h"
static vector<vector<int>> trees; // parent arrays, vertex 0 root, par[i]<i
static void gentrees(){ // all trees up to 7 vertices as parent arrays, deduplicated by canonical string
  set<string> seen; vector<int> par;
  function<string(vector<vector<int>>&,int,int)> canon=[&](vector<vector<int>>&adj,int v,int p)->string{ vector<string> c; for(int w:adj[v]) if(w!=p) c.push_back(canon(adj,w,v)); sort(c.begin(),c.end()); string s="("; for(auto&x:c)s+=x; return s+")";};
  function<void(int)> rec=[&](int k){ if(k>=2){ int nv=k; vector<vector<int>> adj(nv); for(int i=1;i<nv;i++){adj[i].push_back(par[i]);adj[par[i]].push_back(i);}
      // canonical over all roots (unrooted)
      string best; for(int r=0;r<nv;r++){string s=canon(adj,r,-1); if(best.empty()||s<best)best=s;} if(!seen.count(best)){seen.insert(best); trees.push_back(par);} }
    if(k==7)return; for(int p=0;p<k;p++){ par.push_back(p); rec(k+1); par.pop_back(); } };
  par.push_back(-1); rec(1);}
static int n; static vector<int>*P; static int img[8]; static long cntE;
static void emb(int i,u32 used){ if(i==(int)P->size()){cntE++;return;} u32 C=A[img[(*P)[i]]]&~used; for(;C;C&=C-1){int v=__builtin_ctz(C); img[i]=v; emb(i+1,used|1u<<v);} }
int main(){ gentrees(); string s; long cnt=0,bad=0; double minr[8]; for(int i=0;i<8;i++)minr[i]=1e18; string arg[8];
 while(getline(cin,s)){ if(!readg6(s))continue; n=N; cnt++; int m=0; for(int i=0;i<n;i++)m+=__builtin_popcount(A[i]); double d=(double)m/n;
  for(auto&par:trees){ int t=par.size()-1; if(d<t-1-1e-12)continue; double ff=1; for(int j=0;j<t;j++)ff*=(d-j); double bound=n*ff; if(bound<=0)continue;
    P=&par; cntE=0; for(int v=0;v<n;v++){img[0]=v; emb(1,1u<<v);} double r=cntE/bound;
    if(r<minr[t]){minr[t]=r;arg[t]=s;}
    if(cntE<bound-1e-6){bad++; printf("VIOLATION %s n=%d d=%.4f t=%d tree=",s.c_str(),n,d,t); for(int x:par)printf("%d,",x); printf(" N=%ld bound=%.3f\n",cntE,bound); fflush(stdout);} } }
 printf("graphs %ld trees %zu violations %ld\n",cnt,trees.size(),bad); for(int t=1;t<=6;t++)printf("t=%d min ratio %.6f at %s\n",t,minr[t],arg[t].c_str());}
