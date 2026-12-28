"""As-of rolling calibration. Only the evaluate() stage reads outcomes of test months."""
import numpy as np,pandas as pd,json
from sklearn.linear_model import LogisticRegression
from pathlib import Path
T=291
B=5
def prepare(d):
 # fixed fills, missing flags, no scaling using future observations
 X=np.column_stack([(d.fico.fillna(730)-730)/50,(d.ltv-75)/15,(d.dti.fillna(35)-35)/10,d.rate-6,
        np.log(d.upb/150000),(d.term-300)/120,d.age,d.s0==1,d.s0==2,d.fico.isna(),d.dti.isna()])
 fit=(d.m<36)&(d.event!=6)
 lr=LogisticRegression(C=1,max_iter=300,tol=1e-9).fit(X[fit],d.event[fit]==3)
 z=lr.decision_function(X);cuts=np.quantile(z[fit],[.2,.4,.6,.8])
 d['band']=np.searchsorted(cuts,z)
 json.dump(dict(coef=lr.coef_.tolist(),intercept=lr.intercept_.tolist(),cut=cuts.tolist(),n=int(fit.sum())),open('results/score.json','w'),indent=2)
 return d
def counts(d,k,kind='full'):
 # first terminal observed by k, everything after k hidden in the as-of exposure table
 m=d.m.to_numpy();g=d.band.to_numpy();e=d.event.to_numpy();end=d.end.to_numpy()
 path=d[['s'+str(i) for i in range(k+1)]].to_numpy()
 current=path[:,-1];past=path[:,:-1].max(1)
 state=np.select([current==2,current==1,past>0],[3,2,1],0)
 if kind=='status':state=np.where(state==1,0,state)
 if kind=='late':state=np.minimum(state,2)
 if kind=='d1':state=np.where(state==2,2,0)
 if kind=='d2':state=np.where(state==3,3,0)
 if kind=='any':state=(state>=2).astype(int)
 if kind=='rich':
  spells=((path[:,1:]>0)&(path[:,:-1]==0)).sum(1)+(path[:,0]>0)
  state=state+4*(past==2)+8*(spells>=2)+16*((path[:,-2]>0)&(current>0))
 S=32 if kind=='rich' else 4
 # 0..S-1 open, S = hit by k, S+1 = exited by k, S+2 lost by k
 pos=np.where(end>k,state,np.where(e==3,S,np.where(e==6,S+2,S+1)))
 assert pos.max()<=S+2
 ix=(m*B+g)*(S+3)+pos
 def tab(w):
  return np.bincount(ix,weights=w,minlength=T*B*(S+3)).reshape(T,B,S+3)
 return tab(np.ones(len(m))),tab(e!=6),tab(e==3)
def forecast(t,tables,k,lag=0,width=3,weight=1):
 exposure,known,hits=tables
 cutoff=t-lag
 train=slice(cutoff-35,cutoff-11);old=slice(cutoff-k-width+1,cutoff-k+1)
 assert train.start>=0 and train.stop-1+12<=cutoff and old.stop-1+k<=cutoff and old.start>=train.stop
 n=known[train].sum(0); y=hits[train].sum(0)
 p1=(y.sum(1)+.5)/(n.sum(1)+1)
 r=n[:,:-3]; h=y[:,:-3]
 q2=(h.sum(1)+.5)/(r.sum(1)+1)
 pool=(h.sum(0)+.5)/(r.sum(0)+1)
 q3=(h+20*pool)/(r+20)
 # exclude only already known losses to follow-up. Do not condition on future availability.
 o=exposure[old].sum(0);o=o[:,:-1]
 alive=o[:,:-2];early=o[:,-2].sum()
 oldN=o.sum()
 oldE=o.sum(1)@p1
 expected=np.array([oldE,early+alive.sum(1)@q2,early+(alive*q3).sum()])
 # test features only: sum across every possible future state incl. missing
 size=exposure[t].sum(1)
 pred=np.clip(p1[None,:]*(1+weight*(expected[:,None]/oldE-1)),1e-8,1-1e-8)
 return pred,expected/oldN,size,old,oldN
def evaluate(t,tables,k,lag=0,width=3,weight=1):
 pred,oldhat,size,old,oldN=forecast(t,tables,k,lag,width,weight)
 _,N,Y=tables; n=N[t].sum(1);y=Y[t].sum(1)
 a=Y[old].sum()/N[old].sum()
 out=dict(month=str(pd.Period('2000-01',freq='M')+t),t=t,n=int(n.sum()),hits=int(y.sum()),unknown=int(size.sum()-n.sum()),rate=y.sum()/n.sum(),old_n=int(oldN),old_actual=a)
 for j,p in enumerate(pred,1):
  b=(y@((1-p)**2)+(n-y)@(p**2))/n.sum()
  ll=-(y@np.log(p)+(n-y)@np.log1p(-p))/n.sum()
  out.update({f'bs{j}':b,f'll{j}':ll,f'pd{j}':size@p/size.sum(),f'exp{j}':n@p,f'old{j}':oldhat[j-1]})
 # additive identity in target units, under unattenuated multiplicative transfer without clipping
 oracle=out['pd1']*a/oldhat[0]
 out['oracle_old']=oracle;out['transfer_bp']=1e4*(oracle-out['rate'])
 for j in (2,3):out['estimation'+str(j)+'_bp']=1e4*(out['pd'+str(j)]-oracle)
 return out
def run():
 Path('results').mkdir(exist_ok=True)
 d=prepare(pd.read_parquet('cohort.pq'))
 assert set(d.m)==set(range(T))
 half=np.random.default_rng(7421).integers(2,size=len(d))
 records=[]
 for name,k,kind,lag,width,w in [('main',3,'full',0,3,1),('k1',1,'full',0,3,1),('k6',6,'full',0,3,1),('lag3',3,'full',3,3,1),('only_current',3,'status',0,3,1),('merge12',3,'late',0,3,1),('rich',3,'rich',0,3,1),('half_update',3,'full',0,3,.5),('one_old',3,'full',0,1,1),('halfA',3,'full',0,3,1),('halfB',3,'full',0,3,1)]:
  sample=d.loc[half==int(name=='halfB')] if name in ['halfA','halfB'] else d
  tabs=counts(sample,k,kind)
  if name=='main':
   # poison immature labels at every cutoff, retain only observable status counts
   for t in range(48,T):
    alt=[v.copy() for v in tabs]
    for v in alt[1:]:v[t-11:]=np.nan
    alt[0][t-k+1:t]=np.nan;alt[0][t]=alt[0][t,:,::-1]
    for a,b in zip(forecast(t,tabs,k)[:3],forecast(t,alt,k)[:3]):np.testing.assert_array_equal(a,b)
   print('cutoff invariance passed',T-48)
   e,n,y=tabs
   pd.DataFrame(dict(state=['clean','cured','D1','D2','already_hit','exit','lost'],N=n[48:].sum((0,1)),D3=y[48:].sum((0,1)),all_n=e[48:].sum((0,1)))).to_csv('results/states.csv',index=False)
   pd.DataFrame(dict(month=np.arange(T),N=e.sum((1,2)),known=n.sum((1,2)),D3=y.sum((1,2)))).to_csv('results/coverage.csv',index=False)
  for t in range(48+lag,T):records.append(dict(case=name,**evaluate(t,tabs,k,lag,width,w)))
 df=pd.DataFrame(records);assert np.isfinite(df.select_dtypes('number')).all().all()
 df.to_csv('results/monthly.csv',index=False)
if __name__=='__main__':run()
