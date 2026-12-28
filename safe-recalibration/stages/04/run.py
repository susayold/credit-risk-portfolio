from datasets import fan,fm
from mathcheck import verify,summarize,theorem_tests
from decision import *
from pathlib import Path
from collections import defaultdict
res=defaultdict(list)
def put(name,**kw):res[name].append(kw)
def parts(g):
 yr=g.month.str[:4].astype(int)
 yield 'all',g
 yield 'ex2020',g[yr!=2020]
 if yr.max()>2020:
  yield '2020',g[yr==2020]
  yield 'ex2019_21',g[~yr.between(2019,2021)]
  yield '2019_21',g[yr.between(2019,2021)]
  yield 'since2022',g[yr>=2022]
def study(q,g,period):
 put('diagnostics',sample=q,period=period,**summarize(g))
 if period in ['all','2016+']:
  for label,test in [('all_harm',g.new_harm>EPS),('strict',g.reversal)]:
   s=np.where(g.wrong,1,-1)*test
   for item,x in [('count',s),('loss',s*g.new_harm)]:
    put('mechanism_ci',sample=q,period=period,scope=label,item=item,**interval(x))
  for cap in [1,5,10,25,50,100]:
   D=np.minimum(g.D,cap)
   v=D-2*np.clip(g.z,0,D)
   assert np.allclose(v[g.wrong],D[g.wrong])
   put('caps',sample=q,period=period,cap=cap,bad=(v>EPS).sum(),strict=(g.reversal&(v>EPS)).sum(),floor=D.where(g.wrong,0).mean(),risk=v.clip(lower=0).mean())
def evaluate(q,g,rolling):
 mode='local' if rolling else 'frozen'
 r=fit(g,train,rolling)
 cut=len(g)//2 if rolling else 0
 blank=g.copy()
 blank.loc[cut:,['rate','old_actual','z','zs','new_harm']]=1e6
 blank.loc[cut:,'reversal']=True
 check=fit(blank,train,rolling)
 upto=(r.row<cut+13) if rolling else r.row>=0
 pd.testing.assert_frame_equal(r[upto],check[upto])
 r.assign(sample=q,mode=mode).to_csv(f'out/scores_{q}_{mode}.csv',index=False)
 for a in evalwarn(g,r):put('warnings',sample=q,mode=mode,**a)
 x=g.iloc[r.row].reset_index(drop=True)
 b=x.M2.values;y=x.rate.values
 models=basepaths(x)
 for k in LAM:models['Q'+str(k)]=b+np.sign(x.M3.values-b)*r['L'+str(k)].values
 for m in ['Any','M3']:
  for k in [.25,.5,.75]:models[m+'*'+str(k)]=path(x,(m,'shrink',k))
  models[m+'_cap25']=path(x,(m,'cap',25))
 for o in fixed:
  models['train_'+str(o['budget'])]=path(x,(o['rule'],o['kind'],o['k']))
 pd.DataFrame(dict(month=x.month,truth=y,**models)).to_csv(f'out/actions_{q}_{mode}.csv',index=False)
 for period,u in parts(x):
  idx=u.index
  for m,p in models.items():
   z=stats(b[idx],y[idx],p[idx])
   put('policies',sample=q,mode=mode,period=period,T=len(idx),policy=m,**z)
   if m.startswith('train_'):
    B=float(m[6:]);put('budget',sample=q,mode=mode,period=period,budget=B,breach=z['risk']>B+EPS,**z)
  if period=='all':
   for m,p in models.items():
    e=abs(p-y);e0=abs(b-y);e1=abs(models['Q1']-y)
    h=(e-e0).clip(min=0);h1=(e1-e0).clip(min=0)
    prefix=h.cumsum()/np.arange(1,len(h)+1)
    put('prefix',sample=q,mode=mode,model=m,max_prefix=prefix.max(),breach_one=(prefix>1+EPS).sum(),moves=(abs(p-b)>EPS).sum())
    for item,v in [('mae',e-e1),('risk',h-h1),('J',e-e1+h-h1)]:
     put('paired',sample=q,mode=mode,rival=m,item=item,**interval(v))
 if rolling:return
 for cap in [0,1,5,10,25,50,100]:
  for m,p in models.items():
   a=stats(b,y,b+np.clip(p-b,-cap,cap))
   assert a['peak']<=cap+EPS
   put('same_cap',sample=q,model=m,cap=cap,**a)
 for period,u in parts(x):
  if period not in ['all','ex2020'] or (period=='ex2020' and len(u)==len(x)):continue
  for m in ['M3','Any']:
   for kind in ['shrink','cap']:
    for row in curve(u,m,kind).to_dict('records'):put('curves',sample=q,period=period,**row)
  for a in optimal(u):put('hindsight',sample=q,period=period,**a)
def cross():
 for q in 'ABC':
  for j in 'ABC':
   x=G[q].copy()
   for k in ['rate','old_actual']:x[k]=G[j][k]
   v=verify(x)
   for period,u in parts(v):
    for ev,check in [('harm',u.new_harm>EPS),('strict',u.reversal)]:
     a=G[q].loc[u.index];b=G[j].loc[u.index]
     ref=a.new_harm>EPS if ev=='harm' else a.reversal
     other=b.new_harm>EPS if ev=='harm' else b.reversal
     put('cross',prediction=q,outcome=j,event=ev,period=period,original=ref.sum(),refit=other.sum(),held=check.sum(),held_both=(ref&check).sum(),refit_both=(ref&other).sum())
 for period,u in parts(G['A']):
  d=pd.concat([G[k].loc[u.index].set_index('month').reversal.rename(k) for k in 'ABC'],axis=1)
  put('overlap',period=period,union=d.any(axis=1).sum(),atleast2=(d.sum(1)>=2).sum(),three=d.all(axis=1).sum(),shared=' '.join(d.index[d.all(axis=1)]))
if __name__=='__main__':
 Path('out').mkdir(exist_ok=True)
 theorem_tests()
 G={}
 for q in ['A','B','C','FM','FM_alt']:
  g=fan(q) if len(q)==1 else fm(q)
  v=verify(g);g=g.join(v[[k for k in v if k not in g]])
  G[q]=g
  if q=='A':
   train=g[g.month<'2015-01'].copy()
   assert len(train)==108
   fixed=optimal(train)
   res['fixed']=fixed
  for period,u in parts(g):study(q,u,period)
  if len(q)==1:study(q,g[g.month>='2016-01'],'2016+')
  evaluate(q,g,False)
  if len(q)==1:evaluate(q,g,True)
  print('passed',q,flush=True)
 cross()
 pd.concat(G.values(),ignore_index=True).to_csv('out/monthly_checked.csv',index=False)
 for k,a in res.items():pd.DataFrame(a).to_csv('out/'+k+'.csv',index=False)
 df=pd.DataFrame(res['policies']).query("mode=='frozen'")
 pd.concat([pareto(a) for _,a in df.groupby(['sample','period'])]).to_csv('out/efficient_policies.csv',index=False)
 print('All checks passed')
