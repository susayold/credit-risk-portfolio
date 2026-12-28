"""Resimulation, common-history audit and independent policy runs."""
from anytime import Stream,Ledger
from reference import Reference
import sys
sys.path[:0]=['../10','../12']
from run import make,prev
from efficient import Causal
import pandas as pd
import numpy as np
from math import sqrt

def events(z,d):
    r=[[] for _ in z]
    for i,delay in enumerate(d):
        if i+delay<len(r):r[i+delay].append((i,z[i]))
    return r

def run(E,z,d,m,h,fixed=False,cross=False,local=True):
    T,K=E.shape
    policy=Causal(K,T,m,h) if fixed else Stream(K,m,h,local)
    if cross:
        ref=Reference(K,m,h,T if fixed else None,local)
        own=Reference(K,m,h,T if fixed else None,local)
    out=[]
    for t,(x,release) in enumerate(zip(E,events(z,d))):
        if fixed:
            a,w,C,*_=policy.issue(x,release)
            r=policy.logs[-1].copy()
            r.update(action=a,steps=r['fw']+r['warm'],scaled=r['gap']*sqrt(T),ratio=sum(policy.cash)/(t+1))
        else:
            a,r=policy.update(x,release);w=policy.w;C=policy.C
        if cross:
            ref.prepare(x,release)
            aa,gap=ref.commit(w)
            errors=[abs(aa-a),abs(gap-r['gap']),abs(ref.theta-r['theta']),
                    np.max(abs(C-ref.accounts[-1])),abs((ref.charge+aa)/(t+1)-r['ratio'])]
            assert ref.future==policy.play and max(errors)<1e-6,(errors,t)
            own.prepare(x,release)
            u=own.select()
            b,g=own.commit(u)
            r.update(error=max(errors),alt=b,alt_gap=g/own.tol,diff=abs(a-b))
        out.append(r)
    tr=pd.DataFrame(out)
    assert tr.ratio.max()<=1+1e-6 and tr.scaled.max()<=1+1e-6
    a=tr.action.values
    def regret(a):return abs(a-z).sum()-abs(E-z[:,None]).sum(0).min()
    row=dict(T=T,K=K,h=h,version='fixed' if fixed else 'anytime',
             regret=regret(a),spent=tr.ratio.max(),idle=T-int(tr.play.sum()),
             steps=tr.steps.sum(),scaled=tr.scaled.max())
    if not fixed:row['merges']=policy.past_merges+policy.ledger.merges
    if cross:row.update(max_error=tr.error.max(),alt_regret=regret(tr.alt.values),
                         alt_scaled=tr.alt_gap.max(),mean_diff=tr['diff'].mean(),max_diff=tr['diff'].max())
    return tr,row

def write(rows,name):
    df=pd.DataFrame(rows)
    df.to_csv('results/'+name+'.csv',index=False,float_format='%.12g')
    return df

def synthetic(local=True):
    rng=np.random.default_rng(1313)
    rows=[]
    for T in [1,7,23,48]:
        for K in [2,3,8,17]:
            for h in [0,.75,6,T+1]:
                for mode,d in [('fast',np.ones(T,int)),('none',np.full(T,T)),
                            ('burst',rng.zipf(1.5,T).clip(1,T))]:
                    E=rng.random((T,K))
                    if h>=1:E[0::2]=0;E[1::2]*=2
                    z=rng.choice([-1.,0.,.35,2.],T)
                    for fixed in [False,True]:
                        tr,r=run(E,z,d,2,h,fixed,True,local)
                        if not fixed:
                            cut=T//2+1
                            zz=z.copy();dd=d.copy()
                            late=dd+np.arange(T)>=cut
                            zz[late]=-10;dd[late]=3*T
                            prefix,_=run(E[:cut],zz[:cut],dd[:cut],2,h,local=local)
                            assert np.array_equal(prefix.action.values,tr.action.values[:cut])
                            assert np.array_equal(prefix.theta.values,tr.theta.values[:cut])
                        rows.append(dict(mode=mode,**r))
    df=write(rows,'crosscheck' if local else 'first_crosscheck')
    print(df.groupby('version')[['max_error','scaled','alt_scaled','max_diff','spent']].max())

def panels(local=True):
    rows=[];traces=[]
    old=pd.read_csv('../12/results/comparison.csv')
    for name,g in pd.read_csv('../10/data/panels.csv').groupby('panel'):
        start=90 if name=='CFPB' else 96
        base,prop=make(g.y.values,g.d.values,start)
        x=g.iloc[start:];d=x.d.values;y=x.y.values
        for B in [1,5,10,25]:
            z=(y-base)*np.where(prop>=base,1.,-1.)/B
            D=np.minimum(abs(prop-base)/B,25)
            E=prev.experts(D,z,d,12)
            tr,r=run(E,z,d,13,12,local=local)
            a=tr.action.values
            oldrow=old[(old.panel==name)&(old.beta==B)&(old.method=='gd12')].iloc[0]
            rows.append(dict(panel=name,beta=B,mae12=oldrow.mae,mae13=B*abs(a-z).mean(),
                 down12=oldrow.down,down13=B*prev.harm(a,z).mean(),peak13=B*prev.harm(a,z).max(),**r))
            traces.append(tr.assign(panel=name,beta=B,date=x.date.values))
    df=write(rows,'panels' if local else 'first');print(df[df.beta==1].to_string(index=False))
    pd.concat(traces).to_csv('results/trace.csv.gz' if local else 'results/first_trace.csv.gz',index=False,float_format='%.11g',
                           compression={'method':'gzip','mtime':0})
if __name__=='__main__':
    for local in (False,True):panels(local);synthetic(local)
