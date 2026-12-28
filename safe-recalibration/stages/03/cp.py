"""Independent implementation of Han & Yang algorithm 1 for the mortgage task.
No author code. Terminal D3 risk, paid-off accounts remain event-free on the binary horizon.
"""
import numpy as np,pandas as pd,sys
from scipy.special import expit
from scipy.stats import chi2
from scipy.optimize import minimize
from pathlib import Path
from threadpoolctl import threadpool_limits
threadpool_limits(1)
def logistic(x,y,b,penalty=0):
 reg=np.full(len(b),float(penalty));reg[0]=0
 for _ in range(45):
  z=x@b;p=expit(z);w=p*(1-p)
  g=x.T@(p-y)+reg*b
  if abs(g).max()<.0001:break
  H=x.T@(x*w[:,None])+np.diag(reg+1e-8)
  step=np.linalg.solve(H,g);step/=max(1,np.abs(step).max()/5)
  ll=loglik(z,y)-.5*reg@b**2
  for _ in range(20):
   v=b-step
   if loglik(x@v,y)-.5*reg@v**2>=ll-1e-9:break
   step*=.5
  b=v
 return b
def loglik(z,y):return z@y-np.logaddexp(0,z).sum()
def cal(z,y,den,surv):
 # Eq 3: D=F(a)-F(4), den=1-F(4), surv=1-F(a).
 # Drop y log(D) common to all competitors. Fully mature: den=1, surv=0.
 ld=np.log(np.maximum(1e-300,den));ls=np.log(np.maximum(1e-300,surv))
 center=float(z.mean());v=z-center
 def fun(w):
  h=z+w[0]+(w[1]*v if len(w)>1 else 0)
  a=h+ld;b=h+ls
  nll=np.logaddexp(0,a).sum()-y@h-(1-y)@np.logaddexp(0,b)
  r=expit(a)-y-(1-y)*expit(b)
  grad=[r.sum(),r@v][:len(w)]
  return nll,np.array(grad)
 b0=fun([0])[0]
 u=minimize(fun,[0.],jac=True,method='L-BFGS-B',bounds=[(-25,25)],options={'ftol':1e-13})
 v2=minimize(fun,[u.x[0],0.],jac=True,method='L-BFGS-B',bounds=[(-25,25),(-10,10)],options={'ftol':1e-13})
 if 2*(b0-v2.fun)<=chi2.ppf(.95,2):return 0,0.,1.
 if 2*(u.fun-v2.fun)<=chi2.ppf(.95,1):return 1,u.x[0],1.
 return 2,v2.x[0]-center*v2.x[1],1+v2.x[1]
def dist(x,cuts):
 h=np.bincount(np.searchsorted(cuts,x),minlength=10)+.5
 return h/h.sum()
def trends(idx,deploy):
 # Alert t sees t-2 after one publication month. Start monitoring at deployment.
 ref=plus=minus=0.;out={}
 for t in range(deploy,291):
  r=idx[t-2]-ref
  plus=max(0.,plus+r-1.5);minus=max(0.,minus-r-1.5)
  out[t]=max(plus,minus)>5
  if out[t]:ref=idx[t-4:t-1].mean();plus=minus=0.
 return out
def run(name,source,until=291):
 held=[]
 if name=='Prosper':
  from prosper import features
  X,m,tm,unknown=features(source);deploy=96;finish=158
 else:
  d=pd.read_parquet(source).sort_values('m',kind='stable')
  X=np.ascontiguousarray(np.column_stack([np.ones(len(d)),(d.fico.fillna(730)-730)/50,(d.ltv-75)/15,(d.dti.fillna(35)-35)/10,d.rate-6,
         np.log(d.upb/150000),(d.term-300)/120,d.age,d.s0==1,d.s0==2,d.fico.isna(),d.dti.isna()]))
  m=d.m.to_numpy();e=d.event.to_numpy();end=d.end.to_numpy();k=X.shape[1]
  tm=np.where(e==3,end,99);unknown=np.where(e==6,end,99)
  deploy=72;finish=291
 k=X.shape[1];first=np.searchsorted(m,np.arange(292))
 idx=pd.read_csv('data/msi.csv').msi.to_numpy();c1=trends(idx,deploy)
 b=np.r_[-5.,np.zeros(k-1)]
 ct=np.zeros(3);reset=np.full(3,deploy);previous=0.;anchor=-999;hot=-1;due=-1;log=[]
 for t in range(deploy,min(finish,until)):
  c=t-1;start=t-36;stop=t-12
  # cache scores of current model over the vintage range needed by this cycle
  tr=slice(first[start],first[stop]);last=slice(first[c],first[t])
  test=slice(first[t],first[t+1]);known=unknown[tr]>12
  x=X[tr][known];y=(tm[tr][known]<=12).astype(float)
  if t==deploy:
   b=logistic(x,y,b,1.)
   cuts=np.quantile(x@b,np.arange(.1,1,.1));reference=dist(x@b,cuts)
  z=x@b
  qcut=np.quantile(z,[.2,.4,.6,.8])
  hit=y.astype(bool)
  curve=np.bincount(np.searchsorted(qcut,z[hit])*13+tm[tr][known][hit],minlength=65).reshape(5,13).cumsum(1).astype(float)
  # pool an empty band; no smoothing otherwise
  curve[curve[:,-1]==0]=curve.sum(0)
  assert curve[:,-1].min()>0
  # empirical convention at zero-probability cells = limit of positive pseudocounts.
  if name.startswith('smooth'):curve+=.5*np.arange(13)
  F=curve/curve[:,12,None]
  mix=dist(X[last]@b,cuts);psi=(np.log(mix/reference)*(mix-reference)).sum()
  if first[c]==first[t]:psi=0.
  c2=psi>.25 or (psi>.10 and previous>.10);previous=psi
  if c1[t] or c2:hot=t+11;anchor=c
  ht=3 if t<=hot else 5
  sl=slice(first[c-12],first[c-4])
  age=c-m[sl];ok=(tm[sl]>=age)&(unknown[sl]>age)
  age=age[ok];event=tm[sl][ok]==age
  z0=(X[sl]@b)[ok];band=np.searchsorted(qcut,z0)
  fp=F[band,age-1];fa=F[band,age];center=z.mean()
  def inc(logits):
   # log(q) for hit or log(1-q) for survival; common emergence factor cancels.
   a=np.logaddexp(0,logits+np.log(np.maximum(1-fp,1e-300)))
   rem=np.logaddexp(0,logits+np.log(np.maximum(1-fa,1e-300)))
   return (np.where(event,logits,rem)-a).sum()
  raw=inc(z0)
  W=np.array([inc(z0+np.log(1.5)),inc(z0-np.log(1.5)),inc(center+.7*(z0-center))])-raw
  ct=np.maximum(0,ct+W);reset[ct==0]=t
  c3=ct.max()>ht;scheduled=t==due
  u3=False;u=0;w0=-1;ne=0;cur=ct.copy();insufficient=False
  if c3 or scheduled:
   cp=anchor if anchor>=t-24 else reset[np.argmax(ct)]-6
   w0=min(max(cp,t-24),t-12)
   while True:
    w=slice(first[w0],first[t]);a=c-m[w];full=a>=12
    keep=(unknown[w]>np.minimum(a,12)) & (full|((a>=5)&(tm[w]>4)))
    ev=(tm[w]<=np.minimum(a,12))
    ne=int((ev&keep).sum())
    if ne>=100 or w0==0:break
    w0-=1
   insufficient=ne<100
   if not insufficient:
    b_prior=b.copy()
    if y.sum()>=10*k:
     alt=logistic(x,y,b.copy(),1.)
     zz=np.column_stack((np.ones(len(z)),z))
     recal=logistic(zz,y,np.array([0.,1.]))
     ll3=loglik(x@alt,y)
     if 2*(ll3-loglik(z,y))>chi2.ppf(.95,k) and 2*(ll3-loglik(zz@recal,y))>chi2.ppf(.95,k-2):
      b=alt;u3=True
    # F and risk bands frozen at start of cycle (before testing U3).
    u0=(X[w]@b)[keep];ag=a[keep];im=ag<12
    bn=np.searchsorted(qcut,u0)
    if u3:bn=np.searchsorted(qcut,(X[w]@b_prior)[keep])
    den=np.ones(len(ag));surv=np.zeros(len(ag))
    den[im]=1-F[bn[im],4];surv[im]=1-F[bn[im],ag[im]]
    u,inter,slope=cal(u0,ev[keep].astype(float),den,surv)
    b=b*slope;b[0]+=inter
    if u3 or u:
     ct[:]=0;reset[:]=t;previous=0;due=t+6
     ref_z=X[last]@b if first[t]>first[c] else x@b;cuts=np.quantile(ref_z,np.arange(.1,1,.1));reference=dist(ref_z,cuts)
  # Always score next vintage after the decision. No selective training by approvals.
  p=expit(X[test]@b);valid=unknown[test]>12;yt=(tm[test][valid]<=12).astype(float)
  ph=p[valid];rate=yt.mean() if len(yt) else np.nan
  if name=='Prosper' and len(yt):held.append(np.column_stack((yt,ph)))
  log.append(dict(t=t,sample=name,c1=int(c1[t]),c2=int(c2),psi=psi,c3=int(c3),h=ht,scheduled=int(scheduled),U3=int(u3),U12=u,window_start=w0,evidence_events=ne,insufficient=int(insufficient),up=cur[0],down=cur[1],flat=cur[2],n=len(yt),hits=int(yt.sum()),rate=rate,pd=p.mean() if len(p) else np.nan,bs=np.mean((ph-yt)**2) if len(yt) else np.nan,cost=np.mean(np.where(ph<1/6,5*yt,1-yt)) if len(yt) else np.nan,accepted=(ph<1/6).sum()))
  if t%20==0:print(name,t,flush=True)
 if name=='Prosper':
  from prosper import metrics
  metrics(held)
 f=pd.DataFrame(log);f.to_csv('out/cp_'+name+'.csv',index=False)
 print(name,f[['c1','c2','c3','scheduled','U3','insufficient']].sum(),f.U12.value_counts())
if __name__=='__main__':run(sys.argv[1],sys.argv[2])
