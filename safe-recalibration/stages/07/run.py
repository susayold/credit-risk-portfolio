"""GD7. Units inside solve are beta. Offline simulator. Action at t reads labels only through t-d."""
import numpy as np,pandas as pd
from gd5 import policies, check
from pathlib import Path
out=Path('results'); out.mkdir(exist_ok=True)
def harm(a,z):return np.maximum(a-2*np.maximum(z,0.),0.)
def opt(x,c,y,lam,A):
 def ev(v):
  f=(x+lam*v*c)/A
  w=np.exp(f-f.max());w/=w.sum()
  return w,lam*(y+c@w)-A*v
 w,g=ev(1.)
 if g>=0:return w,1.
 w,g=ev(0.)
 if g<=0:return w,0.
 lo=0.;hi=1.
 for i in range(48):
  mid=(lo+hi)/2;w,g=ev(mid)
  if g>0:lo=mid
  else:hi=mid
 return w,mid

def solve(E,z,h,d,m,mode='adaptive',verify=False):
 T,K=E.shape
 assert E.min()>=-1e-8 and E.max()<=m+1e-8 and d>=1 and m>=1
 d=min(d,T)
 lam=4*m;A=max(2*lam*h,np.sqrt(d*T));L=max(1,int(np.ceil(4*h)))
 B=m*d+L+A/lam
 a=np.zeros(T);u=np.zeros(T);r=0;paid=0.;c=np.zeros(K);x=np.zeros(K)
 slots=[];triggers=[];ends=[];V=[];frozen=[];diff=[]
 for i in range(T):
  j=i-d
  if j>=0:
   x+=abs(z[j])-abs(E[j]-z[j])
   c=np.minimum(h,c+1-harm(E[j],z[j]))
   assert c.min()>-1e-7
   paid+=harm(a[j],z[j])
  k=max(0,j+1)
  cash=i+1-paid-a[k:i].sum()
  assert cash>=1-1e-7
  w,v=opt(x,c,B+paid-k,lam,A)
  if mode=='flat':w=np.ones(K)/K
  V.append(v);diff.append(abs(w-1/K).sum()/2)
  u[i]=w@E[i]
  if mode=='clip':a[i]=min(cash,u[i])
  else:
   if r==0 and u[i]>cash+1e-10:
    r=L;triggers.append(i);gap=np.zeros(K);used=0.
   if r:
    frozen.append(i);a[i]=min(u[i],.5);r-=1
    if mode=='early':
     gap+=abs(E[i]-a[i]);used+=a[i]
     if gap.max()+lam*(used+h-(i+1-triggers[-1]))<=0:r=0
    if not r:ends.append(i+1)
   else:a[i]=min(cash,u[i])
  slots.append(cash)
  assert a[i]<=cash+1e-7
 check(a,z,1,d)
 G=m*(1+2*lam)
 bound=lam*B+A*np.log(K)+2*G*G*d*T/A+m*min(L-1,T)
 reg=abs(a-z).sum()-abs(E-z[:,None]).sum(0).min()
 info=dict(reg=reg,bound=bound,triggers=len(triggers),recovery=len(frozen),cuts=int((u-a>1e-8).sum()),dual=np.mean(V),dev=np.mean(diff))
 if mode in ('adaptive','early'):
  assert reg<=bound+1e-6
  if verify:
   cc=np.zeros(K);xx=np.zeros(K);y=B;reward=0.;vals=[]
   for i in range(T+1):
    w,v=opt(xx,cc,y,lam,A)
    vals.append(w@xx-reward+lam*v*(y+w@cc)-A*((w@np.log(np.maximum(w,1e-300)*K))+v*v/2))
    if i<T:
     xx+=abs(z[i])-abs(E[i]-z[i]);reward+=abs(z[i])-abs(a[i]-z[i])
     cc=np.minimum(h,cc+1-harm(E[i],z[i]));y+=harm(a[i],z[i])-1
     assert cc.min()>-1e-6
   mask=np.ones(T,bool);rises=[]
   for j,i in enumerate(triggers):
    end=ends[j] if j<len(ends) else T
    mask[i:end]=False
    if j<len(ends):
     jumps=vals[end]-vals[i]
     assert jumps<=1e-6,(jumps,L)
     rises.append(jumps)
   inc=np.diff(vals)[mask]
   assert inc.max(initial=0)<=2*d*G**2/A+1e-6
   info.update(full=len(rises),max_jump=max(rises,default=np.nan),max_inc=inc.max(initial=0))
 return a,info,pd.DataFrame(dict(u=u,a=a,available=slots,dual=V,weight_tv_uniform=diff,trigger=np.isin(np.arange(T),triggers),in_block=np.isin(np.arange(T),frozen)))

def clip(u,z,d):
 a=np.zeros_like(u)
 for t,x in enumerate(u):
  j=max(0,t+1-d)
  a[t]=min(x,1+t-harm(a[:j],z[:j]).sum()-a[j:t].sum())
 return a
def summary(a,z,d):
 check(a,z,1,d)
 h=harm(a,z);e=abs(a-z);k=np.arange(1,len(z)+1);j=(k-d).clip(0)
 reserve=np.r_[0,h.cumsum()][j]+a.cumsum()-np.r_[0,a.cumsum()][j]
 assert (reserve<=k+1e-6).all()
 return dict(mae=e.mean(),down=h.mean(),peak=h.max(),prefix=(reserve/k).max())
def empirical():
 data=pd.concat([pd.read_csv('gd5_predictions.csv'),pd.read_csv('gd3_ab.csv')],ignore_index=True)
 rows=[];logs=[];cross=[];d=13
 for name,g in data.groupby('sample'):
  b=g.M2.values;y=g.truth.values;p=g.Any.values;T=len(g)
  for B in [1,5,10,25]:
   pred,_,_,names=policies(b,p,y,B);z=(y-b)*np.where(p>=b,1.,-1.)/B
   E=np.asarray([abs(pred['H_'+k]-b)/B for k in names]).T
   methods={k:abs(pred[k]-b)/B for k in ['uniform','certified','cap','greedy']}
   methods['hedge_clip']=clip(abs(pred['unscaled']-b)/B,z,d)
   info={}
   for mode in ['adaptive','flat','clip']:
    a,i,tr=solve(E,z,12,d,13,mode,verify=True)
    methods[mode]=a;info[mode]=i
    if mode in ('adaptive','early'):logs.append(tr.assign(sample=name,beta=B,month=g.month.values))
   for mode,a in methods.items():
    summ=summary(a,z,d)
    for k in ('mae','peak','down'):summ[k]*=B
    rows.append(dict(sample=name,beta=B,T=T,method=mode,**summ,**info.get(mode,{})))
    if name=='Bondora' and B==1 and mode!='adaptive':
     rng=np.random.default_rng(706);l=12
     ids=(rng.integers(0,T,(10000,(T+l-1)//l,1))+np.arange(l))%T
     ids=ids.reshape(10000,-1)[:,:T]
     for k,loss in [('mae',lambda a:abs(a-z)),('down',lambda a:harm(a,z))]:
      gap=loss(methods['adaptive'])-loss(a)
      lo,hi=np.quantile(gap[ids].mean(1),[.025,.975])
      cross.append(dict(rival=mode,metric=k,delta=gap.mean(),lo=lo,hi=hi))
 table=pd.DataFrame(rows)
 table.to_csv(out/'metrics.csv',index=False);pd.concat(logs).to_csv(out/'actions.csv',index=False)
 pd.DataFrame(cross).to_csv(out/'bootstrap.csv',index=False)
 wins=[]
 for group,sub in [('main',table[~table['sample'].isin(['A','B'])]),('extra',table[table['sample'].isin(['A','B'])])]:
  t=sub.set_index(['sample','beta','method'])[['mae','down','peak']]
  for k in methods:
   if k=='adaptive':continue
   diff=t.xs('adaptive',level=2)-t.xs(k,level=2)
   wins.append(dict(group=group,rival=k,n=len(diff),**(diff<-1e-8).sum().to_dict(),both=(diff[['mae','down']]<-1e-8).all(axis=1).sum(),dominated=(diff[['mae','down']]>1e-8).all(axis=1).sum(),same=(diff.abs()<1e-8).all(axis=1).sum()))
 print(pd.DataFrame(wins));pd.DataFrame(wins).to_csv(out/'wins.csv',index=False)
 print(table.query('method=="adaptive"')[['sample','beta','triggers','cuts','dev']])
if __name__=='__main__':empirical()
