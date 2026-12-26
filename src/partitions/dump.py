import sys,json;sys.path.insert(0,'src/partitions');from smallest import *
n,k=map(int,sys.argv[1:3]);M=list(parts(n,k,n));v,st,db,F=exact(M,0);json.dump({'n':n,'k':k,'size':v,'supports':[[i for i in range(1,n+1) if s>>i&1] for s in F]},open(f'verify/results/partitions_{n}_{k}.json','w'));print(n,k,v,st,'supports',len(F))
