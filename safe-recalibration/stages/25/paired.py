"""Reconstruct locked comparisons, keeping historical timing out of scope."""
import csv,sys
from pathlib import Path
from statistics import mean,median
root=Path(__file__).resolve().parent
def collect(d):
    rows={}
    for r in csv.DictReader(open(d/'measurements/runs.csv')):
        key=(int(r['T']),r['mode'],int(r['seed']))
        rows.setdefault(key,{})[int(r['version'])]=r
    return rows
a=collect(root);b=collect(root.parent/'24')
assert a.keys()==b.keys() and len(a)==84
with open(Path(sys.argv[1])/'pairs.csv','w') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow('T mode seed R22 R24 R25 delta25_24 delta25_22 time25_24'.split())
    delta=[];times=[];faster=0
    for k in sorted(a):
        r24,r25=a[k][24],a[k][25];r22=b[k][22]
        assert r22['inputs']==r24['inputs']==r25['inputs']
        assert b[k][24]['actions']==r24['actions']
        assert r24['violations']==r25['violations']=='0'
        x,y,z=[float(r['regret']) for r in (r22,r24,r25)]
        t=float(r25['ms'])/float(r24['ms']);times.append(t)
        w.writerow([*k,x,y,z,round(z-y,8),round(z-x,8),round(t,8)])
        delta.append(z-y);faster+=t<1
    print('Lower/equal, mean/median regret delta, faster, median time ratio, decisions')
    print(sum(x<0 for x in delta),delta.count(0),mean(delta),median(delta),faster,median(times),2*sum(k[0] for k in a))
