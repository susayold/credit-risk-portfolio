"""Post hoc checks. Cases, boundaries and lower-bound instance."""
import numpy as np,pandas as pd,itertools
from policies import spend,mix,check
from run import paired
def sat(z,B,d):
 a=np.zeros(len(z))
 for i in range(len(z)):
  a[i]=B+(min(a[i-d],max(0,2*z[i-d])) if i>=d else 0)
 return a
def sensitivity():
 rows=[];cases=[];segments=[]
 for k,g in pd.read_csv('out/predictions.csv').groupby('sample'):
  D=abs(g.Any-g.M2).values
  z=((g.truth-g.M2)*np.sign(g.Any-g.M2)).values
  lo=0.;hi=D.max()+1
  for _ in range(60):
   mid=(lo+hi)/2
   if (sat(z,mid,13)<=D).all():lo=mid
   else:hi=mid
  for B in [1,5,10,25]:
   path=sat(z,B,13)
   a=spend(D,z,B,13,'greedy');u=spend(D,z,B,13,'split')
   dif=np.where(abs(a-u)>1e-7)[0]
   if (path<=D+1e-9).all():
    np.testing.assert_allclose(a,u,atol=1e-7)
    np.testing.assert_allclose(a,path,atol=1e-7)
   if len(dif):assert a[dif[0]]>u[dif[0]]
   rows.append(dict(sample=k,beta=B,critical=lo,median_D=np.median(D),min_D=D.min(),min_slack=min(D-path),number_different=len(dif),first_diff=g.month.iloc[dif[0]] if len(dif) else '',max_step_diff=max(abs(a-u))))
   if k=='Bondora':
    cases.append(pd.DataFrame(dict(month=g.month,beta=B,D=D,z=z,when_exhausted=path,greedy=a,split=u)))
    for p,q in [('2013-01','2019-12'),('2020-01','2023-07'),('2021-01','2023-07')]:
     keep=g.month.between(p,q).values
     r=spend(D[keep],z[keep],B,13,'greedy');s=spend(D[keep],z[keep],B,13,'split')
     segments.append(dict(start=p,end=q,beta=B,n=keep.sum(),**paired(abs(s-z[keep])-abs(r-z[keep]))))
 pd.DataFrame(rows).to_csv('out/saturation.csv',index=False)
 pd.concat(cases).to_csv('out/saturation_month.csv',index=False)
 pd.DataFrame(segments).to_csv('out/restarts.csv',index=False)

def lower():
 # Adversarial family: save N, middle N gamble cost probability 1/3,
 # last N vanishes or gamble cost probability 1/4. Expected gain vs zero.
 g=np.random.default_rng(173)
 r=[]
 for n in (50,200,1000,4000):
  for amp,q,offset in [(5,1/3,1),(11,1/4,2)]:
   count=2000;spent=np.zeros(count);reward=np.zeros(count)
   pending=np.zeros((13,count));old=np.zeros_like(pending)
   everclip=np.zeros(count,bool)
   for j in range(n):
    lane=j%13
    spent+=old[lane]
    pending[lane]=0
    act=np.minimum(amp,(offset*n+j+1)-spent-pending.sum(0))
    assert (act>=0).all()
    bad=g.random(count)<q
    old[lane]=act*bad;pending[lane]=act
    reward+=act*(1-2*bad.astype(float));everclip|=act<amp
   r.append(dict(N=n,amp=amp,repetitions=count,mean_gain_per_N=reward.mean()/n,ideal=amp*(1-2*q),se=reward.std()/np.sqrt(count)/n,prob_clip=everclip.mean()))
 pd.DataFrame(r).to_csv('out/lower_mc.csv',index=False)

def test():
 g=np.random.default_rng(2026);records=[]
 for d in [1,3,13]:
  for H in [0,3,12]:
   for j in range(24):
    n=int(g.integers(14,84))
    D=g.uniform(0,25,n)
    z=[-D,D,g.normal(0,5,n),np.where(np.arange(n)%2,D,-D),D/2,0*D][j%6]
    A=np.column_stack([spend(D,z,1,d,k,H) for k in ['zero','cap','half','greedy','split','gate','ogd']])
    for a in A.T:check(a,z,1,d,H)
    a,c,w=mix(A,z,1,d,H)
    records.append(dict(n=n,d=d,H=H,kind=j%6,**c))
 for T in (1,13,100,1000):
  D=np.ones(T);z=np.zeros(T)
  u=spend(D,z,1,13,'greedy');assert u.sum()==T
 # Unscaled mixing can break the cap: d=1, two specialists,
 # first spends 1 vs 0; second spends 1 vs 2. Both outcomes are baseline.
 A=np.array([[1.,0.],[1.,2.]])
 z=np.zeros(2)
 for a in A.T:check(a,z,1,1,1)
 u,c,w=mix(A,z,1,1,1,False)
 assert u.sum()>2
 print('unscaled counterexample',u,u.sum())
 pd.DataFrame(records).to_csv('out/stress.csv',index=False)
 print('passed',len(records),'stress runs')
if __name__=='__main__':sensitivity();lower();test()
