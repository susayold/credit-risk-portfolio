from event27 import Event,Entropy,Epoch,Anchored,Q,gain
from bench import data,digest
import csv,sys,time,statistics,platform
from math import isqrt,sqrt,exp
from pathlib import Path

def blocks(L):
    X=[[0,0] for _ in range(L)]+[[0,1] for _ in range(2*L*L)]
    z=[0]*L+[1-i//L%2 for i in range(2*L*L)]
    arrivals=[[] for _ in X]
    for i in range(len(X)):
        t=i+1 if i<L else (i//L+1)*L
        if t<len(X):arrivals[t].append((i,z[i]))
    return X,z,arrivals

def run(v,X,Z,E,h):
    T=len(X);K=len(X[0])
    alg={'epoch':Epoch,'anchor':Anchored,'entropy':Entropy}.get(v)
    a=alg(K,h,3) if alg else Event(K,h,3,T,True)
    cash=Q(0);acts=[];ns=0;score=0
    for t,(x,z,ev) in enumerate(zip(X,Z,E)):
        tick=time.perf_counter_ns()
        y=a.update(x,ev)
        ns+=time.perf_counter_ns()-tick
        for i,r in ev:cash+=max(0,-gain(acts[i],r))-acts[i]
        cash+=y;acts.append(y)
        assert cash==a.cash.c<=t+1 and Q(0)<=y<=max(x)
        score+=gain(y,z)
    before=digest(acts)
    if v=='legacy':a.complete_for_audit(Z)
    elif v!='entropy':a.complete(Z)
    assert before==digest(acts)
    opt=max(sum(gain(x[j],z) for x,z in zip(X,Z)) for j in range(K))
    return float(opt-score),getattr(a,'drift',None),getattr(a,'gap',getattr(a,'maxerr',getattr(a,'maxgap',0))),before,ns

def scenarios():
    for l in (2,4,8,12,16):yield l,'blocks',0,blocks(l)
    for n in (16,64,144):
        for seed in range(2600,2606):
            for cal in ('next','batch','hidden','censored'):
                yield isqrt(n),cal,seed,data(n,seed,cal)

def collect(p):
    with (p/'runs.csv').open('x') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('T h calendar seed variant input_hash regret Dstar gap actions violations ns'.split())
        for rank,(h,cal,seed,inputs) in enumerate(scenarios()):
            T=len(inputs[0]);vs=['legacy','epoch','anchor','entropy'];j=rank%4
            for v in vs[j:]+vs[:j]:
                reg,d,g,ah,ns=run(v,*inputs,h)
                if cal=='blocks' and v=='legacy':
                    p1=1/(1+exp(-h/(32*sqrt(T))))
                    assert abs(reg-h*h*(p1-.5))<1e-8
                    assert abs(d-2*h*(h-1)*(p1-.5))<1e-8
                w.writerow([T,h,cal,seed,v,digest(inputs),round(reg,10),round(d,10) if d is not None else '',round(g,15),ah,0,ns]);f.flush()
            if cal=='blocks' or rank%12==0:print(T,cal,seed,flush=True)
    (p/'machine.txt').write_text(platform.python_version()+' '+platform.system()+' '+next(l.split(':')[-1].strip() for l in open('/proc/cpuinfo') if 'model name' in l)+'\n')

def report(src,out):
    a=list(csv.DictReader(open(src/'runs.csv')))
    assert len(a)==308 and all(int(r['violations'])==0 for r in a)
    for h,cal,seed,signals in scenarios():
        rows=[r for r in a if int(r['h'])==h and int(r['seed'])==seed and r['calendar']==cal]
        assert len(rows)==4 and all(r['input_hash']==digest(signals) for r in rows)
    with open(out/'summary.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('T panel variant n mean_regret median_ms mean_Dstar'.split())
        for n in sorted({int(r['T']) for r in a}):
            for v in ('legacy','epoch','anchor','entropy'):
                s=[r for r in a if int(r['T'])==n and r['variant']==v]
                w.writerow([n,'blocks' if s[0]['calendar']=='blocks' else 'gd26',v,len(s),round(statistics.mean(float(r['regret']) for r in s),7),round(statistics.median(int(r['ns']) for r in s)/1e6,5),round(statistics.mean(float(r['Dstar']) for r in s),6) if v!='entropy' else ''])
    print(len(a),'runs',sum(int(r['T']) for r in a),'decisions')
if __name__=='__main__':
    p=Path(sys.argv[2]);p.mkdir(exist_ok=True)
    if sys.argv[1]=='collect':collect(p);report(p,p)
    else:report(Path('measurements'),p)
