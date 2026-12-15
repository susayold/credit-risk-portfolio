"""LendingClub lifetime loss. Aggregate arithmetic only."""
import json
from pathlib import Path
def review(d):
    rows=list(d['loss'].values())
    n,b,e,g,f,_,zeros=map(sum,zip(*rows))
    assert zeros==0 and all(r[0]==r[2] for r in d['life'].values())
    for row in rows:
        assert abs(row[5]-(1-(row[3]-row[4])/row[2]))<1e-8
    bins=d['units']
    assert sum(x[1] for x in bins)==d['loss']['2014'][1]
    predicted=sum(x[5] for x in bins)
    actual=sum(x[6] for x in bins)
    assert abs(actual-d['loss']['2014'][2]*d['loss']['2014'][5])<.01
    return dict(n=n,charged=b,pd=b/n,unpaid=e,recovered=g-f,net_lgd=1-(g-f)/e,
        forecast=predicted,observed=actual,loss_oe=actual/predicted,delay_lgd=[1-(g-f)/e/(1.08**t) for t in [0,1,2]])

if __name__=='__main__':
    report=review(json.loads(Path('lc_input.json').read_bytes()))
    Path('lc_results.json').write_text(json.dumps(report,allow_nan=False,indent=2))
    print(report)
