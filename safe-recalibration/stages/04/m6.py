"""Portfolio MAE downside budget + delayed exponential weights. Labels through t-13 only."""
import numpy as np,pandas as pd
from scipy.special import softmax
from pathlib import Path
def fan(name):
 z=np.load('data/'+name+'.npz')
 f=np.load(f'out/forecasts_{name}1.npz')
 g=pd.read_csv(f'out/month_{name}1.csv')
 ix=g[g.model=='M2'].t.values
 for j,t in enumerate(ix):
  if t<72:continue
  p={k:q.flatten() for k,q in zip(f['model'],f['p'][j])}
  yield t,p,z['e0'][t].flatten(),z['n0'][t].flatten(),z['y0'][t].flatten()
def freddie(use='dq'):
 z=np.load('data/fm.npz');n=z['n'];y=z[use]
 # first-payment months Mar 2013 through Dec 2019, proxy snapshot at age 12.
 assert np.min(n[2:].sum((1,2)))>0
 for t in range(38,len(n)):
  hist=slice(t-36,t-12);old=slice(t-3,t)
  m=n[hist].sum(0);h=y[hist].sum(0);o=n[old].sum(0)
  p0=(h.sum(1)+.5)/(m.sum(1)+1)
  p={'M2':p0}
  for key in ['M3','Any']:
   def mat(a):return a if key=='M3' else np.column_stack((a[:,0],a[:,1:].sum(1)))
   M,H,O=map(mat,[m,h,o])
   pool=(H.sum(0)+.5)/(M.sum(0)+1)
   q=(H+20*pool)/(M+20)
   p[key]=np.clip(p0*((O*q).sum()/(o.sum(1)@p0)),0,1)
  # Deliberately reserve status for previous vintages, even though contemporaneous
  # status exists here. DirectStatus is the essential unrestricted comparator.
  q=(h+20*(h.sum(0)+.5)/(m.sum(0)+1))/(m+20)
  p={k:np.repeat(v,3) for k,v in p.items()}
  p['DirectStatus']=q.flatten()
  yield t,p,n[t].flatten(),n[t].flatten(),y[t].flatten()
experts=['hold','binary_half','binary_full','states_half','states_full']
def hedge(seq,B=25.,penalty=1.,delay=13):
 # Relative rather than absolute loss, measured in basis points.
 D=len(seq);K=len(experts);width=(2+penalty)*B
 eta=np.sqrt(8*np.log(K)/((2*delay-1)*D))
 queue={};running=np.zeros(K);rows=[];losses=[]
 for t,p,e,n,y in seq:
  if t-delay in queue:running+=queue.pop(t-delay)
  w=softmax(-eta*running/width)
  base=p['M2'];a=p['Any'];f=p['M3']
  raw=np.stack([base,(base+a)/2,a,(base+f)/2,f])
  delta=1e4*((raw-base)@e/e.sum())
  scale=np.minimum(1,B/np.maximum(abs(delta),1e-16))
  act=base+(raw-base)*scale[:,None]
  pred=w@act;avg=act.mean(0)
  assert np.max(abs((act-base)@e/e.sum()))<=B/1e4+1e-12
  # Future feedback is sealed until t+13.
  truth=y.sum()/n.sum()
  gap=1e4*(abs(act@e/e.sum()-truth)-abs(base@e/e.sum()-truth))
  v=gap+penalty*np.maximum(gap,0);queue[t]=v;losses.append(v)
  assert v.min()>=-B-1e-7 and v.max()<=B*(1+penalty)+1e-7
  x=1e4*(abs(pred@e/e.sum()-truth)-abs(base@e/e.sum()-truth))
  obj=x+penalty*max(x,0)
  assert obj<=w@v+1e-7
  rows.append((t,pred,avg,act,w,obj,w@v))
 loss=np.array(losses)
 cert=dict(cap=B,penalty=penalty,T=D,eta=eta,objective_sum=sum(r[-2] for r in rows),linear_sum=sum(r[-1] for r in rows),best_fixed=experts[np.argmin(loss.sum(0))],best_sum=loss.sum(0).min(),bound=width*np.sqrt((2*delay-1)*D*np.log(K)/2))
 cert['regret']=cert['objective_sum']-cert['best_sum']
 assert cert['regret']<=cert['bound']+1e-6
 return rows,cert
def score(name):
 fm=name.startswith('FM')
 seq=list(freddie('composite' if name=='FM_alt' else 'dq') if fm else fan(name))
 allpred=[dict(w[1]) for w in seq];certs=[];weights=[]
 for B,L in [(25,1),(5,1),(10,1),(50,1),(100,1),(25,0),(25,2)]:
  results,cert=hedge(seq,B,L);certs.append(dict(sample=name,**cert))
  for j,(t,p,avg,act,w,_,_) in enumerate(results):
   if B==25 and L==1:
    weights.append(dict(sample=name,t=t,**dict(zip(experts,w))))
    allpred[j].update(dict(M6=p,Uniform=avg,CapAny=act[2],CapM3=act[4],CapAny50=act[1],CapM350=act[3]))
   else:allpred[j][f'M6_{B}_{L}']=p
 # Change unavailable labels in the last 13 months. Predictions must be invariant.
 altered=[(t,p,e,n,y if i<len(seq)-13 else n-y) for i,(t,p,e,n,y) in enumerate(seq)]
 alt=hedge(altered)[0]
 for i in range(len(seq)):np.testing.assert_allclose(alt[i][1],allpred[i]['M6'])
 records=[]
 for (t,_,e,n,y),models in zip(seq,allpred):
  month=str(pd.Period('2013-01' if fm else '2000-01',freq='M')+t)
  for model,p in models.items():
   bs=(y@(1-p)**2+(n-y)@p**2)/n.sum()
   records.append(dict(sample=name,t=t,month=month,model=model,n=n.sum(),hits=y.sum(),rate=y.sum()/n.sum(),pd=p@e/e.sum(),bs=bs))
 d=pd.DataFrame(records)
 if not fm:
  cp=pd.read_csv('out/cp_'+name+'.csv')
  for k in ['rate','n','t','hits']:np.testing.assert_allclose(d[d.model=='M2'][k],cp[k])
  cp['model']='CP-LV';cp['month']=d[d.model=='M2'].month.values
  d=pd.concat((d,cp[d.columns]),ignore_index=True)
 d['ae']=1e4*(d.pd-d.rate).abs();base=d.query("model=='M2'").set_index('t')
 d['excess']=d.ae-d.t.map(base.ae);d['down']=d.excess.clip(lower=0)
 d['gain']=(-d.excess).clip(lower=0);d['objective']=d.ae+d.down
 d['shift']=1e4*(d.pd-d.t.map(base.pd))
 assert d.loc[d.model=='M6','shift'].abs().max()<25.000001
 return d,weights,certs
if __name__=='__main__':
 out=[];W=[];C=[]
 for name in ['A','B','FM','FM_alt']:
  d,w,c=score(name);out.append(d);W.extend(w);C.extend(c)
 pd.concat(out,ignore_index=True).to_csv('out/monthly.csv',index=False)
 pd.DataFrame(W).to_csv('out/weights.csv',index=False)
 pd.DataFrame(C).to_csv('out/certificates.csv',index=False)
