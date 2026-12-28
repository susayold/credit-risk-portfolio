"""Post-result sensitivity analyses, not confirmatory tests."""
import numpy as np,pandas as pd
from model import prepare,counts,forecast,evaluate,T
from summarize import ci
d=prepare(pd.read_parquet('cohort.pq'))
base=pd.read_csv('results/monthly.csv')
out=[]
def paired(tag,a,b,level=1):
 gb=(a['bs']-b['bs'])*1e6
 gm=1e4*((a.p-a.rate).abs()-(b.p-b.rate).abs())
 lo,hi=ci(gb);l,h=ci(gm)
 out.append(dict(test=tag,N=len(a),bs_gain=gb.mean(),bs_lo=lo,bs_hi=hi,better=int((gb>0).sum()),mae_gain=gm.mean(),mae_lo=l,mae_hi=h,mae_a=1e4*(a.p-a.rate).abs().mean(),mae_b=1e4*(b.p-b.rate).abs().mean(),bs_a=a.bs.mean(),bs_b=b.bs.mean()))
def simple(c,j):
 x=base[base.case==c].set_index('t')
 return pd.DataFrame(dict(bs=x['bs'+str(j)],p=x['pd'+str(j)],rate=x.rate))
a=simple('main',2);b=simple('main',3)
for name,f in [('through2021',a.index<264),('pre2019',a.index<228),('from2019',a.index>=228),('through2020',a.index<252)]:
 paired(name,a.loc[f],b.loc[f])
for x in ['only_current','merge12','rich']:paired(x+' vs full',simple(x,3),b)
# Deliberately change risk stratification. No new target features after entry.
results=[]
for mode in ['standard','fico','unbanded','repo']:
 if mode=='fico':d.band=np.searchsorted([680,720,750,780],d.fico.fillna(730))
 if mode=='unbanded':d.band=0
 if mode=='repo':
  # use repo rate x UPB x opening status strata
  import model
  model.B=12
  d.band=(np.searchsorted([4,5],d.rate,side='right')*2+(d.upb>=200000).astype(int))*2+(d.s0>0).astype(int)
 E,N,Y=counts(d,3); X=E[:,:,:-1]
 B=E.shape[1]
 # Direct timing benchmark. Each row of features uses only the three old months,
 # age 1,2,3 D3/exit increments and trajectory shares at age 3.
 def monthly(mask):
  return np.bincount(d.m,weights=mask,minlength=T)
 demo=[]
 for j in (1,2,3):
  for hit in [d.event==3,d.event.isin([4,5])]:demo.append(monthly((d.end==j)&hit))
 features=np.column_stack(demo+[X[:,:,j].sum(1) for j in (2,3,1)])/X.sum((1,2))[:,None]
 mods=[];context=[];target=[];data=[]
 for t in range(48,T):
  p,oh,size,old,oldN=forecast(t,(E,N,Y),3)
  train=slice(t-35,t-11)
  r=N[train,:,:-3].sum(0);y=Y[train,:,:-3].sum(0)
  q=(y.sum(1)+.5)/(r.sum(1)+1)
  pool=(y.sum(0)+.5)/(r.sum(0)+1)
  state=(y+20*pool)/(r+20)
  obs=X[old,:,:-2].sum(0); oldE=(X[old].sum(0).sum(1)@p[0])
  # exact centering of behavior increment within each band at historical mix
  means=(state*r).sum(1)/np.maximum(1,r.sum(1))
  delta=(obs*(state-means[:,None])).sum()/oldE
  pcenter=np.clip(p[1]+p[0]*delta,1e-8,1-1e-8)
  n=N[t].sum(1);hit=Y[t].sum(1);rate=hit.sum()/n.sum()
  def metrics(prob):
   return dict(t=t,bs=(hit@(1-prob)**2+(n-hit)@prob**2)/n.sum(),p=size@prob/size.sum(),rate=rate)
  pred=size@p[0]/size.sum()
  context.append([pred,oh[0],oh[1]-oh[0],*features[old].mean(0)])
  target.append(rate-pred)
  data.append(dict(M1=metrics(p[0]),M2=metrics(p[1]),M3=metrics(p[2]),center=metrics(pcenter)))
  # expanding ridge fit to matured new-cohort forecast residuals, 60 months minimum.
  # standardization trained on eligible months only; penalty 1 per training row.
  if len(context)>=72:
   for label,nb in [('R2',9),('R3',12)]:
    A=np.array(context)[:,:nb];trainX=A[:-12];u=trainX.mean(0);sd=trainX.std(0).clip(1e-8)
    Z=(trainX-u)/sd;v=np.array(target[:-12])
    coef=np.linalg.solve(Z.T@Z+len(Z)*np.eye(nb),Z.T@(v-v.mean()))
    shift=v.mean()+(A[-1]-u)/sd@coef
    data[-1][label]=metrics(np.clip(p[0]*(1+shift/pred),1e-8,1-1e-8))
 for item in data:
  for method,values in item.items():results.append(dict(mode=mode,model=method,**values))
 def sel(key):return pd.DataFrame([x[key] for x in data if key in x]).set_index('t')
 paired(mode+' M2 vs M3',sel('M2'),sel('M3'))
 paired(mode+' M2 vs centered',sel('M2'),sel('center'))
 paired(mode+' R2 vs R3',sel('R2'),sel('R3'))
 paired(mode+' M2 vs M3 matched R',sel('M2').loc[sel('R2').index],sel('M3').loc[sel('R2').index])
 paired(mode+' R2 vs M3',sel('R2'),sel('M3').loc[sel('R2').index])
pd.DataFrame(results).to_csv('results/extra_monthly.csv',index=False)
z=pd.DataFrame(out);z.to_csv('results/robustness.csv',index=False)
print(z.iloc[:,:11].round(3).to_string(index=False))
