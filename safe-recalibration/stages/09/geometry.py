"""Schedule-only offline geometry. Time indexing starts at zero. d=1 means no missing old feedback."""
import numpy as np

def intervals(d):
 d=np.asarray(d,int);n=len(d);j=np.arange(n)
 assert np.all(d>=1)
 return ((j[None,:]>=j[:,None]) & (j[None,:]<(j+d)[:,None])).astype(float)
def geometry(d):
 M=intervals(d);T=len(d)
 p=np.ones(T)/T
 # multiplicative refinement for the KKT conditions of the concave objective
 for _ in range(12000):
  mu=np.sqrt(M@p);grad=M.T@(1/mu)
  if grad.max()<=mu.sum()*(1+2e-7):break
  p*=grad/mu.sum();p/=p.sum()
 mu=np.sqrt(M@p);L=mu.sum();U=(M.T@(1/mu)).max()
 length=(1-1e-11)/(mu*U)
 # Give each interval a disjoint set of colours of total length length[i].
 # A split creates at most one new colour per row.
 atoms=[(1.,-1,())]
 for i,a in enumerate(length):
  free=[];remain=a
  for width,end,members in atoms:
   if end<=i and remain>0:
    use=min(width,remain);remain-=use
    free.append((use,i+d[i],members+(i,)))
    if use<width:free.append((width-use,end,members))
   else:free.append((width,end,members))
  assert remain<1e-8
  atoms=free
 W=np.zeros((len(atoms),T))
 for r,(width,_,members) in enumerate(atoms):
  if members:
   idx=np.asarray(members,int)
   assert (idx[:-1]+d[idx[:-1]]<=idx[1:]).all()
   W[r,idx]=width/length[idx]
 assert abs(W.sum(0)-1).max()<1e-7
 W/=W.sum(0)
 cost=np.linalg.norm(W,axis=1).sum()
 assert L<=cost+1e-7 and cost<=U+1e-6
 return W,dict(gamma_lo=L,gamma_hi=cost,relative_gap=cost/L-1,kkt_hi=U,atoms=len(W))
def timeout(d,enabled=True):
 n=len(d);arrival=np.arange(n)+d
 dropped=np.zeros(n,bool);expiry=np.full(n,n);W=0;rows=[]
 for i in range(n):
  pending=(np.arange(i)<i)&(arrival[:i]>i)
  old=np.where(pending & ~dropped[:i])[0]
  W+=1+len(old)
  if enabled:
   stale=old[i-old>2*np.sqrt(W)]
   dropped[stale]=True;expiry[stale]=i
  rows.append([W,pending.sum(),(pending & ~dropped[:i]).sum(),dropped.sum()])
 effective=np.minimum(d-1,n-1-np.arange(n))
 opt=np.min(np.arange(n+1)+np.sqrt(n+np.r_[0,np.cumsum(np.sort(effective))][::-1]))
 if enabled:
  assert dropped.sum()<=np.sqrt(W)+1e-8 and np.sqrt(W)<=3*opt+1e-8
 return expiry,np.array(rows),opt
