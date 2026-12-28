"""Finite certificates for the two lower-bound constructions. No fitting."""
from run import *
from math import sqrt,ceil
def coeff(T,h,d):
 d=min(d,T);N=int(min(T,h)//3)
 width=sum(r*m*(2*sqrt(N*p*(1-p))+d) for r,m,p in [(5/6,17/3,6/17),(5/3,11,3/11)])/2
 direct=5*N/6-width if N else 0.
 delay=d*sqrt((T//d)/3)/2
 target=min(T,h+sqrt(d*T))
 assert max(delay,direct)>=target/1000-1e-9
 return dict(T=T,h=h,d=d,N=N,delay=delay,reserve=direct,target=target)
def bounds():
 rows=[coeff(T,h,d) for T in [1,2,11,127,4096,20000,1000000,10**8] for d in [1,2,13,101,333,10**5,T] for h in [0.,.5,1,12,100,T**.75,T/2,T,10*T]]
 pd.DataFrame(rows).to_csv(out/'bounds.csv',index=False)
 print('bound checks',len(rows))
def mid():
 # Long easy path reaches the interior and the lower endpoint of the scalar controller.
 T=240;d=2;m=3;h=2
 E=np.tile([0.,1.],(T,1));z=np.full(T,3.)
 a,i,tr=solve(E,z,h,d,m,verify=True)
 assert tr.dual.min()<1e-10 and (tr.dual.between(1e-8,1-1e-8)).any()
 tr.to_csv(out/'interior.csv',index=False)
 print('interior',tr.dual.between(1e-8,1-1e-8).sum())
if __name__=='__main__':bounds();mid()
