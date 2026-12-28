"""Exploratory, adaptive score bands, sparse support fallback, fixed-weight comparison."""
from model import *
from summarize import ci
d=prepare(pd.read_parquet('cohort.pq'))
E,N,Y=counts(d,3)
np.savez_compressed('results/counts.npz',exposure=E,known=N,hits=Y)
def evaluate_support(tag,v):
 rows=[]
 for t in range(48,T):
  e,n,y=v
  support=n[t-35:t-11].sum((0,2))
  rare=support<500
  tabs=v
  if tag.endswith('pool') and rare.any():
   # Merge sparse subgroups into most populated stratum including test exposure.
   tabs=[c.copy() for c in v];dest=support.argmax()
   for c in tabs:
    c[:,dest]+=c[:,rare].sum(1);c[:,rare]=0
  p,_,_,_,_=forecast(t,tabs,3)
  r=evaluate(t,tabs,3)
  ns=tabs[1][t].sum(1);ys=tabs[2][t].sum(1)
  r['rare_count']=int(n[t,rare].sum());r['rare_bands']=int(rare.sum())
  r['fixed_gain']=np.nan if min(ns)==0 else 1e4*(np.abs(p[1]-ys/ns)-np.abs(p[2]-ys/ns)).mean()
  rows.append(dict(method=tag,**r))
 a=pd.DataFrame(rows);bs=1e6*(a.bs2-a.bs3);ma=1e4*((a.pd2-a.rate).abs()-(a.pd3-a.rate).abs())
 z=a.fixed_gain.dropna()
 print(tag,bs.mean(),ci(bs),ma.mean(),ci(ma),a.rare_count.sum(),len(z),z.mean(),ci(z) if len(z) else '')
 return a
res=[evaluate_support('original',(E,N,Y)),evaluate_support('original_pool',(E,N,Y))]
# Replace frozen bins by within-entry-month ranks of the frozen linear predictor.
fit=json.load(open('results/score.json'));w=fit['coef'][0]
d['score']=sum(x*a for x,a in zip([(d.fico.fillna(730)-730)/50,(d.ltv-75)/15,(d.dti.fillna(35)-35)/10,d.rate-6,
 np.log(d.upb/150000),(d.term-300)/120,d.age,d.s0==1,d.s0==2,d.fico.isna(),d.dti.isna()],w))
d.band=np.ceil(5*d.groupby('m').score.rank(pct=True,method='average')).astype(int)-1
res.append(evaluate_support('rank',counts(d,3)))
pd.concat(res).to_csv('results/support.csv',index=False)
