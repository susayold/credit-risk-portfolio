import numpy as np
from scipy.special import softmax

def spend(D,z,B,d,kind,H=None):
 # z is the directional residual. Access only revealed values.
 T=len(D);a=np.zeros(T);room=np.zeros(T);charge=np.zeros(T)
 theta=.5;grad=np.zeros(T);gaps=np.zeros(T);lr=1/np.sqrt(T)
 for t in range(T):
  j=t-d
  if j>=0:
   g=abs(a[j]-z[j])-abs(z[j])
   charge[j]=g if kind in ('net_gate','cp_native') else max(0,g)
   if kind in ('ogd','cp_plus','cp_native'):
    grad[j]=np.sign(raw[j]-z[j])*((frac[j]*D[j]/(25*B)) if kind.startswith('cp') else float(D[j]>0))
    theta=np.clip(theta-lr*grad[j],0,1)
   if kind=='ew':gaps[j]=(abs(D[j]-z[j])-abs(z[j]))/(25*B)
  if t==0:raw=np.zeros(T);frac=np.ones(T)
  if kind=='split':
   cash=B*(1+t//d)-charge[t%d:t:d].sum()
  elif kind=='cp_native':
   # 13 interleaved copies below when called by native(). d=1 within copy.
   cash=B*(t+1)+B/10000*np.abs(z[:t]).sum()-charge[:t].sum()
  else:cash=B*(t+1)-charge[:t].sum()
  if H is not None:
   # Recompute capped ledger using currently known charges.
   c=0.
   for cost in charge[:t]:c=min(H,c+B-cost)
   assert c>=-1e-7
   cash=min(c+B,cash)
  assert cash>=-1e-6
  room[t]=max(0,cash)
  u=D[t]
  if kind=='zero':u=0.
  if kind=='cap':u=min(B,u)
  if kind=='half':u*=.5
  if kind in ('gate','net_gate') and u>room[t]:u=0.
  if kind in ('ogd','cp_plus','cp_native'):u*=theta
  if kind=='ew':u*=softmax([0,-lr*gaps.sum()])[1]
  raw[t]=u
  a[t]=min(u,room[t])
  if kind.startswith('cp') and u>0:frac[t]=a[t]/u
  charge[t]=a[t]
 return a

def native(D,z,B,d):
 x=np.zeros(len(D))
 for j in range(d):
  x[j::d]=spend(D[j::d],z[j::d],B,1,'cp_native')
 return x

def check(a,z,B,d,H=None):
 # Costs known at prefix n: paid final positive harm for t<=n-d; worst case otherwise.
 h=(abs(a-z)-abs(z)).clip(min=0)
 for n in range(1,len(z)+1):
  j=max(0,n-d)
  u=np.r_[h[:j],a[j:n]]
  assert u.sum()<=B*n+1e-6
  if H is not None:
   c=0.
   for v in u:
    c=min(H,c+B-v)
    assert c>=-1e-6

def mix(A,z,B,d,H,scale=True):
 # K safe advisers, actions at most B+H, all in one direction.
 T,K=A.shape;R=B+H
 C=1/8+(d-1)/4+H/(4*B)
 eta=np.sqrt(np.log(K)/(T*C));rho=1/(1+H*eta/(4*B)) if scale else 1.
 w=np.empty_like(A);loss=abs(A-z[:,None]);scores=np.zeros(K)
 for t in range(T):
  if t>=d:scores+=(loss[t-d]-loss[t-d].min())/R
  w[t]=softmax(-eta*scores)
 tv=abs(np.diff(w,axis=0)).sum(1)/2
 assert (tv<=eta/4+1e-9).all()
 u=(w*A).sum(1);a=rho*u
 reg=abs(a-z).sum()-loss.sum(0).min()
 r=(loss.max(1)-loss.min(1))/R
 variation=sum(r[i]*r[max(0,i-d+1):i].sum() for i in range(T))
 cert=R*(np.log(K)/eta+eta*np.dot(r,r)/8+eta*variation/4)+(1-rho)*u.sum()
 worst=2*R*np.sqrt(T*C*np.log(K))
 assert reg<=cert+1e-6 and cert<=worst+1e-6
 if scale:check(a,z,B,d)
 return a,dict(eta=eta,rho=rho,regret=reg,data_bound=cert,bound=worst,tv=tv.sum(),tv_max=tv.max(initial=0),best=np.argmin(loss.sum(0)),best_mae=loss.mean(0).min()),w

def policies(b,p,y,B,d=13):
 D=abs(p-b);s=np.where(p>=b,1.,-1.);z=(y-b)*s
 H=12*B;D0=np.minimum(D,25*B)
 a={'Any':D}
 for k in ['zero','cap','greedy','split','gate','net_gate','ogd','ew','cp_plus']:
  a[k]=spend(D0 if k in ('ew','ogd','cp_plus') else D,z,B,d,k)
 a['cp_native']=native(D0,z,B,d)
 for k in ['greedy','gate','split']:a['clip25_'+k]=spend(D0,z,B,d,k)
 names=['zero','cap','greedy','gate','split','half','ogd']
 A=np.array([spend(D0,z,B,d,k,H) for k in names]).T
 for i,k in enumerate(names):
  check(A[:,i],z,B,d,H);a['H_'+k]=A[:,i]
 a['uniform']=A.mean(1)
 a['certified'],c,w=mix(A,z,B,d,H)
 a['unscaled']=a['certified']/c['rho']
 c['best_policy']=names[c['best']]
 for k,u in a.items():
  assert np.min(u)>=-1e-7 and (u<=D+1e-7).all()
  if k not in ['cp_native','net_gate','Any','unscaled']:check(u,z,B,d)
  if k in ['cp_native','net_gate']:
   assert (((abs(u-z)-abs(z)).cumsum())<=B*np.arange(1,len(u)+1)+(B/10000*abs(z).cumsum() if k=='cp_native' else 0)+1e-6).all()
 return {k:b+s*u for k,u in a.items()},c,w,names
