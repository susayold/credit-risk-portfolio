import numpy as np,pandas as pd
def bond(k,lag=0):
 df=pd.read_csv('data/bondora.csv')
 j=df[df['sample']==k]
 d=np.zeros((163,3,2,2,2))
 d[tuple(j[c].to_numpy() for c in ['m','band','early','gap'])]=j[['n','hits']]
 start=84 if k in ['EE','FI'] else 36
 r=[]
 for t in range(start,163):
  n=d[t,:,:,:,0].sum((1,2))
  if n.sum()==0: continue
  hist=d[t-36-lag:t-12-lag].sum(0)
  old=d[t-6-lag:t-3-lag,:,:,:,0].sum(0)
  assert t-13-lag+12<t and t-4-lag+3<t
  p=(hist[:,:,:,1].sum((1,2))+.5)/(hist[:,:,:,0].sum((1,2))+1)
  m=hist[:,0,:,0];h=hist[:,0,:,1]
  prob2=(h.sum(1)+.5)/(m.sum(1)+1)
  pool=(h.sum(0)+.5)/(m.sum(0)+1)
  prob3=(h+20*pool)/(m+20)
  active=old[:,0,:];early=old[:,1,:].sum()
  expected=np.array([early+active.sum(1)@prob2,early+(active*prob3).sum()])
  den=old.sum((1,2))@p
  pred=(np.clip(expected[:,None]*p/den,1e-8,1-1e-8) if den>0 else np.stack([p,p]))
  b,f=1e4*(pred@n)/n.sum()
  y=1e4*d[t,:,:,:,1].sum()/n.sum()
  r.append(dict(sample=k,month=str(pd.Period('2010-01')+t),n=int(n.sum()),M2=b,Any=f,truth=y,oldn=old.sum(),maturen=hist[:,:,:,0].sum(),hits=int(d[t,:,:,:,1].sum())))
 return pd.DataFrame(r)
def all_data():
 for q in ['Bondora','EE','FI','First']:
  yield q,bond(q)
 for q in ['C','FM']:
  g=pd.read_csv('data/actions_'+q+'_frozen.csv')[['month','truth','M2','Any']]
  yield q,g.assign(sample=q)
if __name__=='__main__':
 d=pd.concat([u for _,u in all_data()])
 print(d.groupby('sample').agg({'month':'size','n':'sum','oldn':'min','maturen':'min'}))
 d.to_csv('out/predictions.csv',index=False)
