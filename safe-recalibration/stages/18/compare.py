"""Small matched benchmark in isolated Python processes."""
import os
for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[k]='1'
import csv,json,sys,time,subprocess,resource,random
from fractions import Fraction as Q
from pathlib import Path
from stable import Guarded,Joint,Anytime
from rational import BitPolicy,BitAnytime
def run(T,mode,variant,seed):
    rng=random.Random(seed);K=4
    h={'small':1,'middle':3*T//8,'large':T,'anytime':3*T//8}[mode]
    args=(K,h,0.5)
    if mode=='anytime':
        m={'bit':BitAnytime,'old':Anytime,'guard':Guarded}[variant](*args)
    else:
        m={'bit':BitPolicy,'old':Joint,'guard':Guarded}[variant](*args,T)
    x=[[0.,1.,rng.randrange(9)/8,rng.randrange(9)/8] for _ in range(T)]
    z=[rng.choice([0.,1.,2.5]) for _ in range(T)]
    events=[[] for i in range(T)]
    for i in range(T):
        r=i+1+rng.randrange(4)
        if r<T:events[r].append((i,z[i]))
    charges=Q(0);a=[];dur=[];bits=0
    for i in range(T):
        t=time.perf_counter_ns();v=m.update(x[i],events[i]);dur.append(time.perf_counter_ns()-t)
        v=Q(v);bits=max(bits,v.denominator.bit_length(),v.numerator.bit_length())
        charges+=v-sum(min(a[j],max(0,2*Q(y))) for j,y in events[i])
        a.append(v)
        assert charges<=i+1
    regret=max(sum(abs(y-v)-abs(y-xi[j]) for v,xi,y in zip(a,x,z)) for j in range(K))
    return [round(sum(dur)/1e6,4),round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,3),round(regret,6),bits,getattr(m,'repairs',0)]
if __name__=='__main__':
    if sys.argv[1]=='one':
        print(json.dumps(run(int(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5]))));sys.exit()
    out=Path(sys.argv[1]);out.mkdir(exist_ok=True)
    with open(out/'matched.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('T mode variant seed status total_ms peak_MiB regret max_output_bits guard_changes'.split())
        for seed in [1804,1805,1806]:
            for n,mode in [(32,'small'),(32,'middle'),(32,'large'),(32,'anytime'),(64,'middle'),(128,'middle')]:
                for v in ['old','guard','bit']:
                    params=[n,mode,v,seed]
                    try:
                        r=subprocess.run([sys.executable,__file__,'one',*map(str,params)],capture_output=True,text=True,timeout=45)
                        if r.returncode:raise RuntimeError(r.stderr[-350:])
                        row=['ok',*json.loads(r.stdout)]
                    except subprocess.TimeoutExpired:row=['timeout']+['']*5
                    except Exception as exc:print(str(exc),flush=True);row=['error']+['']*5
                    print(params,row[:2],flush=True);w.writerow(params+row);f.flush()
