"""Re-run every archived configuration and compare non-time observations."""
from pathlib import Path
import bench,csv,sys,json
rows=list(csv.DictReader(open(bench.base/'measurements/runs.csv')))
assert len(rows)==432
n=0
for r in rows:
    D=bench.data(int(r['T']),int(r['seed']),r['release'])
    assert bench.digest(D)==r['inputs']
    vals=bench.trial(r['variant'],*D)
    for key,x in zip(list(r)[6:-2],vals[:-2]):
        assert str(x)==r[key], (r['variant'],r['T'],r['seed'],key,x,r[key])
    n+=int(r['T'])
(Path(sys.argv[1])/'replay.json').write_text(json.dumps(dict(runs=len(rows),decisions=n,mismatches=0),indent=2)+'\n')
print('Matched',n,'decisions across',len(rows),'runs')
