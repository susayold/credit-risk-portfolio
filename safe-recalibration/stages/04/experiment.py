"""Monthly delayed-feedback forecast experiment. Never send target outcomes to make()."""
from pathlib import Path
import numpy as np,pandas as pd,sys
from model import forecast,T,B
clip=lambda p:np.clip(p,1e-8,1-1e-8)
def expand(x):
 return np.repeat(x[:,None],4,axis=1)

def markov(flow,c,calendar=24,start=0):
 # flow[entry month, age-1, score band, from state, to state].
 # Work backwards from the boundary P(hit after age 12 | still open)=0.
 v=np.zeros((B,4))
 for j in range(12,start,-1):
  # Aligned variant: only entrants already at least twelve months old.
  end=c-j if calendar else c-12
  r=flow[end-(calendar or 24)+1:end+1,j-1].sum(0)
  # pool across bands at each age. No rows anywhere => back off to same state
  # aggregated over observable ages of the training cohorts.
  pool=r.sum(0)
  if (pool.sum(1)==0).any():
   back=flow[c-35:c-11].sum((0,1,2))
   pool=np.where(pool.sum(1)[:,None]>0,pool,back)
  assert np.all(pool.sum(1)>0)
  prob=(r+20*pool/pool.sum(1,keepdims=True))/(r.sum(2,keepdims=True)+20)
  v=prob[:,:,4]+np.einsum('bij,bj->bi',prob[:,:,:4],v)
 return clip(v)

def choose(ctx,hist,c):
 # Features from forecasts only. C is mean squared update. G is mean
 # update times residual to the base. Improvement(a)=2aG-a^2 C.
 if len(hist):
  assert hist[-1][0]+12<=c
  h=np.asarray(hist);w0=2.**(-(c-12-h[:,0])/60)
  diff=(h[:,1:5]-ctx)/[1.,1.,.10,.5]
  weights=w0*np.exp(-.5*(diff**2).sum(1))
  def fit(w):return np.clip((6+w@h[:,5])/(12+w@h[:,6]),0,1)
  local,global_w=fit(weights),fit(w0)
 else:
  weights=[];local=global_w=.5
 cap=(1-ctx[2])*np.sqrt(ctx[3])
 quant=lambda a:np.floor(4*a+.5)/4
 return quant(min(local,cap)),quant(local),quant(min(global_w,cap)),cap,local,np.sum(weights)

def make(t,lag,d,hist):
 c=t-lag
 std=(d['E'],d['N'],d['Y'])
 # phase 1 forecast reads only the total exposures per band at t.
 p,old,size,sl,_=forecast(t,std,3,lag)
 binary=forecast(t,(d['A'],d['U'],d['V']),3,lag)[0][2]
 oldsize=d['E'][sl].sum((0,2))
 tv=.5*np.abs(oldsize/oldsize.sum()-size/size.sum()).sum()
 shifts=[]
 for r in range(3):
  # Keep the *same* calibration window for all three source cohorts.
  other=d['E'].copy();other[sl]=d['E'][sl.start+r]
  alt=forecast(t,(other,std[1],std[2]),3,lag)[0]
  shifts.append((alt[2]-alt[1])@size/size.sum())
 agree=abs(sum(shifts))/max(1e-15,sum(abs(x) for x in shifts))
 shift=(p[2]-p[1])@size/size.sum()
 ctx=[np.sign(shift),np.log1p(abs(shift)*1e4/5),tv,min(1.,agree)]
 w,no_cap,global_w,cap,local,mass=choose(ctx,hist,c)
 pr={f'M{i+1}':expand(q) for i,q in enumerate(p)}
 pr['Any']=expand(binary)
 for name,a in [('Q25',.25),('Half',.5),('Q75',.75),('M4',w),('NoCap',no_cap),('Global',global_w)]:
  pr[name]=expand(p[1]+a*(p[2]-p[1]))
 pr['M5']=markov(d['flow'],c)
 pr['Short']=markov(d['flow'],c,6)
 q=markov(d['flow'],c,0,3)
 o=d['E'][sl].sum(0)[:,:-1]
 num=o[:,-2].sum()+(o[:,:4]*q).sum()
 pr['Aligned']=expand(clip(p[0]*num/(o.sum(1)@p[0])))
 info=dict(t=t,cutoff=c,last_label=c-12,used=len(hist),w=w,local=local,cap=cap,TV=tv,agree=agree,mass=mass,shift_bp=shift*1e4,old2=old[1],old3=old[2])
 return pr,info,ctx,sl

def run(name,lag=0,audit=True):
 d=dict(np.load('data/'+name+'.npz'))
 # compact censoring invariant: all information after the cutoff erased in 'audit'.
 rows=[];history=[];pending={};preds=[]
 for t in range(48+lag,T):
  c=t-lag
  if c-12 in pending:history.append(pending.pop(c-12))
  pr,info,ctx,sl=make(t,lag,d,history)
  if audit:
   z={k:v.copy() for k,v in d.items()}
   for key in ['N','Y','U','V','n0','y0']:z[key][c-11:]=np.nan
   for key in ['A','E']:
    z[key][c-2:]=np.nan
    z[key][t]=0;z[key][t,:,0]=d['e0'][t].sum(1)
   for j in range(12):z['flow'][c-j:,j]=np.nan
   alt,other,_,_=make(t,lag,z,history)
   for k in pr:np.testing.assert_allclose(alt[k],pr[k],atol=1e-13,rtol=0)
   np.testing.assert_allclose(info['w'],other['w'])
  # Scoring is isolated from decision generation. Queue feedback for t+12+lag.
  n=d['n0'][t];y=d['y0'][t];e=d['e0'][t];delta=pr['M3']-pr['M2']
  C=(n*delta**2).sum()/n.sum()
  G=((y-n*pr['M2'])*delta).sum()/n.sum()
  s=C+(.0005)**2
  pending[t]=[t,*ctx,np.clip(G/s,-2,2),C/s]
  base=dict(sample=name,lag=lag,month=str(pd.Period('2000-01',freq='M')+t),**info,
   old_actual=d['Y'][sl].sum()/d['N'][sl].sum(),rate=y.sum()/n.sum(),n=n.sum(),hits=y.sum(),C=C,G=G)
  for model,q in pr.items():
   assert ((q>0)&(q<1)).all()
   bs=(y*(1-q)**2+(n-y)*q**2).sum()/n.sum()
   if model=='M4':
    w=info['w'];np.testing.assert_allclose(bs,bs2-2*w*G+w*w*C,atol=1e-14)
   if model=='M2':bs2=bs
   rows.append(dict(**base,model=model,pd=(e*q).sum()/e.sum(),expected=(n*q).sum(),bs=bs,
    ll=-(y*np.log(q)+(n-y)*np.log1p(-q)).sum()/n.sum()))
  preds.append(np.stack(list(pr.values())))
 f=pd.DataFrame(rows)
 if name=='A' and not lag:
  ref=pd.read_csv('data/phase1.csv')
  for i in (1,2,3):
   test=f[f.model=='M'+str(i)]
   for k in ['pd','bs','rate','old_actual','old2','old3']:
    np.testing.assert_allclose(test[k],ref[k+str(i) if k in ('pd','bs') else k],atol=1e-12)
  print('M1-3 match phase 1 at all 243 times')
 print(name,lag,'cutoffs checked',len(preds),flush=True)
 np.savez_compressed(f'out/forecasts_{name}{lag}.npz',p=preds,model=list(pr))
 f.to_csv(f'out/month_{name}{lag}.csv',index=False)
if __name__=='__main__':
 Path('out').mkdir(exist_ok=True)
 for a in sys.argv[1:] or ['A','B']:
  for lag in [0,3]:run(a,lag)
