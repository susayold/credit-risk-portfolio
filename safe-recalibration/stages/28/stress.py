"""Stress the rational cash solver and verify the optional integer kernel."""
from panel import paths,digest
from exact import Q,gain,Rational,width
from fused import Fused
import csv,sys,json,statistics
from pathlib import Path
out=Path(sys.argv[1])
cases=interior=shrink=steps=0
for n in (24,48):
    for d in (1,5,12):
        for z in (Q(0),Q(1,13)):
            a=Rational(4,Q(7,3),3,False,True)
            b=Fused(4,Q(7,3),3,True,True)
            y=[]
            for t in range(n):
                v=3 if t%3==2 else 0
                x=[v]*4;arr=[] if t<d else [(t-d,z)]
                m=a.update(x,arr);assert m==b.update(x,arr)
                y.append(m)
                assert a.p==b.p and a.dual==b.dual
                assert sum(max(0,-gain(w,z)) if j+d<=t else w for j,w in enumerate(y))==a.cash==b.cash<=t+1
                interior+=int(0<a.p<1);shrink+=int(a.p>0 and m<v);steps+=1
            assert a.trace==b.trace
            cases+=1
assert interior>0 and shrink>0
# A plausible but wrong heap ordering would double the width too soon.
assert width(Q(1,8)+Q(1,8))==Q(1,2)
assert width(Q(1,8)+Q(1,8)+Q(1,1<<80))==1
a=list(csv.DictReader(open('measurements/fused.csv')))
ref=list(csv.DictReader(open('measurements/runs.csv')))
assert len(a)==18
for r in a:
    matches=[u for u in ref if u['variant']=='queue' and all(r[j]==u[j] for j in ('T','seed','calendar','actions'))]
    assert len(matches)==1 and round(int(r['queue_ns'])/int(r['fused_ns']),6)==float(r['ratio'])
s=dict(cases=cases,cash_decisions=steps,interior_prices=interior,positive_price_reductions=shrink,
       fused_pairs=len(a),median_speed_ratio=statistics.median(float(r['ratio']) for r in a),additional_decisions=sum(int(r['T']) for r in a)*2)
for v in ('queue','scan'):
    s[v+'_visits']=sum(int(x['visits']) for x in ref if x['variant']==v)
print(s)
(out/'stress.json').write_text(json.dumps(s,indent=2,sort_keys=True)+'\n')
