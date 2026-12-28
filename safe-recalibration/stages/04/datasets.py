"""Build vintage-level data. All rates and movements on bp scale."""
from pathlib import Path
import numpy as np,pandas as pd
from m6 import hedge
from model import forecast
def fan(q):
 a=pd.read_csv(f'data/month_{q}1.csv').query('t>=72')
 b=a.pivot(index='t',columns='model',values='pd')
 z=a.query("model=='M2'").set_index('t')
 for key in ['old2','old3','old_actual','TV','n','hits','rate','C','G']:
  b[key]=z[key]
 b['dbrier']=a.query("model=='M3'").set_index('t').bs-z.bs
 b['CP']=pd.read_csv('data/cp_'+q+'.csv').set_index('t').pd
 b['month']=z.month
 d=dict(np.load('data/'+q+'.npz'))
 f=dict(np.load(f'data/forecasts_{q}1.npz'))
 seq=[];ratio=[];nc=[]
 for t in b.index:
  e,n,y=[d[key][t].ravel() for key in ('e0','n0','y0')]
  p=dict(zip(f['model'],f['p'][t-49].reshape(len(f['model']),-1)))
  seq.append((t,p,e,n,y))
  preds,old,size,sl,_=forecast(t,(d['E'],d['N'],d['Y']),3,1)
  ratio.append((size@preds[0]/size.sum())/old[0])
  nc.append(d['N'][sl].sum())
  np.testing.assert_allclose(old[1:],b.loc[t,['old2','old3']].to_numpy(float),atol=1e-10)
  np.testing.assert_allclose(preds@size/size.sum(),b.loc[t,['M1','M2','M3']].to_numpy(float),atol=1e-10)
 b['k']=ratio;b['source_n']=nc
 return finish(q,b,seq)
def fm(q):
 d=dict(np.load('data/fm.npz'));n=d['n'];y=d['dq' if q=='FM' else 'composite']
 rec=[];seq=[]
 for t in range(38,len(n)):
  H=slice(t-36,t-12);O=slice(t-3,t)
  m=n[H].sum(0);h=y[H].sum(0);o=n[O].sum(0)
  p0=(h.sum(1)+.5)/(m.sum(1)+1)
  p={'M2':np.repeat(p0,3)}
  def mix(x):return x.sum(1)/x.sum()
  r=dict(t=t,month=str(pd.Period('2013-01')+t),n=n[t].sum(),hits=y[t].sum(),rate=y[t].sum()/n[t].sum(),
      TV=.5*abs(mix(o)-mix(n[t])).sum(),old2=p0@mix(o),old_actual=y[O].sum()/o.sum(),source_n=o.sum())
  for key in ['M3','Any']:
   def merge(a):return a if key=='M3' else np.column_stack((a[:,0],a[:,1:].sum(1)))
   M,Y,S=map(merge,[m,h,o])
   pool=(Y.sum(0)+.5)/(M.sum(0)+1)
   Q=(Y+20*pool)/(M+20)
   if key=='M3':
    r['old3']=(S*Q).sum()/o.sum()
    p['DirectStatus']=Q.ravel()
   p[key]=np.repeat(np.clip(p0*((S*Q).sum()/(o.sum(1)@p0)),0,1),3)
  e=n[t].ravel();a=y[t].ravel()
  seq.append((t,p,e,e,a));r.update({k:v@e/e.sum() for k,v in p.items()})
  r['k']=r['M2']/r['old2']
  delta=p['M3']-p['M2'];r['C']=e@delta**2/e.sum();r['G']=(a-e*p['M2'])@delta/e.sum()
  def bs(v):return (a@(1-v)**2+(e-a)@v**2)/e.sum()
  r['dbrier']=bs(p['M3'])-bs(p['M2'])
  rec.append(r)
 return finish(q,pd.DataFrame(rec).set_index('t'),seq)
def finish(q,b,seq):
 pred=hedge(seq)[0]
 b['M6']=[r[1]@x[2]/x[2].sum() for r,x in zip(pred,seq)]
 for c in set(['rate','old2','old3','old_actual','M1','M2','M3','M4','M5','M6','CP','Any','Aligned','DirectStatus','Half','Short','Global','NoCap','Q25','Q75']).intersection(b.columns):b[c]*=10000
 b['sample']=q
 assert len(b) in [46,219] and not b.isna().any().any()
 assert max(abs(b.dbrier-(b.C-2*b.G)))<1e-12
 if q!='C':
  check=pd.read_csv('data/monthly.csv').query('sample==@q')
  for m in ('M2','M3','M6','Any'):
   np.testing.assert_allclose(b[m],check[check.model==m].pd*1e4,atol=1e-8)
 return b.reset_index()
