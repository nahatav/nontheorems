import sys,sat
from multiprocessing import Pool
def f(a):
    import time;s=time.time();r=sat.solve(*a[:5-1],'cnf',int(sys.argv[2]));print(a,r,f'{time.time()-s:.0f}s',flush=True);return a,r
if __name__=='__main__':
    n=int(sys.argv[1]);J=[(n,4,k,d) for k in((2,1,0) if n<14 else (0,)) for d in range(1,n-4-k)]
    with Pool(6) as p:R=p.map(f,J,1)
    print('ORDER',n,'cases',len(J),'UNSAT',sum(r=='UNSAT' for a,r in R),'SAT',[a for a,r in R if r[:3]=='SAT'],'UNKNOWN',[a for a,r in R if r=='UNKNOWN'],flush=True)
