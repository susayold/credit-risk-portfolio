"""Paired synthetic runs. No future outcomes enter the original decisions."""
import csv,sys,time,hashlib,random,json,platform,importlib.util
from math import isqrt
from fractions import Fraction as Q
from pathlib import Path
from statistics import median,mean
from controllers import Entropy,Event
base=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('previous',base/'../25/policy.py')
previous=importlib.util.module_from_spec(sp);sp.loader.exec_module(previous)
def data(n,seed,cal):
    rng=random.Random(seed);dl=random.Random(seed+30000)
    X=[];Z=[];ev=[[] for _ in range(n)]
    for t in range(n):
        X.append([Q(0),Q(1),Q(rng.randrange(1,17),17),Q(3 if t%4==3 else 0)])
        Z.append(rng.choice([Q(0),Q(0),Q(2,7),Q(1),Q(2),Q(3)]))
        r={'next':t+1,'batch':8*(t//8+1),'hidden':t+dl.randint(1,16),'censored':n if t%3==0 else t+1}[cal]
        if r<n:ev[r].append((t,Z[t]))
    return X,Z,ev
def make(v,n,h):
    if v=='single':return Event(4,h,3,n,True)
    if v=='prefix':return Event(4,h,3,n,False)
    if v=='entropy':return Entropy(4,h,3)
    if v=='rational':return previous.BitPolicy(4,h,1,n)
    if v=='anytime':return previous.BitAnytime(4,h,1)
    raise ValueError(v)
def digest(s):return hashlib.sha256(repr(s).encode()).hexdigest()
def trial(v,X,Z,E):
    n=len(X);h=isqrt(n);a=make(v,n,h)
    actions=[];wall=cpu=0;errors=0;cash=Q(0);excess=Q(0)
    for x,ev in zip(X,E):
        t=time.process_time_ns();u=time.perf_counter_ns()
        y=a.update(x,ev)
        wall+=time.perf_counter_ns()-u;cpu+=time.process_time_ns()-t
        actions.append(y)
    if isinstance(a,Event):a.complete_for_audit(Z)
    def g(x,z):return abs(z)-abs(z-x)
    seen=[Q(0)]*4;score=Q(0);bal=[Q(0)]*4
    pending=Q(0);rawbad=0
    for i,(x,z,ev,y) in enumerate(zip(X,Z,E,actions)):
        for j,r in ev:
            cash+=max(0,-g(actions[j],r))-actions[j]
            if hasattr(a,'proposals'):
                p=a.proposals[j];pending+=max(0,-g(p,r))-p
        if hasattr(a,'proposals'):
            pending+=a.proposals[i];excess=max(excess,pending-i-1);rawbad+=int(pending>i+1)
        cash+=y;errors+=int(cash>i+1 or y<0 or y>max(x));score+=g(y,z)
        for j,b in enumerate(x):
            bal[j]=min(h,bal[j]+1-b);assert bal[j]>=0
            seen[j]+=g(b,z)
    assert not errors
    if isinstance(a,Event):
        assert float(excess)<=a.J+3*a.drift+1e-7
        proposal_regret=max(seen)-sum(g(p,z) for p,z in zip(a.proposals,Z))
        assert float(proposal_regret)<=a.scale*max(a.reg)+3*a.drift+1e-7
    return [round(float(max(seen)-score),10),errors,rawbad if hasattr(a,'proposals') else '',round(float(excess),8) if hasattr(a,'proposals') else '',digest(actions),round(getattr(a,'drift',0),8),round(getattr(a,'maxcost',0),8),round(getattr(a,'maxerr',0),15),round(getattr(a,'maxgap',0),9),round(getattr(a.cash,'maxgap',0),9) if hasattr(a,'cash') else 0,wall,cpu]
def variants(n):return ['rational','prefix','single','entropy']+(['anytime'] if n<=64 else [])
def collect(p):
    p.mkdir(exist_ok=True)
    with open(p/'runs.csv','x') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('T seed release variant order inputs regret violations raw_bad raw_excess actions drift max_encoded_increment fixedpoint_gap simplex_gap scalar_gap wall_ns cpu_ns'.split())
        for n in (16,64,144,256):
            for seed in range(2600,2606):
                for i,cal in enumerate(('next','batch','hidden','censored')):
                    D=data(n,seed,cal);vs=variants(n);j=(seed+i)%len(vs)
                    for rank,v in enumerate(vs[j:]+vs[:j]):
                        w.writerow([n,seed,cal,v,rank,digest(D),*trial(v,*D)]);f.flush()
            print(n,'done',flush=True)
    (p/'machine.json').write_text(json.dumps({'python':platform.python_version(),'system':platform.system(),'cpu':next(l.split(':')[-1].strip() for l in open('/proc/cpuinfo') if 'model name' in l),'order':'rotating, sequential, single process'},indent=2)+'\n')
def report(src,p):
    rows=list(csv.DictReader(open(src/'runs.csv')))
    by={tuple(r[k] for k in ('T','seed','release','variant')):r for r in rows}
    assert len(rows)==len(by)==432 and all(r['violations']=='0' for r in rows)
    with open(p/'summary.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('T release variant n mean_regret median_regret median_ms paired_ms_ratio_vs_rational lower_regret equal_regret higher_regret'.split())
        for n in (16,64,144,256):
            for cal in ('all','next','batch','hidden','censored'):
                for v in variants(n):
                    sample=[r for r in rows if int(r['T'])==n and r['variant']==v and cal in ('all',r['release'])]
                    assert len(sample)==(24 if cal=='all' else 6)
                    ref=[by[str(n),r['seed'],r['release'],'rational'] for r in sample]
                    assert all(a['inputs']==b['inputs'] for a,b in zip(sample,ref))
                    regret=[float(a['regret']) for a in sample];delta=[a-float(b['regret']) for a,b in zip(regret,ref)]
                    ratio=[int(a['wall_ns'])/int(b['wall_ns']) for a,b in zip(sample,ref)]
                    w.writerow([n,cal,v,len(regret),*[round(x,7) for x in (mean(regret),median(regret),median(int(a['wall_ns']) for a in sample)/1e6,median(ratio))],sum(x<0 for x in delta),delta.count(0),sum(x>0 for x in delta)])
    print(len(rows),'runs',sum(int(r['T']) for r in rows),'decisions')
if __name__=='__main__':
    p=Path(sys.argv[2])
    if sys.argv[1]=='collect':collect(p);report(p,p)
    else:report(base/'measurements',p)
