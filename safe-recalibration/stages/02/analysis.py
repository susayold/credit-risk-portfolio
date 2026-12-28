"""Paired calendar inference. Positive gains = first minus second loss."""
import numpy as np,pandas as pd
from functools import lru_cache
EPS=1e-9
@lru_cache(None)
def blocks(n,L):
 rng=np.random.default_rng(251203+L)
 roots=rng.integers(n,size=(10000,(n+L-1)//L))
 idx=(roots[:,:,None]+np.arange(L)).reshape(10000,-1)[:,:n]%n
 cnt=np.zeros((len(idx),n))
 np.add.at(cnt,(np.arange(len(idx))[:,None],idx),1.)
 return cnt/n
def ci(v,L):
 return np.quantile(blocks(len(v),L)@v,[.025,.975])
def batch(sample,lag):
 f=pd.read_csv(f'out/month_{sample}{lag}.csv')
 f['ae']=1e4*(f.rate-f.pd).abs()
 f['b']=1e6*f.bs
 def slice_model(name):return f[f.model==name].set_index('t')
 base=slice_model('M2');full=slice_model('M3');gate=slice_model('M4');m1=slice_model('M1')
 months=base.month.str[:4].astype(int)
 source=(base.old2-base.old_actual).abs()>(base.old3-base.old_actual).abs()+1e-13
 reversal=source&(full.ae>base.ae+EPS)
 g=gate.copy()
 g['source_better']=source;g['reversal']=reversal
 g['harm3']=full.ae-base.ae;g['harm4']=gate.ae-base.ae
 g['rescued']=reversal&(g.harm4<=EPS)
 g['avoided']=g.harm3.clip(lower=0)-g.harm4.clip(lower=0)
 g['lost_gain']=(-g.harm3).clip(lower=0)-(-g.harm4).clip(lower=0)
 g.to_csv(f'out/decisions_{sample}{lag}.csv')
 scope=dict(sample=sample,lag=lag)
 for model in f.model.unique():
  x=slice_model(model);h=x.ae-base.ae;hb=x.b-base.b
  summary.append(dict(**scope,model=model,months=len(x),n=x.n.sum(),D3=x.hits.sum(),mae=x.ae.mean(),brier_micro=x.b.mean(),log_loss=x.ll.mean(),OE=x.hits.sum()/x.expected.sum(),
    harm_months=(h>EPS).sum(),wins=(h<-EPS).sum(),lost_vs_M1=(x.ae>m1.ae+EPS).sum(),downside1=(x.ae-m1.ae).clip(lower=0).mean(),downside=h.clip(lower=0).mean(),upside=(-h).clip(lower=0).mean(),worst=h.max(),date=x.month.loc[h.idxmax()],over10=(h>10).sum(),bs_downside=hb.clip(lower=0).mean(),bs_bad=(hb>EPS).sum(),
    bad_in_M3_reversals=(h[reversal]>EPS).sum(),downside_total_reversals=h[reversal].clip(lower=0).sum(),better_old_M3=source.sum(),total_reversals=reversal.sum()))
 for setname,sel in [('all',months>0),('through2021',months<=2021),('2022+',months>=2022),('before2019',months<2019),('2019-21',months.between(2019,2021)),('learned',gate.used>=36)]:
  for a,b in [('M2','M3'),('M2','M4'),('M3','M4'),('M1','M4'),('M5','M4'),('Any','M4'),('Half','M4'),('Q75','M4'),('NoCap','M4'),('Global','M4'),('M2','M5'),('M3','M5'),('M3','Aligned'),('M4','Aligned'),('Any','Aligned'),('Any','M3'),('M5','Aligned')]:
   x=slice_model(a);y=slice_model(b)
   u=x.ae-base.ae;v=y.ae-base.ae
   stats={'b':x.b-y.b,'mae':x.ae-y.ae,'down':u.clip(lower=0)-v.clip(lower=0),'up':(-u).clip(lower=0)-(-v).clip(lower=0),'freq':(u>EPS).astype(int)-(v>EPS).astype(int),'bs_down':(x.b-base.b).clip(lower=0)-(y.b-base.b).clip(lower=0)}
   row=dict(**scope,period=setname,pair=a+'-'+b,n=sel.sum())
   for key,z in stats.items():
    vals=z[sel].to_numpy();row[key]=vals.mean()
    for length in ([12,18,24] if setname=='all' else [12]):
     row[f'{key}_lo{length}'],row[f'{key}_hi{length}']=ci(vals,length)
   assert abs(row['mae']-row['down']+row['up'])<1e-8
   contrasts.append(row)
 # Post hoc timing diagnostics. Identical multiset of weights shifted circularly.
 # Not available for choosing a real-time policy.
 w=gate.w.to_numpy();W=np.stack([np.roll(w,i) for i in range(len(w))]+[np.repeat(w.mean(),len(w))])
 update=(full.pd-base.pd).to_numpy()
 er=1e4*np.abs((base.pd-base.rate).to_numpy()+W*update)
 bs=base.b.to_numpy()+1e6*((W**2)*base.C.to_numpy()-2*W*base.G.to_numpy())
 np.testing.assert_allclose(bs[0],gate.b,atol=1e-7)
 np.testing.assert_allclose(er[0],gate.ae,atol=1e-7)
 for j in range(len(W)):
  timing.append(dict(**scope,offset=j if j<len(w) else -1,kind='gate' if j==0 else ('constant_mean' if j==len(w) else 'shifted'),mean_w=W[j].mean(),b=bs[j].mean(),ae=er[j].mean(),downside=np.maximum(0,er[j]-base.ae.to_numpy()).mean(),negative=(er[j]>base.ae.to_numpy()+EPS).sum()))
 for weight,grp in g.groupby('w'):
  weights.append(dict(**scope,w=weight,months=len(grp),bad_M3=(grp.harm3>EPS).sum(),bad_M4=(grp.harm4>EPS).sum(),reversals=grp.reversal.sum(),rescues=grp.rescued.sum(),avoided_total=grp.avoided.sum(),forgone_total=grp.lost_gain.sum()))
if __name__=='__main__':
 import sys
 summary=[];contrasts=[];timing=[];weights=[]
 for a in sys.argv[1:] or ['A','B']:
  for lag in [0,3]:batch(a,lag)
 for name,rows in zip(['scores','contrasts','timing','weights'],[summary,contrasts,timing,weights]):
  pd.DataFrame(rows).to_csv('out/'+name+'.csv',index=False)
