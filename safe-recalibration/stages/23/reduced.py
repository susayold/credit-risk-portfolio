"""Post-benchmark sensitivity test. Only the intermediate scale changes."""
from fractions import Fraction as F
from pathlib import Path
import sys,csv,hashlib
import benchmark as bm
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'22'))
import policy
def run(n,mode,seed):
    X,Z,E=bm.data(n,mode,seed)
    h=3*n//8
    q=policy.BitPolicy(4,h,F(1,2),n)
    assert q.kind=='middle'
    q.B/=4
    assert q.B>=3*max(1,h)
    cash=F(0);reg=F(0);out=[];peak=F(0)
    for i,(x,ev) in enumerate(zip(X,E)):
        for j,z in ev:
            cash+=max(0,abs(F(z)-out[j])-abs(F(z)))-out[j]
        y=q.update(x,ev)
        assert 0<=y<=max(x) and 0<=q.info[1]<=F(2,3)
        peak=max(peak,q.info[1]);out.append(y)
        cash+=y
        assert cash<=i+1 and cash==q.cash
        reg+=abs(F(Z[i])-y)
    reg-=min(sum(abs(F(z)-F(u[j])) for z,u in zip(Z,X)) for j in range(4))
    return [n,mode,seed,int(q.B),round(float(peak),7),round(float(reg),7),hashlib.sha256(str(out).encode()).hexdigest()]
with (Path(sys.argv[1])/'reduced.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('n mode seed B peak_alpha regret digest'.split())
    for n,mode in bm.CASES:
        if mode in ('middle','rotating','batch'):
            for seed in bm.SEEDS:w.writerow(run(n,mode,seed))
print('reduced-scale checks passed')
