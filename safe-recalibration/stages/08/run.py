from variable import *
def one(n,k,ds,start,B):
 b,p,y=forecasts(n,k,ds,start)
 d=ds[start:];z=(y-b)*np.where(p>=b,1.,-1.)/B;D=np.minimum(abs(p-b)/B,25)
 E=experts(D,z,d,12)
 return b,p,y,d,z,E
def run():
 rows=[];logs=[];boots=[];fore=[];sensitivity=[]
 for name in ['SBA','LC']:
  n,k,mo=prepare(name);start=60
  for sched,ds in schedules(name,len(n)).items():
   for B in [1,5,10,25]:
    b,p,y,d,z,E=one(n,k,ds,start,B)
    for e in E.T:check(e,z,d,12)
    preds={'zero':E[:,0],'cap':E[:,1],'greedy':E[:,2],'equal':E.mean(1)}
    info={}
    for mode in ['early','block','clip']:
     preds[mode],info[mode],tr=simulate(E,z,d,mode=mode,verify=True)
     if mode=='early':
      logs.append(tr.assign(dataset=name,schedule=sched,beta=B,month=mo[start:]))
    # wait for all older labels at controller only. Experts and source forecasts as for early.
    fifo=np.maximum.accumulate(np.arange(len(d))+d)-np.arange(len(d))
    preds['fifo'],_,_=simulate(E,z,fifo)
    if B==1:
     fore.append(pd.DataFrame(dict(dataset=name,schedule=sched,month=mo[start:],loans=n[start:].sum(1),hits=k[start:].sum(1),base=b,proposal=p,y=y,delay=d)))
    for key,a in preds.items():
     checkval=check(a,z,d)
     l=abs(z-a)*B;h=harm(a,z)*B
     rows.append(dict(dataset=name,schedule=sched,beta=B,method=key,T=len(d),mae=l.mean(),down=h.mean(),peak=h.max(),prefix=checkval,**info.get(key,{})))
    if B==1 and sched=='variable':
     rng=np.random.default_rng(809);T=len(d)
     for length in [12,24]:
      ix=(rng.integers(T,size=(10000,(T+length-1)//length,1))+np.arange(length))%T
      ix=ix.reshape(10000,-1)[:,:T]
      for key in ['equal','cap','greedy','zero','fifo']:
       for metric,fn in [('mae',lambda a:abs(z-a)),('down',lambda a:harm(a,z))]:
        diff=fn(preds['early'])-fn(preds[key])
        lo,hi=np.quantile(diff[ix].mean(1),[.025,.975])
        boots.append(dict(block=length,comparison=key,metric=metric,delta=diff.mean(),lo=lo,hi=hi))
    if B==1:
     for t in sorted(set([0,len(d)//3,2*len(d)//3,len(d)-1])):
      k2=k.copy();k2[start+t]=n[start+t]-k[start+t]
      u,v,_,_,z2,E2=one(n,k2,ds,start,B)
      a2,_,_=simulate(E2,z2,d)
      end=min(len(d),t+d[t])
      for x,x2 in [(b,u),(p,v),(E,E2),(preds['early'],a2)]:np.testing.assert_allclose(x[:end],x2[:end],rtol=0,atol=1e-8)
      sensitivity.append(dict(dataset=name,schedule=sched,changed=t,checked=end))
 out=Path('results')
 for file,df in [('metrics',pd.DataFrame(rows)),('actions',pd.concat(logs)),('forecasts',pd.concat(fore)),('bootstrap',pd.DataFrame(boots)),('causality',pd.DataFrame(sensitivity))]:
  df.to_csv(out/(file+'.csv'),index=False)
 print(pd.DataFrame(rows)[:8].to_string(index=False))
if __name__=='__main__':run()
