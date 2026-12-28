import numpy as np,pandas as pd
from functools import lru_cache
@lru_cache(None)
def blocks(n,L):
 rng=np.random.default_rng(9360+L)
 idx=(rng.integers(n,size=(10000,(n+L-1)//L))[:,:,None]+np.arange(L)).reshape(10000,-1)[:,:n]%n
 M=np.zeros((10000,n))
 np.add.at(M,(np.arange(len(idx))[:,None],idx),1.)
 return M/n
f=pd.read_csv('out/monthly.csv');f.bs*=1e6
summ=[];ci=[];revs=[]
for name,g in f.groupby('sample'):
 m=g.query("model=='M6'").set_index('t')
 r=g.query("model=='M3'").set_index('t')
 if name in ['A','B']:
  x=pd.read_csv(f'out/month_{name}1.csv').query("model=='M3' and t>=72").set_index('t')
  sel=(x.old3-x.old_actual).abs()<(x.old2-x.old_actual).abs()-1e-13
  rev=sel & (r.excess>1e-9)
  revs.append(dict(sample=name,gain_source=sel.sum(),reversed=rev.sum(),still_bad=(m.excess[rev]>1e-9).sum(),harm3=r.down[rev].sum(),harm6=m.down[rev].sum()))
 for method,d in g.groupby('model'):
  d=d.set_index('t')
  for period,mask in [('all',np.ones(len(m),bool)),('no2020',~m.month.str.startswith('2020')),('pre2019',m.month<'2019-01'),('since2022',m.month>='2022-01')]:
   a=d[mask];b=m[mask]
   if not len(a):continue
   row=dict(sample=name,period=period,model=method,T=len(a),loans=a.n.sum(),events=a.hits.sum(),bs=a.bs.mean(),mae=a.ae.mean(),downside=a.down.mean(),useful=a.gain.mean(),objective=a.objective.mean(),peak=a.down.max(),worst_month=a.down.idxmax(),bad=(a.down>1e-9).sum(),gt10=(a.down>10).sum(),gt25=(a.down>25+1e-9).sum(),max_shift=a['shift'].abs().max(),signed=1e4*(a.pd-a.rate).mean())
   summ.append(row)
   if method=='M6' or period!='all':continue
   for key in ['ae','bs','down','gain','objective']:
    v=(a[key]-b[key]).to_numpy();c=dict(sample=name,model=method,metric=key,diff=v.mean())
    for L in [12,18,24]:
     c['lo'+str(L)],c['hi'+str(L)]=np.quantile(blocks(len(a),L)@v,[.025,.975])
    ci.append(c)
s=pd.DataFrame(summ);C=pd.DataFrame(ci);R=pd.DataFrame(revs)
s.to_csv('out/summary.csv',index=False);C.to_csv('out/paired.csv',index=False);R.to_csv('out/reversal.csv',index=False)
print(s.query("period=='all' and sample!='FM_alt' and model in ['M1','M2','M3','M4','M5','M6','Aligned','Any','CapAny','CP-LV','DirectStatus','Uniform']").iloc[:,[0,2,6,7,8,10,11,13,14,15]].round(3).to_string(index=False))
print(C.query("metric=='objective' and sample!='FM_alt' and model in ['CP-LV','M3','Any','M2','CapAny','Uniform']").iloc[:,:6].round(3).to_string(index=False))
print(R)
