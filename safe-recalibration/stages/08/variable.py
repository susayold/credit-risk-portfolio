"""All amounts in beta. Forecast at i observes only labels j<i with j+d[j]<=i."""
import numpy as np
import pandas as pd
from pathlib import Path
names=['zero','cap','greedy','gate','split','half','ogd']
def harm(a,z):return np.maximum(a-2*np.maximum(z,0),0)
def balance(q,h):
 x=np.cumsum(1-q,axis=0)
 return x-np.maximum(np.maximum.accumulate(x,axis=0)-h,0)
def opt(x,c,y,lam,A):
 def ev(v):
  f=(x+lam*v*c)/A
  w=np.exp(f-f.max());w/=w.sum()
  return w,lam*(y+c@w)-A*v
 w,g=ev(1.)
 if g>=0:return w,1.
 w,g=ev(0.)
 if g<=0:return w,0.
 lo,hi=0.,1.
 for _ in range(50):
  mid=(lo+hi)/2;w,g=ev(mid)
  if g>0:lo=mid
  else:hi=mid
 return w,mid
def experts(D,z,d,h):
 T=len(d);E=np.zeros((T,7));idx=np.arange(T);theta=.5
 for t in idx:
  ok=(idx+d<=t)[:t];q=E[:t].copy()
  q[ok]=harm(q[ok],z[:t][ok,None])
  room=1+(balance(q,h)[-1] if t else np.zeros(7))
  same=idx[:t]%13==t%13
  lane=same.sum()+1-q[same,4].sum()
  for j in np.where(idx+d==t)[0]:
   theta=np.clip(theta-np.sign(E[j,6]-z[j])*(D[j]>0)/np.sqrt(T),0,1)
  u=D[t];w=[0,min(1,u),u,u if u<=room[3] else 0,min(lane,u),.5*u,theta*u]
  E[t]=np.maximum(0,np.minimum(room,w))
 return E
def simulate(E,z,d,h=12,m=13,mode='early',verify=False):
 T,K=E.shape;idx=np.arange(T);L=max(1,int(np.ceil(4*h)));lam=4*m
 assert E.min()>=-1e-8 and E.max()<=m+1e-8 and min(d)>=1
 a=np.zeros(T);S=0;mx=0;left=0;starts=[];ends=[];trace=[]
 for t in idx:
  ok=(idx+d<=t)[:t];miss=t-ok.sum();S+=miss;mx=max(mx,miss)
  A=max(2*lam*h,np.sqrt(t+1+S));B=m*(1+mx)+L+A/lam
  Z=z[:t][ok];ee=E[:t][ok]
  he=np.zeros_like(E[:t]);he[ok]=harm(ee,Z[:,None])
  X=(abs(Z[:,None])-abs(ee-Z[:,None])).sum(0)
  P=harm(a[:t][ok],Z).sum()
  c=balance(he,h)[-1] if t else np.zeros(K)
  w,v=opt(X,c,B+P-t,lam,A)
  room=1+t-P-a[:t][~ok].sum();u=w@E[t]
  assert room>=1-1e-7
  if mode=='clip':a[t]=min(u,room)
  else:
   if not left and u>room+1e-10:
    left=L;starts.append(t);gap=np.zeros(K);used=0.
   a[t]=min(u,.5) if left else min(u,room)
   if left:
    left-=1;gap+=abs(E[t]-a[t]);used+=a[t]
    if mode=='early' and gap.max()+lam*(used+h-(t+1-starts[-1]))<=0:left=0
    if left==0:ends.append(t+1)
  trace.append((miss,A,B,v,room,u,a[t],t in starts))
 assert S==np.minimum(d-1,T-1-idx).sum() and mx*(mx+1)<=2*S
 G=m*(1+2*lam);J=m*(1+3*lam)
 bound=lam*B+A*np.log(K)+4*G*J*np.sqrt(T+S)+m*(L-1)
 reg=abs(a-z).sum()-abs(E-z[:,None]).sum(0).min()
 info=dict(S=S,bmax=mx,reg=reg,bound=bound,triggers=len(starts),complete=len(ends),cuts=int((a+1e-8<np.array(trace)[:,5]).sum()))
 if mode!='clip':
  assert reg<=bound+1e-6
  if verify:
   x=np.zeros(K);c=np.zeros(K);P=U=0.;jumps=[];pot=[]
   for t in range(T+1):
    miss,A,B=trace[min(t,T-1)][:3]
    w,v=opt(x,c,B+P-t,lam,A)
    val=w@x-U+lam*v*(B+P-t+w@c)-A*((w@np.log((w*K).clip(1e-300)))+v*v/2)-lam*B
    pot.append(val)
    if t<T:
     x+=abs(z[t])-abs(E[t]-z[t]);U+=abs(z[t])-abs(a[t]-z[t])
     c=np.minimum(h,c+1-harm(E[t],z[t]));P+=harm(a[t],z[t])
     assert c.min()>-1e-7
   norm=np.ones(T,bool)
   for j,s in enumerate(starts):
    end=ends[j] if j<len(ends) else T
    norm[s:end]=False
    if j<len(ends):
     jumps.append(pot[end]-pot[s])
     assert jumps[-1]<=1e-6
   for t in idx[norm]:
    miss,A=trace[t][:2]
    assert pot[t+1]-pot[t]<=2*G*J*(1+miss)/A+1e-6
   info['max_jump']=max(jumps,default=np.nan)
 return a,info,pd.DataFrame(trace,columns=['missing','A','B','price','room','u','step','start'])
def check(a,z,d,h=None):
 idx=np.arange(len(d));worst=0
 for t in idx:
  ok=(idx+d<=t)[:t+1];q=a[:t+1].copy();q[ok]=harm(q[ok],z[:t+1][ok])
  worst=max(worst,q.sum()/(t+1))
  if h is not None:assert balance(q,h).min()>-1e-6
 assert worst<=1+1e-7
 return worst
def prepare(name):
 df=pd.read_csv('data/'+name+'.csv')
 return df.n.values.reshape(-1,4),df.hits.values.reshape(-1,4),df.month.unique()
def forecasts(n,k,d,start):
 idx=np.arange(len(n));values=[]
 for t in range(start,len(n)):
  j=idx[idx+d<=t]
  assert len(j)>0 and max(j)<t
  row=[]
  for width in [24,6]:
   sub=j[-width:]
   p=(k[sub].sum(0)+.5)/(n[sub].sum(0)+1.)
   row.append(10000*p@n[t]/n[t].sum())
  values.append(row+[10000*k[t].sum()/n[t].sum()])
 return np.array(values).T
def schedules(name,N):
 idx=np.arange(N)
 if name=='LC':return {'slow':43+idx%6}
 return {'variable':13+idx%6,'fixed13':idx*0+13,'spikes':13+12*(idx%12==11),'fixed18':idx*0+18}
