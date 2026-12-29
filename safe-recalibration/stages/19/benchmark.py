"""Recreate GD18 matched inputs and compare three algorithms in fresh processes."""
import os
for key in ['OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS']:os.environ[key]='1'
import csv,random,hashlib,time,sys,resource,json,platform,subprocess
from pathlib import Path
from fractions import Fraction as Q
from statistics import median
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'18'))
import fast,rational,stable,numpy

def inputs(T,seed):
    rng=random.Random(seed)
    x=[[0.,1.,rng.randrange(9)/8,rng.randrange(9)/8] for _ in range(T)]
    z=[rng.choice([0.,1.,2.5]) for _ in range(T)]
    events=[[] for _ in range(T)]
    for i in range(T):
        r=i+1+rng.randrange(4)
        if r<T:events[r].append((i,z[i]))
    return x,z,events

def trial(T,mode,variant,seed):
    h={'small':1,'middle':3*T//8,'large':T,'anytime':3*T//8}[mode]
    args=(4,h,.5)
    a,b={'gd17':(stable.Joint,stable.Anytime),'gd18':(rational.BitPolicy,rational.BitAnytime),
         'gd19':(fast.BitPolicy,fast.BitAnytime)}[variant]
    model=b(*args) if mode=='anytime' else a(*args,T)
    x,z,ev=inputs(T,seed)
    dur=[];out=[];cash=Q(0);bits=0;violations=0
    for i in range(T):
        t=time.perf_counter_ns()
        v=model.update(x[i],ev[i])
        dur.append(time.perf_counter_ns()-t)
        v=Q(v);out.append(v)
        for j,y in ev[i]:
            cash+=max(0,abs(Q(y)-out[j])-abs(Q(y)))-out[j]
        cash+=v
        violations+=int(cash>i+1)
        bits=max(bits,v.numerator.bit_length(),v.denominator.bit_length())
    digest=hashlib.sha256(str(out).encode()).hexdigest()
    return [round(sum(dur)/1e6,4),round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,3),bits,violations,digest]

def summary(path):
    data={}
    for r in csv.DictReader(open(path/'runs.csv')):
        if r['status']!='ok':continue
        data.setdefault((int(r['T']),r['mode']),{}).setdefault(r['variant'],{})[r['seed']]=r
    with open(path/'summary.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('T mode old_ms rational_ms fast_ms ratio_of_medians fast_peak_MiB fast_bits paired_equal'.split())
        for (t,m),algs in data.items():
            def mid(alg,field='ms'):
                return median(float(r[field]) for r in algs[alg].values()) if alg in algs else ''
            checks=[r['sha256']==algs['gd19'][s]['sha256'] for s,r in algs.get('gd18',{}).items() if s in algs['gd19']]
            assert all(checks)
            w.writerow([t,m,*[mid(v) for v in ['gd17','gd18','gd19']],round(mid('gd18')/mid('gd19'),3) if checks else '',mid('gd19','RSS_MiB'),mid('gd19','bits'),sum(checks)])

if __name__=='__main__':
    if sys.argv[1]=='trial':
        print(json.dumps(trial(int(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5]))));sys.exit()
    path=Path(sys.argv[1]);path.mkdir(exist_ok=True)
    config=[(32,m) for m in ['small','middle','large','anytime']]+[(64,'middle'),(128,'middle'),(256,'middle'),(64,'anytime'),(1024,'middle')]
    with open(path/'runs.csv','w') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow('T mode variant seed status ms RSS_MiB bits violations sha256'.split())
        for seed in [1804,1805,1806]:
            alg=['gd17','gd18','gd19']
            j=seed-1804;alg=alg[j:]+alg[:j]
            for n,mode in config:
                for name in alg:
                    if n==1024 and name=='gd18':continue
                    try:
                        v=subprocess.run([sys.executable,__file__,'trial',str(n),mode,name,str(seed)],capture_output=True,text=True,timeout=75,check=True)
                        row=['ok']+json.loads(v.stdout)
                    except subprocess.TimeoutExpired:row=['timeout']+['']*5
                    except subprocess.CalledProcessError as e:
                        print(e.stderr[-360:]);row=['error']+['']*5
                    w.writerow([n,mode,name,seed]+row);f.flush()
                    print(n,mode,name,seed,*row[:2],flush=True)
            # Rotate the initial order across seeds.
            # (Order is set by seed when entering the loop.)
    (path/'machine.json').write_text(json.dumps(dict(cpu=next(x.strip().split(':')[-1].strip() for x in open('/proc/cpuinfo') if 'model name' in x),os=platform.system(),python=platform.python_version(),numpy=numpy.__version__,threads=1,timeout_s=75),indent=2)+'\n')
    summary(path)
