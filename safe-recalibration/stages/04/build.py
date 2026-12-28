"""Optional conversion of the local microdata to anonymous tables. A/B share the A score."""
import numpy as np,pandas as pd,json,sys
from pathlib import Path
from model import counts,T,B

def build(src,name):
 d=pd.read_parquet(src+'/cohort.pq')
 score=json.load(open('data/score.json'))
 x=np.column_stack([(d.fico.fillna(730)-730)/50,(d.ltv-75)/15,(d.dti.fillna(35)-35)/10,d.rate-6,
        np.log(d.upb/150000),(d.term-300)/120,d.age,d.s0==1,d.s0==2,d.fico.isna(),d.dti.isna()])
 z=(x@np.array(score['coef'][0]))+score['intercept'][0]
 d['band']=np.searchsorted(score['cut'],z)
 E,N,Y=counts(d,3);A,U,V=counts(d,3,'any')
 assert E.sum()==len(d) and E.sum((1,2)).min()>0
 m=d.m.to_numpy();b=d.band.to_numpy()
 end=d.end.to_numpy();event=d.event.to_numpy()
 # States 0 clean, 1 cured, 2 D1, 3 D2, 4 D3+, 5 exit. No transition for missing.
 state=np.select([d.s0==1,d.s0==2],[2,3],0)
 idx=(m*B+b)*4+state
 def ent(w):
  return np.bincount(idx,weights=w,minlength=T*B*4).reshape(T,B,4)
 e0,n0,y0=ent(np.ones(len(d))),ent(event!=6),ent(event==3)
 flow=np.zeros((T,12,B,4,6))
 for j in range(1,13):
  # At age 12 all surviving states can be combined; they have no further hazard.
  nxt=d['s'+str(j)].to_numpy() if j<12 else np.zeros(len(d))
  target=np.select([nxt==1,nxt==2,state!=0],[2,3,1],0)
  target=np.where(end==j,np.where(event==3,4,5),target)
  ok=(end>j)|((end==j)&(event!=6))
  ix=(((m*B+b)*4+state)*6+target)[ok]
  flow[:,j-1]=np.bincount(ix,minlength=T*B*4*6).reshape(T,B,4,6)
  state=target
 np.testing.assert_array_equal(flow[:,:,:,:,4].sum((1,3)),Y.sum(2))
 np.testing.assert_array_equal(flow[:,:3,:,:,4].sum((1,3)),E[:,:,4])
 np.testing.assert_array_equal(e0.sum(2),E.sum(2))
 np.testing.assert_array_equal(flow[:,2,:,:,:4].sum(2),E[:,:,:4])
 np.savez_compressed('data/'+name+'.npz',E=E,N=N,Y=Y,A=A,U=U,V=V,e0=e0,n0=n0,y0=y0,flow=flow)
 print(name,'eligible',len(d),'test',n0[48:].sum(),'D3',y0[48:].sum(),'missing',(e0-n0)[48:].sum(),flush=True)

def ids(src,name):
 return pd.concat([pd.read_parquet(src+'/cache/'+z['key']+'.pq',columns=['id']) for z in json.load(open('data/'+name+'.json'))],ignore_index=True).id
if __name__=='__main__':
 for name,src in zip(['A','B'],sys.argv[1:]):build(src,name)
 if len(sys.argv)==3:
  a=ids(sys.argv[1],'A');b=ids(sys.argv[2],'B')
  assert a.is_unique and b.is_unique and not a.isin(b).any()
  print('No duplicate or shared eligible IDs')
