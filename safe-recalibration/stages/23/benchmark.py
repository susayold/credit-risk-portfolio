"""Paired update measurements. All inputs are fixed before decisions."""
from pathlib import Path
import sys,time,platform,subprocess,importlib.util,random,hashlib,resource,csv,json
from statistics import median
from fractions import Fraction as F
ROOT=Path(__file__).resolve().parent
CASES=[(32,m) for m in ['small','middle','large','anytime']]+[(64,'middle'),(128,'middle'),(256,'middle'),(64,'anytime'),(1024,'middle'),(128,'small'),(128,'large'),(128,'anytime'),(128,'rotating'),(128,'batch')]
SEEDS=range(1804,1810)
def data(T,mode,seed):
    rng=random.Random(seed)
    x=[[0.,1.,rng.randrange(9)/8,rng.randrange(9)/8] for _ in range(T)]
    z=[rng.choice([0.,1.,2.5]) for _ in range(T)]
    ev=[[] for _ in range(T)]
    for i in range(T):
        r=i+1+rng.randrange(4)
        if mode=='batch':r=(i//8+1)*8
        if r<T:ev[r].append((i,z[i]))
        if mode in ('rotating','batch'):
            x[i]=[2.5 if i>=2 and i%4==j else 0. for j in range(4)]
    return x,z,ev
def trial(T,mode,seed,v):
    path=ROOT/('../19/fast.py' if v==19 else '../22/policy.py')
    spec=importlib.util.spec_from_file_location('learner',path)
    lib=importlib.util.module_from_spec(spec);spec.loader.exec_module(lib)
    h=1 if mode=='small' else T if mode=='large' else 3*T//8
    model=lib.BitAnytime(4,h,.5) if mode=='anytime' else lib.BitPolicy(4,h,.5,T)
    x,z,ev=data(T,mode,seed)
    out=[];wall=cpu=0
    for i in range(T):
        a=time.process_time_ns();t=time.perf_counter_ns()
        action=model.update(x[i],ev[i])
        wall+=time.perf_counter_ns()-t;cpu+=time.process_time_ns()-a
        out.append(F(action))
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024
    gain=lambda a,b:abs(F(b))-abs(F(b)-a)
    # Worst-case reservation of all advice is feasible, so later refunds only help.
    bal=[F(0)]*4;cash=F(0);bad=0;bits=0
    scores=[F(0)]*4;score=F(0)
    for i,y in enumerate(out):
        for j,b in ev[i]:
            cash+=max(0,-gain(out[j],b))-out[j]
        cash+=y;bad+=int(cash>i+1 or y<0 or y>max(x[i]))
        bits=max(bits,y.numerator.bit_length(),y.denominator.bit_length())
        score+=gain(y,z[i])
        for j,vv in enumerate(x[i]):
            bal[j]=min(h,bal[j]+1-F(vv));assert bal[j]>=0
            scores[j]+=gain(F(vv),z[i])
    assert not bad
    return [round(wall/1e6,6),round(cpu/1e6,6),round(rss,3),bits,bad,round(float(max(scores)-score),8),
           hashlib.sha256(repr((x,z,ev)).encode()).hexdigest(),hashlib.sha256(str(out).encode()).hexdigest()]
def summarize(base,out):
    seen={}
    for r in csv.DictReader(open(ROOT/'../19/measurements/runs.csv')):
        if r['variant']=='gd19' and r['status']=='ok':seen[int(r['T']),r['mode'],int(r['seed'])]=r['sha256']
    prior=0;rows={}
    for r in csv.DictReader(open(base/'runs.csv')):
        n,m,s,v=int(r['T']),r['mode'],int(r['seed']),int(r['version'])
        assert r['violations']=='0' and (n,m,s,v) not in rows
        if v==19 and (n,m,s) in seen:
            assert r['actions']==seen[n,m,s];prior+=1
        rows[n,m,s,v]=r
    assert prior==27 and len(rows)==len(CASES)*len(SEEDS)*2
    with (out/'summary.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('T mode pairs ms19 ms22 median_time_ratio22_19 ratio_min ratio_max cpu_ratio faster22 equal_actions bits19 bits22 median_regret19 median_regret22 median_RSS19 median_RSS22'.split())
        for n,m in CASES:
            pairs=[(rows[n,m,s,19],rows[n,m,s,22]) for s in SEEDS]
            assert all(a['inputs']==b['inputs'] for a,b in pairs)
            eq=sum(a['actions']==b['actions'] for a,b in pairs)
            if m=='large':assert eq==len(pairs)
            def ratios(k):return [float(b[k])/float(a[k]) for a,b in pairs]
            def med(k):return [round(median(float(p[j][k]) for p in pairs),5) for j in (0,1)]
            rs=ratios('ms')
            w.writerow([n,m,len(pairs),*med('ms'),*[round(x,5) for x in (median(rs),min(rs),max(rs),median(ratios('cpu_ms')))],sum(x<1 for x in rs),eq,*med('bits'),*med('regret'),*med('rss_MiB')])
    print('Historical hashes',prior,'pairs',len(rows)//2)
def collect(base):
    base.mkdir(exist_ok=True)
    with (base/'runs.csv').open('x') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('T mode seed version order ms cpu_ms rss_MiB bits violations regret inputs actions'.split())
        for s in SEEDS:
            for n,m in CASES:
                for order,v in enumerate((19,22) if s%2==0 else (22,19)):
                    line=subprocess.check_output([sys.executable,'-B',__file__,'trial',str(n),m,str(s),str(v)],text=True,timeout=180)
                    w.writerow([n,m,s,v,order,*json.loads(line)]);f.flush()
            print('finished',s,flush=True)
    cpu=next(x.split(':')[-1].strip() for x in open('/proc/cpuinfo') if 'model name' in x)
    (base/'machine.json').write_text(json.dumps(dict(cpu=cpu,system=platform.system(),python=platform.python_version(),clock='perf_counter_ns and process_time_ns',sequential=True),indent=2)+'\n')
    summarize(base,base)
if __name__=='__main__':
    cmd=sys.argv[1]
    if cmd=='trial':print(json.dumps(trial(int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]))))
    elif cmd=='collect':collect(Path(sys.argv[2]))
    elif cmd=='summary':summarize(Path('measurements'),Path(sys.argv[2]))
