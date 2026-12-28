import pandas as pd,numpy as np
from functools import lru_cache
from policies import policies
from pathlib import Path
@lru_cache(None)
def blk(n,L):
 r=np.random.default_rng(121+L)
 i=(r.integers(n,size=(10000,(n+L-1)//L))[:,:,None]+np.arange(L)).reshape(10000,-1)[:,:n]%n
 counts=np.zeros((10000,n))
 np.add.at(counts,(np.arange(10000)[:,None],i),1.)
 return counts/n
def paired(x):
 o={'delta':x.mean()}
 for L in (12,18,24):o['lo'+str(L)],o['hi'+str(L)]=np.quantile(blk(len(x),L)@x,[.025,.975])
 return o
def execute(data,tag=''):
 s=[];reg=[];log=[];ci=[];weights=[]
 for q,x in data.groupby('sample',sort=False):
  b=x.M2.values;p=x.Any.values;y=x.truth.values
  n=len(x);t=np.arange(1,n+1)
  for B in (1,5,10,25):
   pred,c,w,names=policies(b,p,y,B)
   if B==1:
    j=n//2;yp=y.copy();yp[j:]=10000-y[j:]
    test=policies(b,p,yp,B)[0]
    for k in pred:np.testing.assert_allclose(pred[k][:j+13],test[k][:j+13],atol=1e-8)
   hdr=dict(sample=q,beta=B,T=n)
   reg.append(dict(**hdr,**c))
   weights.append(pd.DataFrame(w,columns=names).assign(sample=q,beta=B,month=x.month.values))
   log.append(pd.DataFrame(dict(sample=q,beta=B,month=x.month.values,truth=y,**pred)))
   for k,v in pred.items():
    err=abs(y-v);diff=err-abs(y-b);h=diff.clip(min=0)
    pf=h.cumsum()/t
    s.append(dict(**hdr,method=k,mae=err.mean(),down=h.mean(),peak=h.max(),prefix=pf.max(),breaches=(pf>B+1e-7).sum(),bad=(diff>1e-7).sum(),moves=(abs(v-b)>1e-7).sum(),netmax=(diff.cumsum()/t).max()))
    for target in ['greedy','certified']:
     ci.append(dict(**hdr,target=target,rival=k,**paired(err-abs(pred[target]-y))))
 for name,f in [('summary',pd.DataFrame(s)),('regret',pd.DataFrame(reg)),('paired',pd.DataFrame(ci)),('predicted',pd.concat(log)),('weights',pd.concat(weights))]:
  f.to_csv('out/'+tag+name+'.csv',index=False)
 if tag:return
 r=pd.DataFrame(s)
 for q in ['C','FM']:
  ref=pd.read_csv('data/check_p4.csv').query('sample==@q and budget==1 and model=="Any"')
  for k,m in [('greedy','delayed'),('split','split13'),('cap','cap')]:
   row=r.query('sample==@q and beta==1 and method==@k').iloc[0]
   z=ref[ref['style']==m].iloc[0]
   np.testing.assert_allclose([row.mae,row.down,row.peak],[z.mae,z.risk,z.peak],atol=1e-7)
 print('PASS',len(s),'methods x samples x budgets, including calibration/audit controls')
if __name__=='__main__':execute(pd.read_csv('out/predictions.csv'))
