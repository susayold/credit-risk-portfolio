from pathlib import Path
import sys, gzip,json
sys.path.insert(0,str(Path('../10').resolve()))
from run import make,prev
from efficient import *
from price_search import check
from independent import check as expand,F
def prices():
    doc=json.loads(gzip.open('results/subset8.json.gz').read())
    ds=doc['schedules']
    p=[expand(8,s,[d],[F(1)]) for d,s in zip(ds,doc['known'])]
    assert expand(8,doc['common'],ds,p)==check(doc)==F(21848,18311)
    print('Verified twice',check(doc),len(ds)*256)
    pd.DataFrame(dict(delay=[''.join(map(str,d)) for d in ds],V=list(map(str,p)))).to_csv('results/schedules.csv',index=False)
def panels():
    rows=[];traces=[]
    for name,g in pd.read_csv('../10/data/panels.csv').groupby('panel'):
        start=90 if name=='CFPB' else 96
        base,prop=make(g.y.values,g.d.values,start)
        x=g.iloc[start:];d=x.d.values;y=x.y.values
        for B in [1,5,10,25]:
            z=(y-base)*np.where(prop>=base,1.,-1.)/B
            D=np.minimum(abs(prop-base)/B,25)
            E=prev.experts(D,z,d,12)
            a,r,tr=simulate(E,z,d,12,13)
            rows.append(dict(panel=name,beta=B,method='gd12',mae=B*abs(a-z).mean(),down=B*prev.harm(a,z).mean(),peak=B*prev.harm(a,z).max(),**r))
            traces.append(tr.assign(panel=name,date=x.date.values,beta=B))
    pd.concat(traces).to_csv('results/trace.csv.gz',index=False,compression={'method':'gzip','mtime':0},float_format='%.11g')
    old=pd.read_csv('../10/results/metrics.csv')
    out=pd.concat([old[old.method.isin(['gd10','adaptive','cap','equal','zero'])],pd.DataFrame(rows)])[list(rows[0])].sort_values(['panel','beta','method'])
    out.to_csv('results/comparison.csv',index=False,float_format='%.11g')
    print(out[out.beta==1][['panel','method','mae','down','skips','prefix']].to_string(index=False))
def stress():
    rng=np.random.default_rng(1212);rows=[]
    for T in (1,9,64,117):
        for K in (2,3,7,16,64,129):
            for h in (0,.5,5,T):
                for mode in ('fast','none','mixed'):
                    d={'fast':np.ones(T,int),'none':np.full(T,T),'mixed':rng.zipf(1.65,T).clip(1,T)}[mode]
                    z=rng.choice([0.,4.],T)
                    E=rng.random((T,K))
                    if h>=1:
                        E[::2]=0;E[1::2]*=2
                    a,r,tr=simulate(E,z,d,h,2)
                    cut=T//2
                    late=np.arange(T)+d>cut
                    dd=d.copy();dd[late]=T+1;zz=z.copy();zz[late]=4-z[late]
                    aa,_,_=simulate(E,zz,dd,h,2)
                    assert np.array_equal(a[:cut+1],aa[:cut+1])
                    rows.append(dict(T=T,K=K,h=h,mode=mode,**r))
    df=pd.DataFrame(rows);print(len(df),df.prefix.max(),(df.gap/df.tolerance).max(),df.fw.sum())
    df.to_csv('results/stress.csv',index=False,float_format='%.11g')
if __name__=='__main__':prices();panels();stress()
