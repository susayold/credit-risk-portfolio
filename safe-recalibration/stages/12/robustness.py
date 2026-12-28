"""Matched inactivity baseline, paired circular resampling and a ledger torture test."""
from audit import *
from controller import run_control
def compare():
    rng=np.random.default_rng(12123);rows=[]
    for name,g in pd.read_csv('../10/data/panels.csv').groupby('panel'):
        start=90 if name=='CFPB' else 96
        base,prop=make(g.y.values,g.d.values,start)
        x=g.iloc[start:];d=x.d.values;y=x.y.values
        z=(y-base)*np.where(prop>=base,1.,-1.);T=len(z)
        E=prev.experts(np.minimum(abs(prop-base),25),z,d,12)
        gd10=run_control(E,z,d,audit=True)[0]
        a=simulate(E,z,d,12,13)[0]
        for block in (12,36):
            ind=(rng.integers(0,T,(10000,(T+block-1)//block,1))+np.arange(block))%T
            ind=ind.reshape(10000,-1)[:,:T]
            for ref,u in [('gd10',gd10),('muted26',np.where(np.arange(T)<26,0,gd10)),('cap',E[:,1])]:
                for metric,fun in [('mae',lambda v:abs(z-v)),('down',lambda v:prev.harm(v,z))]:
                    diff=fun(a)-fun(u)
                    lo,hi=np.quantile(diff[ind].mean(1),[.025,.975])
                    rows.append(dict(panel=name,reference=ref,metric=metric,block=block,delta=diff.mean(),lo=lo,hi=hi))
    df=pd.DataFrame(rows);df.to_csv('results/paired.csv',index=False,float_format='%.11g')
    print(df[(df.metric=='mae')&(df.block==12)])
def hostile():
    # Opposite phases spend two units every other round after earning one.
    # Force the controller to chase the spender. This is NOT its optimizer.
    import efficient as ef
    saved=ef.oracle
    try:
        rows=[]
        for T in (80,401):
            for lag in (1,3,17):
                step=iter(range(T))
                def adversary(*args):
                    w=np.eye(2)[next(step)%2]
                    return w,0,0,0,w*0
                ef.oracle=adversary
                E=np.tile([[2.,0.],[0.,2.]],(T//2+1,1))[:T];E[0]=0
                _,r,tr=simulate(E,np.zeros(T),np.full(T,lag),1,2,audit=False)
                assert tr.low.iloc[4:].sum()>0
                rows.append(dict(T=T,delay=lag,low_after_warm=int(tr.low.iloc[4:].sum()),starts=int((tr.play.diff()==1).sum()),prefix=r['prefix'],skips=r['skips']))
        print(rows)
        pd.DataFrame(rows).to_csv('results/hostile.csv',index=False)
    finally:ef.oracle=saved
if __name__=='__main__':hostile();compare()
