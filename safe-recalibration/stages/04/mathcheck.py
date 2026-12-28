import numpy as np,pandas as pd
EPS=1e-7
def verify(b):
 d=b.M3-b.M2;sign=np.sign(d);D=d.abs();z=sign*(b.rate-b.M2)
 ds=b.old3-b.old2;zs=np.sign(ds)*(b.old_actual-b.old2)
 u=(b.M3-b.rate).abs()-(b.M2-b.rate).abs()
 v=(b.old2-b.old_actual).abs()-(b.old3-b.old_actual).abs()
 assert (D>EPS).all() and (ds.abs()>EPS).all() and (sign==np.sign(ds)).all()
 np.testing.assert_allclose(b.M2,b.k*b.old2,rtol=0,atol=EPS)
 np.testing.assert_allclose(b.M3,b.k*b.old3,rtol=0,atol=EPS)
 assert np.allclose(d,b.k*ds,atol=EPS,rtol=0)
 np.testing.assert_allclose(u,D-2*np.clip(z,0,D),atol=EPS)
 for h in [0,1,5,10,25,50]:
  assert ((u>h+EPS)==((D>h+EPS)&(z<(D-h-EPS)/2))).all()
 wrong=z<=0;over=(z>0)&(u>EPS)
 assert ((wrong|over)==(u>EPS)).all()
 rev=(u>EPS)&(v>EPS)
 ms=zs-ds.abs()/2
 shock=sign*(b.rate-b.k*b.old_actual)
 np.testing.assert_allclose(z-D/2,b.k*ms+shock,atol=EPS)
 assert (rev==((ms>EPS/2)&(shock < -b.k*ms-EPS/2))).all()
 R=b[['sample','month','t','rate','M2','M3','old2','old3','old_actual','k','n','source_n']].copy()
 for k,a in dict(D=D,z=z,zs=zs,source_margin=ms,target_margin=z-D/2,shock=shock,old_gain=v,new_harm=u,wrong=wrong,over=over,reversal=rev,bs_delta_micro=b.dbrier*1e6).items():R[k]=a
 return R
def summarize(d):
 h=d.new_harm;w=d.wrong;u=h>EPS;a=d.old_gain>EPS;r=d.reversal;v=h.clip(lower=0)
 return dict(T=len(d),n=d.n.sum(),good_old=a.sum(),bad=u.sum(),strict=r.sum(),wrong=w.sum(),over=d.over.sum(),rev_wrong=(r&w).sum(),rev_over=(r&d.over).sum(),rev_cond=r.sum()/a.sum() if a.sum() else np.nan,gt10=(h>10).sum(),rev_gt10=(r&(h>10)).sum(),bad_brier=(d.bs_delta_micro>1e-7).sum(),disagree=(u!=(d.bs_delta_micro>1e-7)).sum(),
  mean_down=v.mean(),wrong_share=v[w].sum()/v.sum() if v.sum() else np.nan,strict_down=v[r].sum(),wrong_r_share=v[w&r].sum()/v[r].sum() if v[r].sum()>0 else np.nan,wrong_floor25=np.minimum(d.D[w],25).sum()/len(d),cap25_down=np.maximum(0,np.minimum(d.D,25)-2*np.maximum(0,d.z)).mean())
def theorem_tests():
 # Boundary cases plus arbitrary probability scales, strict vs equality.
 rng=np.random.default_rng(95)
 for i in range(250):
  n=rng.integers(2,80);D=rng.uniform(.1,100);z=rng.normal(0,80,n);w=rng.dirichlet(np.ones(n))
  lam=rng.choice([0,.5,1,5,10]);c=step(z,w,D,lam)
  knots=np.unique(np.clip(np.r_[0,z,2*z,D],0,D))
  v=np.abs(knots[:,None]-z)-np.abs(z)
  J=(v+lam*v.clip(min=0))@w
  a=np.abs(c-z)-np.abs(z)
  assert abs((a+lam*np.maximum(0,a))@w-J.min())<1e-8
 for z in [-1,0,5,10,15]:
  g=abs(10-z)-abs(z)
  assert (g>0)==(z<5) and g==10-2*np.clip(z,0,10)
def step(z,w,D,lam):
 # exact minimizer for weighted empirical distribution, tie to smallest step
 cuts=np.r_[z,2*z];p=np.r_[2*w,lam*w]
 order=np.argsort(cuts);cs=np.cumsum(p[order])
 idx=np.searchsorted(cs,1-1e-13)
 return np.clip(cuts[order[idx]],0,D)
