"""Exploratory checks: full interval of observed ages, partial information ablations, fixed weights."""
import numpy as np,pandas as pd
from model import prepare,counts,forecast,T
from summarize import ci
from scipy.optimize import minimize
from scipy.special import expit,logit
d=prepare(pd.read_parquet('cohort.pq'))
tabs={k:counts(d,k) for k in range(1,12)}
base=pd.read_csv('results/monthly.csv').query("case=='main'").set_index('t')
r=[];band=[]
def add(t,tag,p,old,actual):
 _,n,y=tabs[3];n=n[t].sum(1);y=y[t].sum(1)
 b=(y@((1-p.T)**2)+(n-y)@(p.T**2))/n.sum()
 ae=1e4*np.abs(p@n/n.sum()-y.sum()/n.sum())
 raw=1e4*np.abs(p-y/np.maximum(1,n))
 fixed=raw[:,n>0].mean(1)
 for j in range(3):
  r.append(dict(tag=tag,t=t,j=j+1,bs=b[j],ae=ae[j],fixed=fixed[j],old=1e4*abs(old[j]-actual)))
 if tag=='main':
  for g in range(5):band.append(dict(t=t,g=g,n=n[g],y=y[g],M1=p[0,g],M2=p[1,g],M3=p[2,g]))
  np.testing.assert_allclose(b,base.loc[t,['bs1','bs2','bs3']].to_numpy().astype(float),atol=1e-12)
for t in range(48,T):
 # exactly one old month per age, observed up to common cutoff
 arr=[]
 for k,v in tabs.items():
  p,rate,size,sl,ns=forecast(t,v,k,width=1)
  arr.append([*(rate*ns),ns,v[1][sl].sum(),v[2][sl].sum()])
 for first in [1,5]:
  z=np.sum(arr[first-1:],axis=0)
  pnew=np.clip(p[0]*z[:3,None]/z[0],1e-8,1-1e-8)
  add(t,'ages%d-11'%first,pnew,z[:3]/z[3],z[5]/z[4])
for kind in ['full','d1','d2','any','late','status']:
 v=counts(d,3,kind)
 for t in range(48,T):
  p,rate,size,sl,ns=forecast(t,v,3)
  add(t,'main' if kind=='full' else kind,p,rate,v[2][sl].sum()/v[1][sl].sum())
df=pd.DataFrame(r);df.to_csv('results/ages_monthly.csv',index=False)
stats=[]
def compare(tag,x,y):
 row=dict(test=tag)
 for col,w in [('bs',1e6),('ae',1),('old',1),('fixed',1)]:
  z=w*(x[col]-y[col]);l,h=ci(z)
  row.update({col:z.mean(),col+'_lo':l,col+'_hi':h,col+'_a':w*x[col].mean(),col+'_b':w*y[col].mean()})
 stats.append(row)
def get(name,model):
 return df[(df.tag==name)&(df.j==model)].set_index('t')
for tag in df.tag.unique():
 compare('M2-M3 '+tag,get(tag,2),get(tag,3))
 if tag not in ['main','ages1-11','ages5-11']:compare(tag+' minus full',get(tag,3),get('main',3))
compare('all ages M2 - main M3',get('ages1-11',2),get('main',3))
z=pd.DataFrame(stats);z.to_csv('results/age_tests.csv',index=False)
print(z[['test','bs','bs_lo','bs_hi','ae','ae_lo','ae_hi','old','old_lo','old_hi','fixed']].round(3).to_string(index=False))
f=pd.DataFrame(band);f.to_csv('results/bands.csv',index=False)
print('zero bands',sum(f.n==0));print(z.iloc[2].round(3))
from sklearn.metrics import roc_auc_score
a=[]
for j in range(1,4):
 p=f['M'+str(j)].to_numpy();n=f.n.to_numpy();y=f.y.to_numpy();v=logit(p)
 def obj(theta):
  u=theta[0]+theta[1]*v;e=n*expit(u)-y
  return (n@np.logaddexp(0,u)-y@u)/n.sum(),np.array([e.sum(),v@e])/n.sum()
 fit=minimize(obj,[0.,1.],jac=True,method='BFGS',tol=1e-10)
 a.append(dict(model=j,intercept=fit.x[0],slope=fit.x[1],pooled_auc=roc_auc_score(np.r_[np.ones(len(f)),np.zeros(len(f))],np.r_[p,p],sample_weight=np.r_[y,n-y])))
print(a);pd.DataFrame(a).to_csv('results/calibration.csv',index=False)
