"""Regenerate all inputs and compare every non-timing field and action digest."""
from run import collect,report
import sys,csv,json,statistics
from pathlib import Path
out=Path(sys.argv[1]);a=out/'repeat';a.mkdir()
collect(a)
def read(p):
    with open(p/'runs.csv') as f:return list(csv.DictReader(f))
x=read(Path('measurements'));y=read(a)
assert len(x)==len(y)==308
for u,v in zip(x,y):
    assert all(u[k]==v[k] for k in u if k!='ns')
ref={tuple(r[k] for k in ('T','seed','release','variant')):r for r in csv.DictReader(open('../26/measurements/runs.csv'))}
matched=0
for u in x:
    if u['variant'] in ('legacy','entropy') and u['calendar']!='blocks':
        v=ref[u['T'],u['seed'],u['calendar'],'single' if u['variant']=='legacy' else 'entropy']
        assert v['inputs']==u['input_hash'] and v['actions']==u['actions'] and v['regret']==u['regret']
        matched+=1
assert matched==144
(out/'replay.json').write_text(json.dumps(dict(runs=len(x),decisions=sum(int(r['T']) for r in x),GD26_matches=matched,disagreements=0),indent=2)+'\n')
with (out/'paired.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('model reference pairs lower tied higher average_difference median_time_ratio'.split())
    for v,r in [('anchor','legacy'),('anchor','entropy'),('epoch','legacy')]:
        def sub(k):return {(u['T'],u['seed'],u['calendar']):u for u in x if u['variant']==k and u['calendar']!='blocks'}
        left=sub(v);right=sub(r)
        d=[float(left[k]['regret'])-float(right[k]['regret']) for k in left]
        w.writerow([v,r,len(d),sum(i<0 for i in d),d.count(0),sum(i>0 for i in d),round(statistics.mean(d),8),round(statistics.median(int(left[k]['ns'])/int(right[k]['ns']) for k in left),6)])
