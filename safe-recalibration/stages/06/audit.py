"""Phase 6. Exhaustive restricted grids, independent certificate checks and lower-bound checks."""
from pathlib import Path
import itertools as it, numpy as np,pandas as pd
from scipy.special import softmax
from gd5 import spend,mix,check
out=Path(__file__).resolve().parent/'results'
out.mkdir(exist_ok=True)
def put(name,rows):
 pd.DataFrame(rows).to_csv(out/(name+'.csv'),index=False)
def run_grid():
 T=4
 alphabet=[(0,0),(1,0),(1,.5),(1,1),(3,0),(3,1),(3,3)]
 D,Z=np.array(list(it.product(alphabet,repeat=T)),float).transpose(2,0,1)
 n=len(D); rec=[]
 K=5
 for d,H in it.product([1,2,3],[0,1,3]):
  A=np.zeros((n,T,K)); z=Z[:,:,None];w=np.zeros_like(A)
  un=np.zeros_like(Z);cert=un.copy()
  C=.125+(d-1)/4+H/4;eta=np.sqrt(np.log(K)/(C*T));rho=1/(1+H*eta/4)
  R1=1+H;R=min(3,R1)
  def harm(a):return (a-2*np.maximum(z,0)).clip(min=0)
  debit=np.zeros((n,K));cap_margin=np.inf
  for i in range(T):
   past=i+1-d
   c=np.zeros((n,K))
   for j in range(i):
    u=A[:,j] if j>=past else (A[:,j]-2*Z[:,j,None]).clip(min=0)
    c=np.minimum(H,c+1-u)
    assert c.min()>-1e-8
   r=c+1
   D0=D[:,i]
   proposals=np.column_stack([0*D0,D0,D0*.5,D0*(D0<=r[:,3]),np.minimum(1,D0)])
   A[:,i]=np.minimum(r,proposals)
   if past>0:debit+=abs(A[:,past-1]-z[:,past-1])
   w[:,i]=softmax(-eta*debit/R,axis=1)
   un[:,i]=(w[:,i]*A[:,i]).sum(1)
   cert[:,i]=rho*un[:,i]
  losses=abs(A-z);q=harm(A)
  tv=abs(np.diff(w,axis=1)).sum(2)/2
  assert tv.max()<=eta/4+1e-8
  excess=[];total=[]
  for t in range(1,T+1):
   paid=max(0,t-d)
   cost=np.concatenate([q[:,:paid],A[:,paid:t]],axis=1)
   bal=np.zeros((n,K))
   for i in range(t):
    bal=np.minimum(H,bal+1-cost[:,i])
    assert bal.min()>=-1e-9
   bridge=(cost*w[:,:t]).sum((1,2))-t-H*tv[:,:t-1].sum(1)
   assert bridge.max()<1e-8
   cap_margin=min(cap_margin,-bridge.max())
   robust=lambda a:(a[:,:paid]-2*Z[:,:paid].clip(min=0)).clip(min=0).sum(1)+a[:,paid:t].sum(1)-t
   excess.append(robust(cert));total.append(robust(un))
  regret=abs(cert-Z).sum(1)-losses.sum(1).min(1)
  r=np.ptp(losses,axis=2)/R
  cross=sum(r[:,i]*r[:,max(i-d+1,0):i].sum(1) for i in range(T))
  bound=R*(np.log(K)/eta+eta*(r**2).sum(1)/8+eta*cross/4)+(1-rho)*un.sum(1)
  assert (regret<=bound+1e-8).all() and bound.max()<=2*R*np.sqrt(T*C*np.log(K))+1e-8
  assert np.max(excess)<1e-8
  rec.append(dict(d=d,H=H,paths=n,prefixes=n*T,bridge_margin=cap_margin,max_robust_excess=np.max(excess),max_regret=max(regret),worst_bound=2*R*np.sqrt(T*C*np.log(K)),min_regret_margin=min(bound-regret),failures_unscaled=int((np.max(total,axis=0)>1e-8).sum())))
 put('grid',rec);print('grid totals',n*9,n*T*9)
def witnesses():
 rows=[]
 # minimal two-step budget violation after a Hedge update
 A=np.array([[1.,0.],[1.,2.]])
 for a in A.T:check(a,np.zeros(2),1,1,1)
 for s in [False,True]:
  a,c,w=mix(A,np.zeros(2),1,1,1,s)
  rows.append(dict(kind='co' if s else 'raw',a1=a[0],a2=a[1],total=a.sum(),excess=a.sum()-2))
 assert rows[0]['excess']>0 and rows[1]['excess']<0
 put('witness',rows)
 # p5 sufficient condition is not necessary for forecasts to coincide.
 D=np.array([.5,.5,.5]);z=np.zeros(3)
 n=0
 for hist in it.product([(0,0),(1,0),(1,1),(2,0),(2,.5),(2,2)],repeat=4):
  D1,Z1=np.array(hist,dtype=float).T
  for d in [1,2,3]:
   a,b=[spend(D1,Z1,1,d,k) for k in ('greedy','split')]
   u=np.ones(4)
   for i in range(d,4):u[i]+=min(u[i-d],max(0,2*Z1[i-d]))
   if (D1>=u).all():assert np.allclose(a,u) and np.allclose(b,u)
   else:n+=int(np.array_equal(a,b))
   if (a!=b).any():
    j=np.flatnonzero(a!=b)[0];assert a[j]>b[j]
 print('unsaturated ties',n)
 a,b=[spend(D,z,1,2,k) for k in ('greedy','split')];assert np.array_equal(a,b)
 # compare original code with invariants across d,H,T at issuance
 rng=np.random.default_rng(607);rows=[]
 for d,H in it.product([1,2,5,13],[0,1,3,12]):
  for seed in range(10):
   t=16+seed;D=rng.uniform(0,13,t);z=rng.normal(0,7,t)
   A=np.column_stack([spend(D,z,1,d,k,H) for k in ['zero','greedy','split','cap','half','ogd','gate']])
   for a in A.T:check(a,z,1,d,H)
   a,c,w=mix(A,z,1,d,H)
   rows.append(dict(d=d,H=H,T=t,**c))
 put('original',rows)
def finite():
 # Verify the two-block gains and exact finite expectation with d=1 by recursion over remaining cash.
 # Units are thirds of a bp. After each settlement budget increases by 3.
 rows=[]
 for N in (3,12,48,192,768,1536):
  v=[]
  for m,p,j in [(17,6/17,1),(33,3/11,2)]:
   state=np.zeros((j+1)*N*3+1);state[j*N*3]=1.;gain=0
   for _ in range(N):
    ix=np.flatnonzero(state);w=state[ix];s=ix+3;a=np.minimum(m,s)
    gain+=(1-2*p)*np.dot(w,a)/3
    state=np.bincount(np.r_[s-a,s],weights=np.r_[p*w,(1-p)*w],minlength=len(state))
   assert np.isclose(state.sum(),1)
   v.append(gain)
  lower=(sum(v)-5*N)/2
  analytic=lb(N,1)
  assert lower>=analytic-1e-7
  rows.append(dict(N=N,T=3*N,E=v[0],L=v[1],lower=lower,per_T=lower/(3*N),analytic=analytic))
 put('finite_exact',rows);print('exact',rows[-1])
def lb(N,d):
 return 5*N/6-sum(m*(1/p-2)*(2*np.sqrt(N*p*(1-p))+d) for m,p in [(17/3,6/17),(11,3/11)])/2
def simulate():
 rng=np.random.default_rng(1337);r=[]
 for N in (100,400,1600,6400):
  d=13;v=[]
  for m,p,j in [(17/3,6/17,1),(11,3/11,2)]:
   n=2000;cash=np.full(n,float(j*N));refund=np.zeros((d,n));gain=np.zeros(n)
   for t in range(N):
    cash+=1+refund[t%d];a=np.minimum(m,cash);cash-=a
    good=rng.random(n)>=p;refund[t%d]=a*good;gain+=np.where(good,a,-a)
   v.append(gain)
  l=(v[0]+v[1]-5*N)/2/(3*N)
  r.append(dict(N=N,T=N*3,d=d,reps=n,mc=l.mean(),se=l.std(ddof=1)/np.sqrt(n),analytic=lb(N,d)/(3*N)))
 put('finite_mc',r);print('MC',r[-1])
if __name__=='__main__':run_grid();witnesses();finite();simulate()

def baseline():
 from gd5 import policies
 base=Path(__file__).resolve().parent
 table=pd.read_csv(base/'gd5_summary.csv')
 paired=pd.read_csv(base/'gd5_paired.csv')
 rows=[]
 for q,g in pd.read_csv(base/'gd5_predictions.csv').groupby('sample'):
  b=g.M2.values;y=g.truth.values;D=g.Any.values
  for B in [1,5,10,25]:
   preds,c,w,cols=policies(b,D,y,B)
   h=table[(table['sample']==q)&(table.beta==B)].set_index('method')
   name=['uniform','certified','unscaled','greedy','cp_plus','cap']
   for k in name:
    l=abs(y-preds[k]);m=(l-abs(b-y)).clip(min=0)
    np.testing.assert_allclose([l.mean(),m.mean()],[h.loc[k].mae,h.loc[k].down],atol=1e-7)
   ci=paired.query("sample==@q and beta==@B and rival=='uniform' and target=='certified'").iloc[0]
   r=dict(sample=q,beta=B,T=len(y),mae_gap=h.loc['certified'].mae-h.loc['uniform'].mae,risk_reduction=h.loc['uniform'].down-h.loc['certified'].down,lo=-ci.hi12,hi=-ci.lo12,peak_uniform=h.loc['uniform'].peak,peak_cert=h.loc['certified'].peak)
   for k in name:r[k]=h.loc[k].mae
   rows.append(r)
 t=pd.DataFrame(rows);print('uniform lower MAE, lower h for co, paired exclude 0', (t.mae_gap>0).sum(),(t.risk_reduction>0).sum(),(t.lo>0).sum())
 put('comparison',rows)
if __name__=='__main__':baseline()

def ablate():
 from gd5 import policies
 df=pd.read_csv(Path(__file__).resolve().parent/'gd5_predictions.csv')
 rows=[]
 for name,g in df.groupby('sample'):
  b=g.M2.values;y=g.truth.values;D=g.Any.values;d=13;z=(y-b)*np.where(D>=b,1,-1)
  for B in [1,5,10,25]:
   p,c,w,_=policies(b,D,y,B)
   same=b+c['rho']*(p['uniform']-b)
   check(abs(same-b),z,B,d)
   def summary(f):
    l=abs(y-f)
    return np.array([l.mean(),(l-abs(y-b)).clip(min=0).mean(),(l-abs(y-b)).clip(min=0).max()])
   u,r,a,cap=[summary(f) for f in (p['uniform'],same,p['certified'],p['cap'])]
   row=dict(sample=name,beta=B,rho=c['rho'])
   for k,v in [('uniform',u),('equalrho',r),('cert',a),('cap',cap),('shrink',r-u),('weight',a-r)]:
    row.update({k+'_'+f:x for f,x in zip(('mae','down','peak'),v)})
   rows.append(row)
 put('ablation',rows)
 a=pd.DataFrame(rows)
 print(a.iloc[0]);print((a[['shrink_mae','shrink_down','weight_mae','weight_down','weight_peak']]<0).sum())
 print('cap strictly better than cert MAE & mean harm',((a.cap_mae<a.cert_mae)&(a.cap_down<a.cert_down)).sum())
if __name__=='__main__':ablate()
