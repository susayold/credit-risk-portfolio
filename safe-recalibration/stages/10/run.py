from controller import *
from control import control
from geometry import geometry
def make(y,d,start):
    idx=np.arange(len(d));f=[]
    for i in idx[start:]:
        live=idx[idx+d<=i]
        assert len(live)>0 and max(live)<i
        f.append([np.mean(y[live[-j:]]) for j in [24,6]])
    return np.array(f).T
def main():
    rows=[];meta=[];traces=[];boots=[]
    for name,g in pd.read_csv('data/panels.csv').groupby('panel'):
        start=90 if name=='CFPB' else 96
        base,prop=make(g.y.values,g.d.values,start)
        x=g.iloc[start:];d=x.d.values;y=x.y.values;T=len(x)
        _,geom=geometry(d)
        idx=np.arange(T);tau=idx+d
        b=np.array([np.sum((idx<t)&(tau>t)) for t in idx])
        meta.append(dict(panel=name,start=x.date.iloc[0],end=x.date.iloc[-1],T=T,n=x.n.sum(),mean_d=d.mean(),min_d=d.min(),max_d=d.max(),miss=(tau>=T).sum(),S=b.sum(),peak=b.max(),distinct=len(set(d)),reorder=sum(np.any(tau[:i]>tau[i]) for i in idx),**geom))
        print(meta[-1],flush=True)
        for B in [1,5,10,25]:
            z=(y-base)*np.where(prop>=base,1.,-1.)/B;D=np.minimum(abs(prop-base)/B,25)
            E=prev.experts(D,z,d,12)
            for e in E.T:prev.check(e,z,d,12)
            actions={'zero':E[:,0],'cap':E[:,1],'equal':E.mean(1),'gd8':prev.simulate(E,z,d,verify=True)[0]}
            info={}
            for key in ['adaptive','keep','gd10']:
                if key=='gd10':a,r,tr=run_control(E,z,d,audit=True)
                else:a,r,tr=control(E,z,d,12,13,key)
                actions[key]=a;info[key]=r
                if B==1:traces.append(tr[['room','u','a','v','pending','in_block']].assign(panel=name,date=x.date.values,method=key,base=base,proposal=prop,y=y))
            for key,a in actions.items():
                loss=abs(a-z);harm=prev.harm(a,z)
                r=dict(prefix=prev.check(a,z,d),regret=loss.sum()-abs(E-z[:,None]).sum(0).min())
                r.update(info.get(key,{}))
                rows.append(dict(panel=name,beta=B,method=key,mae=B*loss.mean(),down=B*harm.mean(),peak=B*harm.max(),**r))
            if B==1:
                rng=np.random.default_rng(1010)
                for block in [12,36]:
                    ind=(rng.integers(0,T,(10000,(T+block-1)//block,1))+np.arange(block))%T
                    ind=ind.reshape(10000,-1)[:,:T]
                    for key in ['adaptive','keep','gd8','equal','cap']:
                        for var,fn in [('mae',lambda a:abs(a-z)),('down',lambda a:prev.harm(a,z))]:
                            diff=fn(actions['gd10'])-fn(actions[key])
                            lo,hi=np.quantile(diff[ind].mean(1),[.025,.975])
                            boots.append(dict(panel=name,block=block,reference=key,metric=var,delta=diff.mean(),lo=lo,hi=hi))
    for f,r in [('metrics',rows),('panels',meta),('bootstrap',boots),('trace',pd.concat(traces))]:
        pd.DataFrame(r).to_csv('results/'+f+'.csv',index=False)
if __name__=='__main__':main()
