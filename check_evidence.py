"""Cross-check public aggregates, without data downloads."""
from pathlib import Path
import json
page=Path('outcomes.html').read_text(encoding='utf8')
d=json.loads(page.split('const data=')[1].split(',el=id')[0])
for key,n,bad,unresolved in [('current',23990,2838,10060),('overdue',3097,1350,633)]:
    lo,hi=d['audit'][key]
    assert abs(lo-bad/n)<1e-9 and abs(hi-(bad+unresolved)/n)<1e-9
assert abs((d['loan']['gross1']-d['loan']['gross0'])*171564313.3046-d['loan']['increment'])<.01
for key in ['returned','accepted','selected']:
    a,b,delta,l,h=d['offer'][key]
    assert l<=delta<=h and abs(b-a-delta)<1e-9
assert d['offer']['returned'][4]>0 and d['offer']['accepted'][4]<0
print('Recovery, outcome and offer checks passed')

# Selection sensitivity is only identified for represented target strata.
from selection.lc_review import estimate
from math import inf, nan
for rows, odds in [
    ([[10, 11, 2]], 1), ([[10, -1, 2]], 1), ([[10, 1, -2]], 1),
    ([[0, 0, 2]], 1), ([[4, 1, 0]], 1), ([], 1),
    ([[10, 1, 2]], nan), ([[10, 1, 2]], inf), ([[10, 1, 2]], 0),
]:
    try:
        estimate(rows, odds)
    except ValueError:
        pass
    else:
        raise AssertionError(("invalid sensitivity inputs accepted", rows, odds))
assert estimate([[0, 0, 0], [10, 0, 1], [2, 2, 3]], 2) == .75
assert estimate([[10, 2, 10]], 1e308) == 1
print("Selection sensitivity boundaries passed")
