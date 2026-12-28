import pandas as pd,numpy as np
from mathcheck import step,EPS
from sklearn.metrics import roc_auc_score,average_precision_score
from functools import lru_cache
LAM=[0,.25,.5,1,2,5,10]
BUDGETS=[0,.25,.5,1,2,5]
@lru_cache(None)
def blk(n,L):
 g=np.random.default_rng(121+L)
 i=(g.integers(n,size=(10000,(n+L-1)//L))[:,:,None]+np.arange(L)).reshape(10000,-1)[:,:n]%n
 counts=np.zeros((10000,n))
 np.add.at(counts,(np.arange(10000)[:,None],i),1.)
 return counts/n
def interval(x):
 x=np.asarray(x)
 r={'estimate':x.mean()}
 for L in [12,18,24]:
  r['lo'+str(L)],r['hi'+str(L)]=np.quantile(blk(len(x),L)@x,[.025,.975])
 return r
def features(d):
 drift=(d.M2-d.M2.shift(12)).fillna(0)
 return np.column_stack([np.sign(d.M3-d.M2),np.log1p(abs(d.M3-d.M2)),np.log1p(d.M2),d.TV/.1,np.sign(drift)*np.log1p(abs(drift)/10)])
def decide(hist,X,x,D,Ds):
 w=np.exp(-.5*((X-x)**2).sum(1));w=.9*w/max(w.sum(),1.e-100)+.1/len(w);w/=w.sum()
 # Compare historical forward margins with today's proposal sizes; no current label.
 bad=hist.z.to_numpy()<D/2
 rev=bad&(hist.zs.to_numpy()>Ds/2)
 return dict(ph=w@bad,pr=w@rev,pw=w@(hist.z.to_numpy()<=0),sev=w@(np.maximum(0,D-2*hist.z.to_numpy().clip(min=0))>10),
   **{'L'+str(k):step(hist.z.to_numpy(),w,D,k) for k in LAM})
def fit(d,train,rolling):
 ft=features(train);x=features(d)
 a=[]
 for i in range(len(d)):
  if rolling:
   n=i-12
   if n<36:continue
   h=d.iloc[:n];xt=x[:n]
   assert h.t.iloc[-1]+13==d.t.iloc[i]
  else:
   if d.month.iloc[i]<'2016-01':continue
   h=train;xt=ft
   assert pd.Period(h.month.iloc[-1])+13<=pd.Period(d.month.iloc[i])
  D=abs(d.M3.iloc[i]-d.M2.iloc[i]);Ds=abs(d.old3.iloc[i]-d.old2.iloc[i])
  pred=decide(h,xt,x[i],D,Ds)
  prev=dict(h0=(h.new_harm>EPS).mean(),r0=h.reversal.mean(),w0=h.wrong.mean(),s0=(h.new_harm>10).mean())
  a.append(dict(row=i,through=h.month.iloc[-1],month=d.month.iloc[i],n_train=len(h),**prev,**pred))
 return pd.DataFrame(a)
def evalwarn(g,r):
 y=g.iloc[r.row].reset_index(drop=True)
 out=[]
 for k,truth,prob,ref in [('harm',y.new_harm>EPS,r.ph,r.h0),('reversal',y.reversal,r.pr,r.r0),('wrong',y.wrong,r.pw,r.w0),('over10',y.new_harm>10,r.sev,r.s0)]:
  b=(truth-prob)**2;z=(truth-ref)**2
  out.append(dict(event=k,events=truth.sum(),months=len(y),auc=roc_auc_score(truth,prob) if len(set(truth))>1 else None,AP=average_precision_score(truth,prob) if truth.sum() else None,
                  brier=b.mean(),benchmark=z.mean(),**interval(z-b)))
 return out
def stats(base,truth,p):
 e=np.abs(p-truth);g=e-abs(base-truth);h=np.maximum(g,0.);n=len(e)
 return dict(mae=e.mean(),risk=h.mean(),gain=np.maximum(-g,0).mean(),bad=(g>EPS).sum(),freq=(g>EPS).mean(),p90=np.quantile(h,.9),tail5=np.sort(h)[-int(np.ceil(.05*n)):].mean(),peak=h.max(),over10=(h>10).sum(),J=e.mean()+h.mean())
def basepaths(g):
 return {k:g[k].to_numpy() for k in ['M1','M2','M3','M4','M5','M6','CP','Any','Aligned','DirectStatus'] if k in g and g[k].notna().all()}
def path(g,spec):
 m,kind,k=spec
 b=g.M2.to_numpy();d=g[m].to_numpy()-b
 return b+(k*d if kind=='shrink' else np.clip(d,-k,k))
def knots(g,m,kind):
 b=g.M2.to_numpy();d=g[m].to_numpy()-b
 D=np.abs(d);z=np.sign(d)*(g.rate.to_numpy()-b)
 if kind=='shrink':
  s=z/np.maximum(D,1e-12);xs=np.unique(np.clip(np.r_[0.,s,s*2,1.],0,1))
 else:xs=np.unique(np.r_[0.,D,np.maximum(0,np.minimum(z,D)),np.maximum(0,np.minimum(2*z,D))])
 return xs
def curve(g,m,kind,extra=()):
 K=np.unique(np.r_[knots(g,m,kind),np.asarray(extra)])
 base=g.M2.to_numpy();truth=g.rate.to_numpy()
 return pd.DataFrame([dict(rule=m,kind=kind,k=k,**stats(base,truth,path(g,(m,kind,k)))) for k in K])
def optimal(g,policies=('M3','Any'),only=None):
 # Piecewise-affine exact feasible minimum over one fixed shrink or one fixed cap.
 hull=[]
 for m in policies:
  for kind in (['shrink','cap'] if only is None else [only]):
   f=curve(g,m,kind)
   pts=[]
   for B in BUDGETS:
    # both mean downside paths nondecreasing
    assert (np.diff(f.risk)>=-1e-8).all()
    j=np.searchsorted(f.risk.values,B,side='right')
    if 0<j<len(f):
     u,v=f.iloc[j-1],f.iloc[j]
     pts.append(u.k+(v.k-u.k)*(B-u.risk)/(v.risk-u.risk))
   hull.append(curve(g,m,kind,pts))
 d=pd.concat(hull,ignore_index=True)
 return [dict(budget=B,**d[d.risk<=B+1e-8].sort_values(['mae','risk','k','rule']).iloc[0].to_dict()) for B in BUDGETS]
def pareto(df):
 # lowest observed MAE for each nondominated measured downside
 arr=df.sort_values(['risk','mae']).drop_duplicates('risk')
 return arr[arr.mae<arr.mae.cummin().shift(fill_value=np.inf)-1e-10]
