"""Exhaust a finite binary game and audit delayed controls, with and without missing early labels."""
from variable import *
from itertools import product
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
def exact(d):
 T=len(d); y=np.array(list(product((0,1),repeat=T)));ids={};rows=[];cols=[];v=[]
 for i,path in enumerate(y):
  for t in range(T):
   history=tuple(path[j] for j in range(t) if j+d[j]<=t)
   col=ids.setdefault((t,history),len(ids))
   rows.append(i);cols.append(col);v.append(1-2*path[t])
 n=len(ids);rows.extend(range(len(y)));cols.extend([n]*len(y));v.extend([-1]*len(y))
 p=y.sum(1);rhs=np.minimum(p,T-p)-p
 result=linprog(np.r_[np.zeros(n),1.],A_ub=coo_matrix((v,(rows,cols)),shape=(len(y),n+1)),b_ub=rhs,bounds=[(0,1)]*n+[(None,None)],method='highs')
 assert result.success
 return result.fun
def lp():
 rows=[]
 for T in [4,6,8,10]:
  for d in (1,2,T):
   value=exact([d]*T)
   floor=d*np.sqrt((T//d)/3)/2
   assert value>=floor-1e-6
   if d==T:assert abs(value-T/2)<1e-6
   rows.append(dict(T=T,d=d,value=value,lower=floor))
 pd.DataFrame(rows).to_csv('results/minimax_lp.csv',index=False)
def stress():
 rows=[];rng=np.random.default_rng(81228)
 def trycase(tag,E,z,d,h,m):
  for e in E.T: check(e,z,d,h)
  a,info,tr=simulate(E,z,d,h,m,verify=True)
  worst=check(a,z,d)
  # Independently compute the true capped balances for the unseen-label perturbation test.
  true=balance(harm(E,z[:,None]),h)
  for t in range(1,len(z)):
   q=harm(E[:t],z[:t,None]);q[np.arange(t)+d[:t]>t]=0
   delta=balance(q,h)[-1]-true[t-1]
   assert min(delta)>-1e-7 and max(delta)<=m*tr.missing.iloc[t]+1e-7
  rows.append(dict(tag=tag,T=len(z),h=h,m=m,prefix=worst,**info))
 # Exact schedules on two causal histories and two feasible comparator scripts.
 for ds in product([1,2,4],repeat=4):
  for zz in product([0.,2.],repeat=4):
   trycase('grid',np.tile([[1.,0.],[1.,2.]],(2,1)),np.array(zz),np.array(ds),1,2)
 for T,h in product([25,100,175],[0,.25,1,4,12,50]):
  for _ in range(6):
   z=rng.choice([0.,.5,1.,3.,13.],size=T)
   d=rng.integers(1,T+5,size=T)
   D=rng.choice([.25,1.,4.,13.],size=T)
   E=experts(D,z,d,h)
   trycase('random',E,z,d,h,13)
 for T in [16,64,256]:
  E=np.tile([[1.,0.],[1.,2.]],(T//2,1));z=np.zeros(T)
  for d in [np.ones(T,int),1+np.arange(T)%5,1+np.arange(T)%11,np.where(np.arange(T)%4==0,1,7)]:
   trycase('switch',E,z,d,1,2)
   # virtual zero-cost label on designated long-delay slots, true step 0 there
   skip=d>3;zv=np.where(skip,2.,z);dv=np.where(skip,1,d)
   a,_,_=simulate(E,zv,dv,1,2,verify=True)
   real=np.where(skip,0.,a);check(real,z,d)
   assert (abs(real-z).sum()-abs(E-z[:,None]).sum(0).min()) <= abs(a-zv).sum()-abs(E-zv[:,None]).sum(0).min()+4*skip.sum()+1e-7
 df=pd.DataFrame(rows);df.to_csv('results/stress.csv',index=False)
 print(df.groupby('tag').agg(n=('T','size'),steps=('T','sum'),trig=('triggers','sum'),completed=('complete','sum'),maximum=('max_jump','max'),peak=('prefix','max')))
def audit7():
 # Cross-check GD7 implementation under fixed delay. Preserve the original algorithm and recompute its terminal inequality.
 import sys
 sys.path.insert(0,str(Path('../07').resolve()))
 import run as old
 rng=np.random.default_rng(7728);results=[]
 for T,h,d in product([16,64,125],[0.,.6,1.,4.,17.],[1,2,13,161]):
  z=rng.choice([0.,1.,2.,11.],T);ds=np.full(T,d)
  E=experts(rng.choice([1.,2.,11.],T),z,ds,h)
  for key in ['early','adaptive']:
   a,info,tr=old.solve(E,z,h,d,13,mode=key,verify=True)
   ratio=check(a,z,ds)
   for e in E.T:check(e,z,ds,h)
   assert info['reg']<=min(13*T,info['bound'])+1e-6
   results.append(dict(T=T,h=h,d=d,mode=key,prefix=ratio,**info))
 pd.DataFrame(results).to_csv('results/gd7.csv',index=False)
if __name__=='__main__':lp();stress();audit7()
