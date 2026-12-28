"""Independent pathwise checks. Does not call Correction.audit."""
from pathlib import Path
import sys,itertools
import numpy as np
import pandas as pd
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'10'))
from correction import Correction
def test(d,y):
    n=len(d);f=Correction(1);errors=[];V=[];arr=np.arange(n)+d
    for t in range(n):
        for i in np.where(arr==t)[0]:f.settle(i,np.array([errors[i]]))
        v=f.choose(t,np.ones(1))[0];V.append(v)
        errors.append(y[t]-float(v>0))
    e=np.array(errors)
    worst=0;slack=np.inf
    for k in range(1,n+1):
        v=np.r_[V[:k],e[:k].sum()]
        dv=np.diff(v)
        # reconstruct coefficients from scratch, inclusive final transition
        rho=[];known=[];active=[]
        for t in range(k):
            R=sum(e[i] for i in range(t) if arr[i]<=t)
            h=sum((v[t]-v[i])/np.sqrt(1+(dv[i:t]**2).sum()+(v[t]-v[i])**2)
                  for i in range(t) if arr[i]>t)
            known.append(R);active.append(h);rho.append(v[t]-R-h)
        worst=max(worst,np.linalg.norm(rho))
        assert np.max(e[:k]*v[:-1])<=1e-11
        mid=sum(e[i]*(v[min(k,arr[i])]-v[i]) for i in range(k))
        assert abs(v[-1]**2-v[:-1]@e[:k]-mid-np.dot(known,dv))<1e-8
        inc=sum(np.linalg.norm(dv[i:min(k,arr[i])]) for i in range(k))
        assert mid<=k+3*inc+np.dot(active,dv)+1e-8
        slack=min(slack,k+3*inc+np.linalg.norm(rho)*np.linalg.norm(dv)-(v[-1]**2+dv@dv)/2)
    assert worst<1e-8 and slack>=-1e-8
    return worst,slack
def main():
    rows=[]
    for n in range(1,6):
        tests=[]
        for d in itertools.product(*(range(1,n-i+1) for i in range(n))):
            for y in itertools.product([0,1],repeat=n):tests.append(test(np.array(d),y))
        rows.append(dict(T=n,paths=len(tests),prefixes=n*len(tests),worst_rho=max(t[0] for t in tests),min_slack=min(t[1] for t in tests)))
    pd.DataFrame(rows).to_csv('results/audit.csv',index=False)
    # A scalar history with non-unique roots. Two unresolved binary widths and zero feedback.
    roots=np.array([-np.sqrt(1.5),0.,np.sqrt(1.5)])
    assert np.max(abs(roots-2*roots/np.sqrt(1+2*roots**2)))<1e-12
    # Reassess GD10 empirical claims from archived output.
    data=pd.read_csv('../10/results/metrics.csv')
    assert len(data)==84 and data.prefix.max()<=1+1e-7
    x=data[data.beta==1].pivot(index='panel',columns='method',values=['mae','down'])
    pd.DataFrame({k:x[k]['gd10']-x[k]['adaptive'] for k in ['mae','down']}).to_csv('results/replay.csv')
    print(pd.DataFrame(rows))
if __name__=='__main__':main()
