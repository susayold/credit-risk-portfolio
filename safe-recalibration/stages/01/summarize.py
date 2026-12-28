import pandas as pd,numpy as np
df=pd.read_csv('results/monthly.csv')
def ci(x,L=12):
 x=np.asarray(x);n=len(x);gen=np.random.default_rng(127)
 # circular moving blocks, paired outcomes
 a=gen.integers(n,size=(10000,(n+L-1)//L))
 j=(a[:,:,None]+np.arange(L)).reshape(len(a),-1)[:,:n]%n
 return np.quantile(x[j].mean(axis=1),[.025,.975])
if __name__ == "__main__":
 metrics=[];delta=[];diag=[]
 def report(tag,d):
  for j in ['1','2','3']:
   err=(d['pd'+j]-d.rate)*1e4;older=(d['old'+j]-d.old_actual)*1e4
   metrics.append(dict(case=tag,model='M'+j,months=len(d),n=d.n.sum(),D3=d.hits.sum(),BS=d['bs'+j].mean(),LL=d['ll'+j].mean(),MAE=err.abs().mean(),bias=err.mean(),old_MAE=older.abs().mean(),OE=d.hits.sum()/d['exp'+j].sum(),pooledBS=np.average(d['bs'+j],weights=d.n)))
  for i,j in [('2','3'),('1','2'),('1','3')]:
   b=(d['bs'+i]-d['bs'+j])*1e6
   err=1e4*((d['pd'+i]-d.rate).abs()-(d['pd'+j]-d.rate).abs())
   old=1e4*((d['old'+i]-d.old_actual).abs()-(d['old'+j]-d.old_actual).abs())
   row=dict(case=tag,pair=i+'-'+j,months=len(d),BS_micro=b.mean(),wins=int((b>0).sum()),mae_gain=err.mean(),mae_wins=int((err>0).sum()),old_gain=old.mean(),old_wins=int((old>0).sum()),loss_worst_bp=err.min(),month_worst=d.month.loc[err.idxmin()],loss_best_bp=err.max(),month_best=d.month.loc[err.idxmax()])
   if tag in ('main','lag3','k1','k6','only_current','merge12','half_update','halfA','halfB','rich','one_old','2015+','2022+'):
    for key,x,length in [('bs',b,12),('mae',err,12),('old',old,12),('bs18',b,18),('bs24',b,24)]:row[key+'_lo'],row[key+'_hi']=ci(x,length)
   delta.append(row)
  if tag=='main':
   for j in ('2','3'):
    e=d['estimation'+j+'_bp'];tr=d.transfer_bp
    np.testing.assert_allclose(e+tr,1e4*(d['pd'+j]-d.rate),atol=1e-8)
    diag.append(dict(model='M'+j,est_MSE=(e**2).mean(),transfer_MSE=(tr**2).mean(),interaction=(2*tr*e).mean(),total_MSE=((e+tr)**2).mean(),oracle_MAE=tr.abs().mean()))
 for tag,d in df.groupby('case',sort=False):report(tag,d)
 d=df[df.case=='main'];year=d.t//12+2000
 gfc=year.between(2007,2009);cov=year.between(2019,2021)
 for tag,field in [('GFC',gfc),('pandemic',cov),('other',~(gfc|cov)),('2015+',year>=2015),('2022+',year>=2022),('2010-18',year.between(2010,2018)),('pre2019',year<2019)]:report(tag,d[field])
 for y,part in d.groupby(year):report(str(y),part)
 m=pd.DataFrame(metrics);a=pd.DataFrame(delta)
 m.to_csv('results/metrics.csv',index=False);a.to_csv('results/deltas.csv',index=False)
 pd.DataFrame(diag).to_csv('results/decomposition.csv',index=False)
 print(m.head(3).to_string(index=False,float_format=lambda x:'%.9f'%x))
 print(a[((a.pair=='2-3')| (a.case=='main'))].head(20)[['case','pair','months','BS_micro','bs_lo','bs_hi','wins','mae_gain','mae_lo','mae_hi','old_gain','old_lo','old_hi']].round(3).to_string(index=False))
 print(a.iloc[0].to_string());print(diag)
