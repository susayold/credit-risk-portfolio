"""Selection and pricing. Aggregate arithmetic only."""
import json
from pathlib import Path
def estimate(rows,factor):
    if factor<=0:raise ValueError('odds')
    return sum(n*(factor*k)/(m-k+factor*k) for m,k,n,*_ in rows)/sum(x[2] for x in rows)
def review(d):
    rows=d['selection']
    hidden=d['mask']
    n,b,r,issued=map(sum,zip(*rows))
    assert 0<b<n<=issued and r>0
    return dict(resolved=n,bad=b,rejected=r,issued=issued,observed=b/n,
        sensitivity=[estimate(rows,f) for f in [.5,1,2,4]],
        masked_estimate=estimate(hidden,1),masked_actual=sum(x[3] for x in hidden)/sum(x[2] for x in hidden),
        volume_index={str(e):[100*x**e for x in [.9,1,1.1]] for e in [-1.1,-1.9,-2.9]})

if __name__=='__main__':
    report=review(json.loads(Path('lc_input.json').read_bytes()))
    Path('lc_results.json').write_text(json.dumps(report,allow_nan=False,indent=2))
    print(report)
