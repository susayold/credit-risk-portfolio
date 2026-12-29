"""An isolated, single-threaded trial per process. Writes fresh outputs to a specified directory."""
import os
for key in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS']:os.environ[key]='1'
import sys,subprocess,resource,statistics,time,json,csv,platform
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'17'))
from joint import Joint,Anytime

def trial(n,k,pattern,mode,seed):
    rng=np.random.default_rng(1800+seed)
    e=.5;h={'small':4.,'middle':n*.375,'large':n*.75,'anytime':n*.375}[mode]
    # Each expert either spends <=1 or waits two rounds and spends at most 2.5.
    X=rng.integers(0,9,(n,k))/8
    for j in range(k//2,k):
        X[:,j]=0;X[2::3,j]=rng.integers(3,11,len(X[2::3,j]))/4
    X[:,0]=0
    z=rng.choice([0.,.25,1.,2.5],n)
    events=[[] for _ in range(n)]
    for i in range(n):
        r={'next':i+1,'batch':16*(1+i//16),'hidden':n,'mixed':i+1+int(rng.integers(0,16))}[pattern]
        if r<n:events[r].append((i,z[i]))
    alg=Anytime(k,h,e) if mode=='anytime' else Joint(k,h,e,n)
    times=[];actions=[];q=0.;mx=0.
    for t in range(n):
        t0=time.perf_counter_ns()
        a=alg.update(X[t],events[t]);times.append(time.perf_counter_ns()-t0)
        q+=a-sum(actions[i]-max(0.,actions[i]-2*y) for i,y in events[t])
        assert -1e-7<=a<=2.5+1e-7 and q<=t+1+1e-7
        mx=max(mx,q-t-1);actions.append(a)
    regret=max(np.sum(np.abs(z-actions))-np.abs(z[:,None]-X).sum(axis=0))
    return [round(sum(times)/1e6,4),round(float(np.percentile(times,95))/1e6,4),round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,3),round(float(regret),6),len(getattr(alg,'history',[])),getattr(alg,'cert_steps',0)]
if __name__=='__main__':
    if sys.argv[1]=='trial':
        print(json.dumps(trial(int(sys.argv[2]),int(sys.argv[3]),*sys.argv[4:6],int(sys.argv[6]))));sys.exit()
    dest=Path(sys.argv[1]);dest.mkdir(exist_ok=True)
    config=[(n,8,'batch','middle') for n in [64,256,1024]]+[(256,k,'batch','middle') for k in [4,16,32]]+[(256,8,f,'middle') for f in ['next','hidden','mixed']]+[(256,8,'batch',f) for f in ['small','large','anytime']]+[(n,8,'next','anytime') for n in (64,256)]+[(1024,8,'hidden','middle')]
    timeout=30
    (dest/'machine.json').write_text(json.dumps(dict(cpu=next(x.strip().split(':')[-1].strip() for x in open('/proc/cpuinfo') if 'model name' in x),system=platform.system(),arch=platform.machine(),python=platform.python_version(),numpy=np.__version__,threads=1,timeout_seconds=timeout,seeds=[1800,1801,1802]),indent=2)+'\n')
    with open(dest/'timings.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('T K schedule mode seed status total_ms p95_ms peak_MiB regret phases certificate_steps'.split())
        for rep in range(3):
            for params in config:
                try:
                    a=subprocess.run([sys.executable,__file__,'trial',*map(str,params),str(rep)],capture_output=True,text=True,timeout=timeout)
                    if a.returncode:raise ValueError(a.stderr)
                    outcome=['ok']+json.loads(a.stdout)
                except subprocess.TimeoutExpired:outcome=['timeout']+['']*6
                except Exception as exc:
                    print(str(exc)[-400:],flush=True);outcome=['error']+['']*6
                w.writerow([*params,1800+rep,*outcome]);f.flush()
                print(rep,params,outcome[:3],flush=True)
