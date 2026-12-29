"""Stage 28 paired measurements, never reuse wall times to test equality."""
import sys,time,platform,csv
from pathlib import Path
from statistics import mean,median
from math import isqrt
from exact import Rational,Q,gain
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'27'))
from run import data,digest,Anchored

def paths():
    for n in (16,64,144):
        for seed in range(2801,2804):
            for cal in ('next','hidden','batch','censored'):
                yield n,isqrt(n),seed,cal,data(n,seed,cal)
    for n in (64,128,256):
        for cal in ('none','lag'):
            x,z,_=data(n,2804,'next')
            e=[[] for i in range(n)]
            if cal=='lag':
                for i in range(n//2):e[i+n//2].append((i,z[i]))
            yield n,isqrt(n),2804,cal,(x,z,e)

def trial(h,name,X,Z,E):
    a=Anchored(4,h,3) if name=='real27' else Rational(4,h,3,name=='queue')
    act=[];spent=Q();elapsed=0
    for i,(x,ev) in enumerate(zip(X,E)):
        tick=time.perf_counter_ns();v=a.update(x,ev);elapsed+=time.perf_counter_ns()-tick
        for j,r in ev:spent+=max(0,-gain(act[j],r))-act[j]
        spent+=v;act.append(v)
        assert 0<=v<=max(x) and spent<=i+1
        assert spent==(a.cash.c if name=='real27' else a.cash)
    reg=max(sum(gain(x[j],r) for x,r in zip(X,Z)) for j in range(4))-sum(gain(x,r) for x,r in zip(act,Z))
    row=[digest(act),round(float(reg),10),0,elapsed]
    if name=='real27':return row+['']*5
    return row+[a.steps,a.grad_terms,a.ep.visits+a.cp.visits,a.ep.changes+a.cp.changes,a.max_bits]

def collect(p):
    with (p/'runs.csv').open('x') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('T h seed calendar variant inputs actions regret bad ns sweeps terms visits changes state_bits'.split())
        for j,(n,h,seed,cal,signals) in enumerate(paths()):
            order=['queue','scan','real27'];i=j%3
            for v in order[i:]+order[:i]:
                r=trial(h,v,*signals)
                w.writerow([n,h,seed,cal,v,digest(signals),*r]);f.flush()
            if j%4==3 or j>=36: print(n,seed,cal,flush=True)
    (p/'machine.txt').write_text(platform.python_version()+' '+platform.system()+' '+next(l.split(':')[-1].strip() for l in open('/proc/cpuinfo') if 'model name' in l)+'\n')
def summary(src,p):
    rows=list(csv.DictReader(open(src/'runs.csv')))
    assert len(rows)==126 and all(x['bad']=='0' for x in rows)
    with open(p/'summary.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('T panel pairs mean_regret_q mean_regret_real27 q_lower q_tied q_higher med_ms_queue med_ms_scan med_ms_real27 med_scan_over_queue max_state_bits'.split())
        for n in (16,64,128,144,256):
            for cal in ('common','none','lag'):
                block={}
                for x in rows:
                    if int(x['T'])!=n:continue
                    if (x['calendar'] if x['calendar'] in ('none','lag') else 'common')!=cal:continue
                    block.setdefault((x['seed'],x['calendar']),{})[x['variant']]=x
                if not block:continue
                A,B,C=([t[v] for t in block.values()] for v in ('queue','scan','real27'))
                for a,b,c in zip(A,B,C):
                    assert a['inputs']==b['inputs']==c['inputs']
                    assert all(a[k]==b[k] for k in ('actions','regret','sweeps','state_bits'))
                differences=[float(a['regret'])-float(c['regret']) for a,c in zip(A,C)]
                w.writerow([n,cal,len(A),*[round(mean(float(x['regret']) for x in v),6) for v in (A,C)],sum(d<0 for d in differences),differences.count(0),sum(d>0 for d in differences),*[round(median(int(r['ns']) for r in v)/1e6,3) for v in (A,B,C)],round(median(int(b['ns'])/int(a['ns']) for a,b in zip(A,B)),5),max(int(a['state_bits']) for a in A)])
    print(len(rows),'runs',sum(int(r['T']) for r in rows),'actions')
if __name__=='__main__':
    p=Path(sys.argv[2]);p.mkdir(exist_ok=True)
    if sys.argv[1]=='collect':collect(p);summary(p,p)
    elif sys.argv[1]=='summary':summary(base/'measurements',p)
    else:
        for a,(n,h,seed,cal,d) in zip(range(42),paths()):
            rec=[r for r in csv.DictReader(open(base/'measurements/runs.csv')) if r['T']==str(n) and r['seed']==str(seed) and r['calendar']==cal]
            assert len(rec)==3
            for r in rec:
                z=trial(h,r['variant'],*d)
                assert digest(d)==r['inputs']
                assert all(str(x)==r[k] for x,k in zip(z,list(r)[6:]) if k!='ns')
        print('All 126 action digests and non-time fields matched.')
