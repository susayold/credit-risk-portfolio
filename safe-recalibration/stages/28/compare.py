"""Paired secondary run. Alternate order and compare with original hashes."""
from fused import Fused
from exact import Rational
from panel import paths,digest
from pathlib import Path
import sys,csv,time
root=Path(sys.argv[1]);root.mkdir(exist_ok=True)
def run(cls,h,X,E):
    a=cls(4,h,3);out=[];dt=0
    for x,ev in zip(X,E):
        t=time.perf_counter_ns();v=a.update(x,ev);dt+=time.perf_counter_ns()-t
        out.append(v)
    return dt,digest(out),a.steps
idx=0
with open(root/'fused.csv','x') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('T calendar seed queue_ns fused_ns ratio actions'.split())
    for j,(n,h,seed,cal,(X,Z,E)) in enumerate(paths()):
        if seed!=2801 and cal not in ('lag','none'):continue
        seq=(Fused,Rational) if idx%2 else (Rational,Fused)
        idx+=1
        times={c:run(c,h,X,E) for c in seq}
        a,x,na=times[Rational];b,y,nb=times[Fused]
        ref=next(r for r in csv.DictReader(open('measurements/runs.csv')) if r['variant']=='queue' and r['T']==str(n) and r['calendar']==cal and r['seed']==str(seed))
        assert na==nb==int(ref['sweeps']) and x==y==ref['actions']
        w.writerow([n,cal,seed,a,b,round(a/b,6),x]);f.flush()
        print(n,cal,round(a/b,2),flush=True)
