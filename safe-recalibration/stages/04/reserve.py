"""Post-hoc extensions, run after run.py. Units bp. No fitting on C."""
import numpy as np,pandas as pd
from decision import stats,BUDGETS,interval
def bounds(d,t):
 f=d['flow'][t].sum(axis=(2,3))
 hits=np.cumsum(f[:,:,4],axis=1);exits=np.cumsum(f[:,:,5],axis=1)
 open_=f[:,:,:4].sum(axis=2)
 n=hits+exits+open_
 L=np.c_[np.zeros(len(t)),1e4*hits/n]
 U=np.c_[np.full(len(t),1e4),1e4*(hits+open_)/n]
 assert np.min(np.diff(L))>=-1e-8 and np.max(np.diff(U))<=1e-8
 return L,U
def account(b,p,y,L,U,B,style):
 # Row i uses previous ages i-j-1 capped at 12, before any new outcome.
 n=len(b);s=np.sign(p-b);D=np.abs(p-b)
 a=np.zeros(n);locked=np.zeros(n);closed=0;spent=np.zeros(13)
 for i in range(n):
  if i>=13:
   k=i-13
   loss=max(0,a[k]-2*max(0,s[k]*(y[k]-b[k])))
   closed+=loss;spent[k%13]+=loss
  ix=np.arange(max(0,i-12),i)
  prior=a[ix].sum()
  if style=='partial':
   age=i-ix-1
   worst=s[ix]*(np.where(s[ix]>=0,L[ix,age],U[ix,age])-b[ix])
   prior=(a[ix]-2*worst.clip(min=0)).clip(min=0).sum()
  room=B*(i+1)-closed-prior
  if style=="split13":room=(1+i//13)*B-spent[i%13]
  assert room>=-1e-7
  a[i]=min(D[i],B if style=='cap' else max(0,room))
  locked[i]=closed+prior+a[i]
 v=b+s*a
 h=(abs(v-y)-abs(b-y)).clip(min=0)
 assert (h.cumsum()<=locked+1e-7).all() and (locked<=B*np.arange(1,n+1)+1e-7).all()
 return v,h,locked
def main():
 data=pd.read_csv('out/monthly_checked.csv')
 rows=[];paths=[];comparisons=[];sensitivity=[]
 for q in ['A','B','C','FM']:
  g=data[data['sample']==q]
  # Deterministic robustness to errors in final source and target rates.
  for k in (0,1,2,5,10):
   for period,u in [('all',g),('ex2020',g[~g.month.str.startswith('2020')])]:
    for unit in ['bp','events']:
     rs=k if unit=='bp' else k*1e4/u.source_n
     rt=k if unit=='bp' else k*1e4/u.n
     robust=(u.source_margin>rs+1e-7)&(u.target_margin<-rt-1e-7)
     sensitivity.append(dict(sample=q,period=period,unit=unit,radius=k,strict=u.reversal.sum(),sufficient=robust.sum(),wrong=(robust&u.wrong).sum(),loss_share=u.new_harm[robust].sum()/u.new_harm[u.reversal].sum()))
  u=g[g.month>='2016-01'].reset_index(drop=True)
  b=u.M2.values;y=u.rate.values
  modes=['cap','split13','delayed']
  L=U=None
  if q!='FM':
   L,U=bounds(np.load('data/'+q+'.npz'),u.t.values)
   assert (L<=y[:,None]+1e-7).all() and (U>=y[:,None]-1e-7).all()
   np.testing.assert_allclose(L[:,-1],y)
   modes.append('partial')
  for m in ['Any','M3','M6','Aligned','M5','CP']:
   if u[m].isna().any():continue
   p=u[m].values
   for B in BUDGETS:
    for style in modes:
     v,h,locked=account(b,p,y,L,U,B,style)
     if style=='cap':ref=v
     if style=='delayed':delay=v
     rec=dict(sample=q,model=m,budget=B,style=style)
     rows.append(dict(**rec,**stats(b,y,v),max_prefix=(h.cumsum()/np.arange(1,len(h)+1)).max(),moves=(abs(v-b)>1e-7).sum(),distance=abs(v-b).mean(),from_delay=abs(v-delay).max() if style=='partial' else np.nan))
     if style=='split13':split=v
     if style!='cap':
      comparisons.append(dict(**rec,ref='cap',**interval(abs(ref-y)-abs(v-y))))
      if style!='split13':comparisons.append(dict(**rec,ref='split13',**interval(abs(split-y)-abs(v-y))))
     paths.append(pd.DataFrame(dict(**rec,month=u.month,b=b,y=y,p=p,action=v,h=h,cum=h.cumsum(),reserved_total=locked,limit=B*np.arange(1,len(h)+1))))
     if B==1 and m=='Any':
      j=len(u)//2;yp=y.copy();yp[j:]=b[j:]
      l,r=(None,None) if L is None else (L.copy(),U.copy())
      if L is not None:l[j:]=0;r[j:]=10000
      v2=account(b,p,yp,l,r,B,style)[0]
      np.testing.assert_allclose(v[:j+(2 if style=='partial' else 13)],v2[:j+(2 if style=='partial' else 13)])
 pd.DataFrame(rows).to_csv('out/reserve.csv',index=False)
 pd.DataFrame(comparisons).to_csv('out/reserve_paired.csv',index=False)
 pd.concat(paths).to_csv('out/reserve_monthly.csv',index=False)
 pd.DataFrame(sensitivity).to_csv('out/robust.csv',index=False)
 print('Verified',sum(map(len,paths)),'prefixes incl. repeated configurations')
if __name__=='__main__':main()
