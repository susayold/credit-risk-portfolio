"""Exhaust small games, test separation, pathwise safety, causality and recovery."""
from control import *
from itertools import product
from test_limits import exact
def save(rows,name):
 pd.DataFrame(rows).to_csv('results/'+name+'.csv',index=False)
def lp():
 T=5;rows=[]
 for seq in product(*(range(1,T-i+1) for i in range(T))):
  d=np.array(seq);cover,g=geometry(d);v=exact(d)
  assert g['gamma_lo']/np.pi-1e-7<=v<=g['gamma_hi']/2+1e-7
  rows.append(dict(d='-'.join(map(str,d)),value=v,**g))
 save(rows,'lp')
def separation():
 rows=[]
 for n in [4,8,12,16]:
  T=n*n
  for case,d in [('A',np.where(np.arange(T)<n,T,1)),('B',np.full(T,n+1))]:
   _,g=geometry(d);S=np.minimum(T-1-np.arange(T),d-1).sum()
   assert S==n*T-n*(n+1)//2
   if case=='A':assert g['gamma_lo']-1e-7<=n+np.sqrt(T-n)<=g['gamma_hi']+1e-7
   rows.append(dict(case=case,n=n,T=T,S=S,**g))
 save(rows,'pairs')
 # Exact trim oracle via concavity on equal-delay groups, no dense T x T matrix needed.
 rows=[]
 for n in [2,4,8,16,32,64]:
  T=n**6;L=n**4;r=n**2
  delays=np.arange(L-r,L,dtype=np.int64)
  oracle=np.min(np.arange(r+1)*n**2+np.sqrt(T+n**2*np.r_[0,np.cumsum(delays)][::-1]))
  rows.append(dict(n=n,T=T,gamma_upper=2*n**3,trim=oracle,ratio_lower=oracle/(2*n**3)))
 save(rows,'gap')
def stress():
 rows=[];rng=np.random.default_rng(312)
 for i in range(32):
  T=48;h=[0,1,4,12][i%4];m=13
  d=rng.choice([1,2,7,80],size=T,p=[.6,.2,.15,.05])
  z=rng.uniform(-10,15,T);D=rng.uniform(0,23,T)
  E=prev.experts(D,z,d,h)
  for e in E.T:prev.check(e,z,d,h)
  cover,_=geometry(d)
  for mode in ['schedule','adaptive']:
   a,r,_=control(E,z,d,h,m,mode,cover);rows.append(dict(case=i,h=h,mode=mode,**r))
   cut=31; zz=z.copy();dd=d.copy()
   unseen=(np.arange(T)+d>cut)
   zz[unseen]*=-2
   if mode=='adaptive':dd[unseen]=T+13
   EE=prev.experts(D,zz,dd,h)
   aa,_,_=control(EE,zz,dd,h,m,mode,cover)
   np.testing.assert_allclose(aa[:cut+1],a[:cut+1],atol=1e-10,rtol=0)
 for h in (1,2,4,12):
  E=np.tile(np.array([[1,0]]*h+[[1,h+1]],float),(10,1))
  T=len(E);d=np.ones(T,int);z=np.zeros(T)
  for e in E.T:prev.check(e,z,d,h)
  for mode in ['schedule','adaptive']:
   a,r,_=control(E,z,d,h,h+1,mode,geometry(d)[0])
   assert r['complete']>0
   rows.append(dict(case='forced',h=h,mode=mode,**r))
 save(rows,'stress')
 # Additional diagnostic after observing zero recoveries on the credit panels.
 rows=[];T=240;idx=np.arange(T)
 for h in [1,4,12]:
  E=np.tile(np.array([[1,0]]*h+[[1,h+1]],float),(T//(h+1)+1,1))[:T]
  for case,j in [('sparse',idx%20==0),('burst',idx<12)]:
   d=np.where(j,180,13)
   for outcome in ['bad','good_late']:
    z=np.zeros(T) if outcome=='bad' else np.where(j,13.,0.)
    for e in E.T:prev.check(e,z,d,h)
    a,r,tr=control(E,z,d,h,h+1,'adaptive')
    assert r['expires']>0
    if outcome=='bad':assert r['complete']>0 and tr.loc[tr.in_block,'expired'].max()>0
    paid=prev.harm(a,z)
    for t in range(T):
     fees=np.where(idx+d<=t,paid,a)
     assert abs(tr.room[t]-(t+1-fees[:t].sum()))<1e-8
    rows.append(dict(case=case,h=h,path=outcome,**r))
 save(rows,'joint')
if __name__=='__main__':
 lp();separation();stress()
 print('LP, geometry, safety, recovery and causality checks passed')
