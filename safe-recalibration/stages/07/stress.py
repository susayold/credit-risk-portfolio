import numpy as np,pandas as pd
import itertools
from run import *
from gd5 import spend
def test():
 records=[]
 def scenario(E,z,h,d,m,tag,save=False):
  E=np.asarray(E,float);z=np.asarray(z,float);T=len(z)
  for a in E.T:check(a,z,1,d,h)
  a,r,tr=solve(E,z,h,d,m,verify=True)
  early,er,_=solve(E,z,h,d,m,mode='early',verify=True)
  r.update({'early_'+k:v for k,v in er.items()})
  r.update({'early_'+k:v for k,v in summary(early,z,d).items()})
  un=tr.u.values
  k=np.arange(1,T+1);j=(k-d).clip(0)
  res=np.r_[0,harm(un,z).cumsum()][j]+un.cumsum()-np.r_[0,un.cumsum()][j]-k
  if save:tr.assign(t=k,z=z,raw_excess=res,e1=E[:,0],e2=E[:,1]).to_csv(out/(tag+'.csv'),index=False)
  records.append(dict(tag=tag,h=h,d=d,m=m,T=T,K=E.shape[1],raw_peak_excess=res.max(),**r,**summary(a,z,d)))
 E=np.tile([[1,0],[1,2]],(192,1))
 scenario(E,np.zeros(len(E)),1,1,2,'alternating',True)
 # after forced recovery the formerly unspent budget becomes useful
 scenario(E,np.r_[0.,np.full(len(E)-1,2.)],1,1,2,'rebound',True)
 # delay d: lock h units in the first d and release the second expert after the first update
 for d in [2,5,13]:
  E=np.ones((1200,2));E[::d+1,1]=0;E[d::d+1,1]=2
  scenario(E,np.zeros(len(E)),1,d,2,'delay'+str(d),True)
 # fractional H and nonintegral d/T stress; uniform across parameters
 rng=np.random.default_rng(7713)
 for H,d,T in itertools.product([0,.25,1,3,12,50],[1,2,13,67],[16,80,225]):
  for rep in range(3):
   D=rng.choice([0,.5,1,3,11,13],size=T);z=rng.choice([-1,0,.5,1,3,13],size=T)
   E=np.stack([spend(D,z,1,d,f,H) for f in ('zero','cap','greedy','split','half','gate','ogd')],1)
   scenario(E,z,H,d,13,'random')
   at=int(rng.integers(T));z1=z.copy();z1[at:]=13-z[at:]
   E1=np.stack([spend(D,z1,1,d,f,H) for f in ('zero','cap','greedy','split','half','gate','ogd')],1)
   np.testing.assert_allclose(solve(E,z,H,d,13)[0][:at+d],solve(E1,z1,H,d,13)[0][:at+d],atol=1e-8)
 # Enumerate integral 2-policy plans for a wholly bad path; source constraints checked at issuance
 for h in [1,2]:
  plans=[]
  for path in itertools.product(range(2+h),repeat=4):
   c=0
   for a in path:
    c=min(h,c+1-a)
    if c<0:break
   else: plans.append(path)
  for l,r in itertools.combinations_with_replacement(plans,2):
   for d in [1,2]:
    scenario(np.array([l,r]).T,np.zeros(4),h,d,h+1,'grid')
 t=pd.DataFrame(records);t.to_csv(out/'stress.csv',index=False)
 print(t.groupby('tag').agg(n=('tag','size'),steps=('T','sum'),trigger=('triggers','sum'),full=('full','sum'),peak=('prefix','max'),max_jump=('max_jump','max'),max_excess=('raw_peak_excess','max')))
 print(t.shape,t['T'].sum(),(t.triggers>0).sum())
if __name__=='__main__':test()
