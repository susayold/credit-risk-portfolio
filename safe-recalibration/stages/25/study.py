"""Untimed paired ablations on new streams. Reproducible with Python 3.12."""
from pathlib import Path
from fractions import Fraction as F
from random import Random
from statistics import mean,median
import csv,sys,hashlib,importlib.util
import policy
P=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('old',P/'../24/policy.py')
old=importlib.util.module_from_spec(sp);sp.loader.exec_module(old)
MODES=('floor','nearest','fine','adaptive')
def data(seed,calendar,law):
    n=96; rng=Random(seed); delay=Random(100000+seed)
    X=[];Z=[];ev=[[] for i in range(n)]
    for i in range(n):
        X.append([F(rng.randrange(1,97),97),F(rng.randrange(1,127),127),F(1),F(5,2) if i%4==3 else F(0)])
        u=rng.randrange(1,997)
        z={'favorable':F(5,2),'unfavorable':F(0),'continuous':F(3*u,1994),'mixed':F(0) if u<400 else F(5,2)}[law]
        Z.append(z)
        t={'immediate':i+1,'batch':8*(i//8+1),'censored':n if i%3==0 else i+1,'random':i+delay.randint(1,16)}[calendar]
        if t<n:ev[t].append((i,z))
    return X,Z,ev
def trial(X,Z,E,mode):
    model=(old if mode=='floor' else policy).BitPolicy(4,36,F(1,2),96)
    if mode!='floor':model.rounding=mode
    A=[];cash=F(0);err=F(0);peak=0;extra=0
    gains=[F(0)]*4;g=F(0);ideal_errors=[]
    for i,(x,z,ev) in enumerate(zip(X,Z,E)):
        for j,v in ev:cash+=max(0,abs(v-A[j])-abs(v))-A[j]
        a=model.update(x,ev)
        if mode=='floor':
            _,alpha,u=model.info
            ideal=max(F(0),(1-model.e*alpha/2)*u-4*model.p) if model.live[i][4] else F(0)
        else:ideal=model.ideal
        assert abs(a-ideal)<=F(1,model.S)
        # Check signed cumulative rounding error, without accumulating huge exact denominators.
        err+=round((a-ideal)*10**12)
        peak=max(peak,abs(err));extra+=int(model.S%a.denominator!=0)
        if mode=='adaptive':assert peak/1e12<=float(F(1,3*model.S)+F(i+1,4*model.S*model.P))+1e-9
        A.append(a);cash+=a
        assert 0<=a<=max(x) and cash<=model.cash<=i+1
        g+=abs(z)-abs(z-a)
        for j,v in enumerate(x):gains[j]+=abs(z)-abs(z-v)
    return [round(float(max(gains)-g),10),round(float(err/10**12),10),round(float(peak/10**12),10),extra,max(max(a.numerator.bit_length(),a.denominator.bit_length()) for a in A),hashlib.sha256(str(A).encode()).hexdigest()]
def summarize(rows,out):
    with (out/'holdout_summary.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('subset baseline count mean_regret_base mean_regret_adapt mean_delta median_delta better equal worse min_delta max_delta mean_peak_base mean_peak_adapt'.split())
        for group in ['all','favorable','unfavorable','continuous','mixed','immediate','batch','censored','random']:
            for base in MODES[:-1]:
                pairs=[(d[base],d['adaptive']) for key,d in rows.items() if group=='all' or group in key]
                delta=[round(y[0]-x[0],10) for x,y in pairs]
                w.writerow([group,base,len(pairs),*[round(v,9) for v in (mean(x[0] for x,y in pairs),mean(y[0] for x,y in pairs),mean(delta),median(delta))],sum(t<0 for t in delta),delta.count(0),sum(t>0 for t in delta),min(delta),max(delta),*[round(mean(pair[j][2] for pair in pairs),9) for j in range(2)]])
if __name__=='__main__':
    out=Path(sys.argv[1]);rows={}
    with (out/'holdout.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed calendar law variant regret signed_error peak_signed_error midpoint_uses bits digest'.split())
        for seed in range(25000,25016):
            for cal in ('immediate','batch','censored','random'):
                for law in ('favorable','unfavorable','continuous','mixed'):
                    key=(seed,cal,law);d=rows[key]={};X,Z,E=data(*key)
                    for mode in MODES:
                        r=d[mode]=trial(X,Z,E,mode)
                        w.writerow([*key,mode,*r])
                    f.flush()
    summarize(rows,out)
    print('Holdout streams',len(rows))
