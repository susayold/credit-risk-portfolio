"""Post hoc replication: freeze source decision vs re-estimate; never used to tune M4."""
import pandas as pd,numpy as np
from model import forecast
from experiment import markov
sets={s:dict(np.load('data/'+s+'.npz')) for s in 'AB'}
rows=[];paired=[];compare=[];changes=[]
for lag in [0,3]:
 for src in 'AB':
  d=sets[src]
  F=dict(np.load(f'out/forecasts_{src}{lag}.npz'))
  pr={k:F['p'][:,i] for i,k in enumerate(F['model'])}
  g=pd.read_csv(f'out/decisions_{src}{lag}.csv')
  # Re-evaluate selected unchanged forecasts on both target partitions,
  # keeping source information, weights and estimated conditional probabilities fixed.
  for dest in 'AB':
   t=g.t.to_numpy()
   D=sets[dest];e=D['e0'][t];n=D['n0'][t];hits=D['y0'][t]
   actual=hits.sum((1,2))/n.sum((1,2))
   scope=dict(src=src,dest=dest,lag=lag)
   for model in ('M2','M3','M4','M5','Any','Aligned'):
    q=pr[model]
    ae=np.abs((e*q).sum((1,2))/e.sum((1,2))-actual)*1e4
    bs=((hits*(1-q)**2+(n-hits)*q**2).sum((1,2))/n.sum((1,2)))*1e6
    if model=='M2':ref=ae
    h=ae-ref
    if model=='M3':
     rev=g.source_better&(h>1e-9)
     if src==dest:
      np.testing.assert_equal(g.reversal.to_numpy(),rev.to_numpy())
      np.testing.assert_allclose(g.harm3,h,atol=1e-8)
     for i in range(len(g)):
      rows.append(dict(**scope,month=g.month.iloc[i],reversal=rev.iloc[i],harm=h[i]))
    compare.append(dict(**scope,model=model,mae=ae.mean(),bs=bs.mean(),down=np.maximum(h,0).mean(),bad=(h>1e-9).sum()))
  # Same-old nowcasts of the aligned alternatives. M4 has the M3 source by design.
  for r in g.itertuples():
   c=r.t-lag
   p,old,size,sl,_=forecast(r.t,(d['E'],d['N'],d['Y']),3,lag)
   oldany=forecast(r.t,(d['A'],d['U'],d['V']),3,lag)[1][2]
   q=markov(d['flow'],c,0,3)
   o=d['E'][sl].sum(0)[:,:-1]
   aligned=(o[:,-2].sum()+(o[:,:4]*q).sum())/o.sum()
   for method,a in [('M3',old[2]),('M4',old[2]),('Any',oldany),('Aligned',aligned)]:
    i=r.Index
    new=lambda key:(pr[key][i]*d['e0'][r.t]).sum()/d['e0'][r.t].sum()
    h=(abs(new(method)-r.rate)-abs(new('M2')-r.rate))*1e4
    gain=(abs(old[1]-r.old_actual)-abs(a-r.old_actual))*1e4
    changes.append(dict(sample=src,lag=lag,model=method,month=r.month,old_gain=gain,new_harm=h,old_better=gain>1e-9,reversal=gain>1e-9 and h>1e-9))
df=pd.DataFrame(rows)
for lag in [0,3]:
 def pair(key):return df[(df.src==key[0])&(df.dest==key[1])&(df.lag==lag)].set_index('month')
 for k,j in [('AA','BB'),('AA','AB'),('BB','BA'),('AA','BA'),('BB','AB')]:
  u=pair(k);v=pair(j)
  def summarize(name,sel):
   x=u[sel];y=v[sel];both=x.reversal&y.reversal
   paired.append(dict(lag=lag,period=name,left=k,right=j,n=len(x),left_rev=x.reversal.sum(),right_rev=y.reversal.sum(),overlap=both.sum(),
    jaccard=both.sum()/(x.reversal|y.reversal).sum(),frac_left=x.harm[both].sum()/x.harm[x.reversal].sum(),frac_right=y.harm[both].sum()/y.harm[y.reversal].sum()))
  summarize('all',u.index>'')
  summarize('excl_2020',~u.index.str.startswith('2020'))
for filename,tab in [('replication',paired),('switch_target',compare),('source_target',rows),('old_new',changes)]:
 pd.DataFrame(tab).to_csv('out/'+filename+'.csv',index=False)
print(pd.DataFrame(paired).head(10).round(4).to_string(index=False))
print(pd.DataFrame(changes).query("lag==0").groupby(['sample','model'])[['old_better','reversal']].sum())
