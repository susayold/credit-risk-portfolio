"""Post-benchmark diagnostics. Deliberately make the cash prices active."""
import csv,sys
from pathlib import Path
from bench import make
from fractions import Fraction as Q
out=Path(sys.argv[1])
with (out/'stress.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('variant delay interior positive_shrink skips max_scaled_gap violations'.split())
    for v in ('entropy','prefix','single'):
        for d in (1,4,12):
            a=make(v,64,8)
            interior=shrink=0;spent=Q(0)
            for i in range(64):
                x=3 if i%3==2 else 0
                y=a.update([x]*4,[(i-d,0)] if i>=d else [])
                spent+=y
                assert 0<=y<=x and spent==a.cash.c<=i+1
                interior+=int(0<a.cash.p<1)
                shrink+=int(a.cash.p>0 and y<x)
            assert interior and shrink and 0<a.cash.maxgap<=1
            if v!='entropy':a.complete_for_audit([0]*64)
            w.writerow([v,d,interior,shrink,a.cash.skip,round(a.cash.maxgap,9),0])
from statistics import mean,median
rows=list(csv.DictReader(open('measurements/runs.csv')))
def subset(v):return {(r['T'],r['seed'],r['release']):r for r in rows if r['variant']==v}
with (out/'paired.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('variant reference pairs lower tied higher mean_regret_delta median_time_ref_over_variant'.split())
    for u,v in [('single','prefix'),('single','rational'),('entropy','rational'),('entropy','anytime')]:
        x,y=subset(u),subset(v)
        diff=[float(x[k]['regret'])-float(y[k]['regret'])for k in y]
        w.writerow([u,v,len(diff),sum(i<0 for i in diff),diff.count(0),sum(i>0 for i in diff),round(mean(diff),8),round(median(int(y[k]['wall_ns'])/int(x[k]['wall_ns'])for k in y),6)])
