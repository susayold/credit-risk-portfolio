"""Retrospective diagnostics. Not for hyperparameter selection."""
import numpy as np,pandas as pd,sys
from sklearn.metrics import roc_auc_score
from analysis import ci
evals=[];front=[];changes=[]
for sample in sys.argv[1:] or ['A','B']:
 for lag in [0,3]:
  g=pd.read_csv(f'out/decisions_{sample}{lag}.csv')
  f=pd.read_csv(f'out/month_{sample}{lag}.csv')
  def take(model):return f[f.model==model].reset_index(drop=True)
  m2=take('M2');m3=take('M3');anylate=take('Any')
  bad=g.harm3>1e-9;bad4=g.harm4>1e-9
  z=(g.old2-g.old_actual).abs()-(g.old3-g.old_actual).abs()
  scope=dict(sample=sample,lag=lag)
  evals.append(dict(**scope,n=len(g),auc_harm=roc_auc_score(bad,1-g.w),auc_reverse=roc_auc_score(g.reversal,1-g.w),abstain=(g.w==0).sum(),abstain_bad=(bad&(g.w==0)).sum(),abstain_good=((g.harm3 < -1e-9)&(g.w==0)).sum(),rescued=(bad&~bad4).sum(),newly_hurt=(bad4&~bad).sum(),mean_saved=g.avoided.mean(),mean_lost=g.lost_gain.mean(),net=g.avoided.mean()-g.lost_gain.mean(),mean_alpha=g.w.mean(),source_gain_bp=z.mean()*1e4))
  for name,m in [('M3',m3),('Any',anylate)]:
   for a in np.linspace(0,1,101):
    ae=1e4*((m2.pd+a*(m.pd-m2.pd))-g.rate).abs()
    h=ae-1e4*(m2.pd-g.rate).abs()
    front.append(dict(**scope,model=name,weight=a,mae=ae.mean(),downside=h.clip(lower=0).mean(),harm_count=(h>1e-9).sum()))
  for k in ('M3','M4','M5','Any','Aligned'):
   m=take(k)
   h=1e4*((m.pd-m.rate).abs()-(m2.pd-m2.rate).abs())
   for year in np.unique(g.month.str[:4]):
    idx=g.month.str[:4]==year
    changes.append(dict(**scope,model=k,year=year,n=idx.sum(),downside=h[idx].clip(lower=0).mean(),mae_gain=-h[idx].mean(),bs_gain=1e6*(m2.bs[idx]-m.bs[idx]).mean()))
print(pd.DataFrame(evals).round(4).to_string(index=False))
for key,rows in [('diagnostic',evals),('frontier',front),('annual',changes)]:pd.DataFrame(rows).to_csv('out/'+key+'.csv',index=False)
