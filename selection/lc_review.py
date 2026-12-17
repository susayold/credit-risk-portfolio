"""Selection and pricing. Aggregate arithmetic only."""
import json
import math
from pathlib import Path
def estimate(rows,factor):
    if not math.isfinite(factor) or factor <= 0:
        raise ValueError("odds multiplier must be positive and finite")
    contributions = []
    total = 0
    for m, k, n, *_ in rows:
        if any(type(x) is not int or x < 0 for x in (m, k, n)) or k > m:
            raise ValueError("invalid stratum counts (resolved, bad, target)")
        if n == 0:
            continue
        if m == 0:
            raise ValueError("target stratum has no resolved observations")
        # Keep the canonical arithmetic for the published sensitivity grid.
        # Use the reciprocal form only if multiplication would overflow.
        odds_bad = factor * k
        product = n * odds_bad
        if math.isfinite(product):
            contributions.append(product / (m - k + odds_bad))
        else:
            contributions.append(n * (k / (k + (m - k) / factor)))
        total += n
    if not total:
        raise ValueError("no target observations")
    return sum(contributions) / total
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
