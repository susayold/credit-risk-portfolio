from control import *
out=Path('results');out.mkdir(exist_ok=True)
def data(name):
    g=pd.read_csv('../08/data/'+name+'.csv')
    return g.n.values.reshape(-1,4),g.hits.values.reshape(-1,4),g.month.unique()
def scenarios(name,n):
    ds=prev.schedules(name,n)
    if name=='SBA':
        t=np.arange(n)-60
        ds.update(sparse=np.where((t>=0)&(t%20==0),180,13),burst=np.where((t>=0)&(t<12),180,13))
    return ds
def run():
    rows=[];schedules=[];diagnostics=[];pairs=[];forecasts=[]
    for name in ['SBA','LC']:
        n,k,months=data(name)
        for schedule,ds in scenarios(name,len(n)).items():
            base,proposal,truth=prev.forecasts(n,k,ds,60);d=ds[60:];T=len(d)
            cover,g=geometry(d);_,hist,oracle=timeout(d)
            forecast=pd.DataFrame(dict(dataset=name,schedule=schedule,month=months[60:],d=d,base=base,proposal=proposal,truth=truth))
            forecasts.append(forecast)
            schedules.append(dict(dataset=name,schedule=schedule,T=T,**g,S=hist[:,1].sum(),rootS=np.sqrt(hist[:,1].sum()+T),trim_oracle=oracle,expired=hist[-1,3],W=hist[-1,0],peak=hist[:,1].max(),peak_live=hist[:,2].max()))
            for B in [1,5,10,25]:
                z=(truth-base)*np.where(proposal>=base,1.,-1.)/B;D=np.minimum(abs(proposal-base)/B,25)
                E=prev.experts(D,z,d,12)
                for e in E.T:prev.check(e,z,d,12)
                actions={'zero':E[:,0],'cap':E[:,1],'equal':E.mean(1),'gd8':prev.simulate(E,z,d,verify=True)[0]}
                info={}
                for mode in ['schedule','adaptive','keep']:
                    a,r,tr=control(E,z,d,12,13,mode,cover if mode=='schedule' else None)
                    actions[mode]=a;info[mode]=r
                    if mode=='adaptive':
                        np.testing.assert_array_equal(tr[['W','pending','tracked','expired']].values,hist)
                    if B==1:diagnostics.append(tr.assign(dataset=name,schedule=schedule,beta=B,month=months[60:],method=mode))
                for key,a in actions.items():
                    loss=abs(a-z);down=prev.harm(a,z)
                    s=dict(prefix=prev.check(a,z,d),regret=loss.sum()-abs(E-z[:,None]).sum(0).min());s.update(info.get(key,{}))
                    rows.append(dict(dataset=name,schedule=schedule,beta=B,method=key,T=T,mae=B*loss.mean(),down=B*down.mean(),peak=B*down.max(),**s))
                if B==1 and name=='SBA':
                    rng=np.random.default_rng(9028)
                    for size in (12,24):
                        ix=(rng.integers(T,size=(10000,(T+size-1)//size,1))+np.arange(size))%T
                        ix=ix.reshape(10000,-1)[:,:T]
                        for key in ['keep','gd8','equal','schedule']:
                            for metric,fn in [('mae',lambda x:abs(x-z)),('down',lambda x:prev.harm(x,z))]:
                                diff=fn(actions['adaptive'])-fn(actions[key])
                                lo,hi=np.quantile(diff[ix].mean(1),[.025,.975])
                                pairs.append(dict(schedule=schedule,block=size,comparison=key,metric=metric,delta=diff.mean(),lo=lo,hi=hi))
            print(schedule,round(g['gamma_lo'],5),hist[-1,:],flush=True)
    for key,t in [('metrics',pd.DataFrame(rows)),('schedules',pd.DataFrame(schedules)),('bootstrap',pd.DataFrame(pairs)),('trace',pd.concat(diagnostics)),('inputs',pd.concat(forecasts))]:
        t.to_csv(out/(key+'.csv'),index=False)
if __name__=='__main__':run()
