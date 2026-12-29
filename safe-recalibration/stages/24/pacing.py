"""Algorithm 3, one resource, two experts, two active steps.
H=2. On step one the starting cost discrepancy is -1/32.
Eq. (8) has a strictly concave two-variable objective at these settings.
The signs forcing overspending are analytical, independent of rounding.
"""
from decimal import Decimal as D,getcontext
from pathlib import Path
import csv,sys
getcontext().prec=60
def sig(v):return 1/(1+(-v).exp())
def solve(rx,rv):
    # v = sigmoid(2*(w-1/2)/(16 rv)), w = sigmoid((1/6+v/8)/rx)
    half=D('.5');l=half;r=D(1)
    for _ in range(180):
        w=(l+r)/2
        v=sig((w-half)/(8*rv))
        target=sig((1/D(6)+v/8)/rx)
        if w<target:l=w
        else:r=w
    assert abs(target-w)<D('1e-50')
    # First reservations average 0.5, A then plays 2 and B plays 1.
    # Both are individually feasible. Cost in encoded units is below budget 2.
    after=half+(1+w)
    spent=half-1/D(32)+half+w/16
    assert after>2 and spent<2 and rx*rv>=D('.25')
    return [rx,rv,*[round(x,16) for x in (w,v,after,spent)]]
with (Path(sys.argv[1])/'pacing.csv').open('w') as stream:
    w=csv.writer(stream,lineterminator='\n')
    w.writerow('rho_x rho_v weight_A resource_weight original_two_step_charge encoded_two_step_cost'.split())
    for x in (1,2,4,16,64,256):
        for v in (1,4):w.writerow(solve(D(x),D(v)))
